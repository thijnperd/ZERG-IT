#!/usr/bin/env python3
"""Package ZERG IT as a claude.ai-uploadable ZIP archive (zerg-it/).

Validates the repository first using validate_skill.py so invalid frontmatter
or missing files cannot be packaged.

Usage:
    python3 scripts/package_zip.py [--output path/to/zerg-it.zip]
"""

from __future__ import annotations

import argparse
import sys
import zipfile
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from validate_skill import parse_frontmatter, validate_repo  # noqa: E402


def build_zip(repo_root: Path, output_path: Path | None = None) -> Path:
    report = validate_repo(repo_root)
    fails = [item for items in report.values() for item in items if item.startswith("FAIL ")]
    if fails:
        raise ValueError("Cannot package invalid skill:\n" + "\n".join(fails))

    skill_text = (repo_root / "SKILL.md").read_text(encoding="utf-8")
    fm, _, _ = parse_frontmatter(skill_text)
    skill_name = str((fm or {}).get("name") or "zerg-it")

    target = output_path or (repo_root / "dist" / f"{skill_name}.zip")
    target.parent.mkdir(parents=True, exist_ok=True)

    files_to_pack: list[tuple[Path, str]] = [
        (repo_root / "SKILL.md", f"{skill_name}/SKILL.md"),
        (repo_root / "LICENSE", f"{skill_name}/LICENSE"),
    ]
    refs_dir = repo_root / "references"
    for ref_file in sorted(refs_dir.glob("*.md")):
        files_to_pack.append((ref_file, f"{skill_name}/references/{ref_file.name}"))

    with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for src, arcname in files_to_pack:
            zf.write(src, arcname=arcname)

    return target


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Package ZERG IT into a skill ZIP archive.")
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Destination ZIP path (defaults to dist/zerg-it.zip).",
    )
    args = parser.parse_args(argv)
    repo_root = Path(__file__).resolve().parent.parent

    try:
        out = build_zip(repo_root, args.output)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    print(f"Created skill archive: {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
