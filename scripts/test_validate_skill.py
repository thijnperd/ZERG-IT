#!/usr/bin/env python3
"""Unit tests for ZERG IT validator and ZIP packager."""

from __future__ import annotations

import shutil
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from package_zip import build_zip  # noqa: E402
from validate_skill import validate_repo  # noqa: E402


def _make_valid_copy(tmp_dir: Path) -> Path:
    dest = tmp_dir / "repo"
    shutil.copytree(
        REPO_ROOT,
        dest,
        ignore=shutil.ignore_patterns(".git", "__pycache__", "dist", "*.pyc"),
    )
    return dest


class ValidateSkillTests(unittest.TestCase):
    def test_live_repository_has_zero_failures(self) -> None:
        report = validate_repo(REPO_ROOT)
        fails = [item for items in report.values() for item in items if item.startswith("FAIL ")]
        self.assertEqual(fails, [], f"Unexpected validation failures: {fails}")

    def test_rejects_non_standard_frontmatter_key(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = _make_valid_copy(Path(tmp))
            skill = repo / "SKILL.md"
            text = skill.read_text(encoding="utf-8").replace(
                "license: MIT\n", "license: MIT\nargument-hint: [topic]\n", 1
            )
            skill.write_text(text, encoding="utf-8")
            report = validate_repo(repo)
            self.assertTrue(
                any("non-standard key(s)" in msg for msg in report["SKILL.md"]),
                report["SKILL.md"],
            )

    def test_rejects_top_level_version_key(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = _make_valid_copy(Path(tmp))
            skill = repo / "SKILL.md"
            text = skill.read_text(encoding="utf-8").replace(
                "license: MIT\n", 'license: MIT\nversion: "1.0.0"\n', 1
            )
            skill.write_text(text, encoding="utf-8")
            report = validate_repo(repo)
            self.assertTrue(
                any("version" in msg and "FAIL" in msg for msg in report["SKILL.md"]),
                report["SKILL.md"],
            )

    def test_rejects_description_over_1024_chars_xml_and_first_person(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = _make_valid_copy(Path(tmp))
            skill = repo / "SKILL.md"
            orig = skill.read_text(encoding="utf-8")

            long_desc = "Use when " + ("zerg " * 250)
            skill.write_text(
                orig.replace(
                    orig.splitlines()[2],
                    f'description: "{long_desc}"',
                    1,
                ),
                encoding="utf-8",
            )
            report = validate_repo(repo)
            self.assertTrue(any("> 1024" in m for m in report["SKILL.md"]), report["SKILL.md"])

            skill.write_text(
                orig.replace(
                    orig.splitlines()[2],
                    'description: "I help you <tag> run swarms. Use when testing."',
                    1,
                ),
                encoding="utf-8",
            )
            report2 = validate_repo(repo)
            self.assertTrue(any("angle" in m or "<" in m for m in report2["SKILL.md"]), report2["SKILL.md"])
            self.assertTrue(any("third-person" in m for m in report2["SKILL.md"]), report2["SKILL.md"])

    def test_rejects_invalid_and_reserved_names(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = _make_valid_copy(Path(tmp))
            skill = repo / "SKILL.md"
            orig = skill.read_text(encoding="utf-8")

            for bad_name in ("Zerg_It", "claude-zerg", "zerg--it"):
                skill.write_text(orig.replace("name: zerg-it", f"name: {bad_name}", 1), encoding="utf-8")
                report = validate_repo(repo)
                self.assertTrue(
                    any("FAIL [frontmatter]" in m for m in report["SKILL.md"]),
                    f"Expected failure for name={bad_name}, got {report['SKILL.md']}",
                )

    def test_rejects_skill_over_500_lines(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = _make_valid_copy(Path(tmp))
            skill = repo / "SKILL.md"
            skill.write_text(skill.read_text(encoding="utf-8") + ("\nextra line" * 450), encoding="utf-8")
            report = validate_repo(repo)
            self.assertTrue(any("hard cap 500" in m for m in report["SKILL.md"]), report["SKILL.md"])

    def test_rejects_broken_and_orphaned_reference(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = _make_valid_copy(Path(tmp))
            skill = repo / "SKILL.md"
            skill.write_text(
                skill.read_text(encoding="utf-8") + "\nSee [missing](references/missing.md)\n",
                encoding="utf-8",
            )
            (repo / "references" / "orphan.md").write_text("# Orphan\n", encoding="utf-8")
            report = validate_repo(repo)
            self.assertTrue(any("broken reference link" in m for m in report["SKILL.md"]), report["SKILL.md"])
            self.assertTrue(any("orphaned reference file" in m for m in report["SKILL.md"]), report["SKILL.md"])

    def test_rejects_missing_negative_evals(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            repo = _make_valid_copy(Path(tmp))
            for neg in (repo / "evals").glob("negative-*"):
                shutil.rmtree(neg)
            report = validate_repo(repo)
            self.assertTrue(any("negative-*" in m for m in report["evals/"]), report["evals/"])

    def test_package_zip_creates_claude_ai_ready_archive(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_zip = Path(tmp) / "zerg-it.zip"
            built = build_zip(REPO_ROOT, out_zip)
            self.assertTrue(built.is_file())
            with zipfile.ZipFile(built, "r") as zf:
                names = set(zf.namelist())
            self.assertTrue(all(n.startswith("zerg-it/") for n in names), names)
            self.assertIn("zerg-it/SKILL.md", names)
            self.assertIn("zerg-it/LICENSE", names)
            for ref in (REPO_ROOT / "references").glob("*.md"):
                self.assertIn(f"zerg-it/references/{ref.name}", names)


if __name__ == "__main__":
    unittest.main()
