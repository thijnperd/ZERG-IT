#!/usr/bin/env python3
"""Validate the ZERG IT single-skill repository against Agent Skills open-standard rules.

Stdlib-only. Exits 0 when all checks pass (0 FAILs), 1 on any FAIL.
Usage:
    python3 scripts/validate_skill.py [repo_root]
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ALLOWED_FRONTMATTER_KEYS = {
    "name",
    "description",
    "license",
    "compatibility",
    "metadata",
    "allowed-tools",
}
RESERVED_NAMES = {"anthropic", "claude", "synced"}
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
REF_LINK_RE = re.compile(r"\[[^\]]+\]\((references/[^)#\s]+)\)")
MAX_NAME_LEN = 64
MAX_DESC_LEN = 1024
MAX_COMPAT_LEN = 500
MAX_SKILL_LINES = 500
WARN_MAX_LINES = 350
WARN_MIN_LINES = 40


def _unquote(val: str) -> str:
    val = val.strip()
    if len(val) >= 2 and val[0] == val[-1] and val[0] in ("'", '"'):
        inner = val[1:-1]
        if val[0] == '"':
            inner = inner.replace('\\"', '"').replace("\\\\", "\\")
        return inner
    return val


def parse_frontmatter(text: str) -> tuple[dict[str, object] | None, str, list[str]]:
    """Parse YAML frontmatter strictly from line 1 without external dependencies."""
    errors: list[str] = []
    normalized = text.replace("\r\n", "\n")
    if not normalized.startswith("---\n"):
        return None, normalized, ["missing opening '---' YAML frontmatter on line 1"]

    end_idx = normalized.find("\n---\n", 4)
    if end_idx == -1:
        if normalized.endswith("\n---"):
            end_idx = len(normalized) - 4
        else:
            return None, normalized, ["missing closing '---' YAML frontmatter delimiter"]

    raw_yaml = normalized[4:end_idx]
    body = normalized[end_idx + 5 :] if normalized[end_idx : end_idx + 5] == "\n---\n" else ""

    lines = raw_yaml.splitlines()
    data: dict[str, object] = {}
    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            i += 1
            continue
        if line.startswith((" ", "\t", "-")):
            errors.append(f"unexpected indentation or list item at top level: {line!r}")
            i += 1
            continue
        if ":" not in line:
            errors.append(f"invalid YAML mapping line: {line!r}")
            i += 1
            continue

        key, rest = line.split(":", 1)
        key = key.strip()
        rest_stripped = rest.strip()

        if rest_stripped == "" or rest_stripped.startswith("#"):
            # Nested mapping or list (e.g., metadata:)
            nested: dict[str, str] = {}
            nested_list: list[str] = []
            j = i + 1
            while j < len(lines):
                sub = lines[j]
                sub_stripped = sub.strip()
                if not sub_stripped or sub_stripped.startswith("#"):
                    j += 1
                    continue
                if not sub.startswith((" ", "\t")):
                    break
                if sub_stripped.startswith("- "):
                    nested_list.append(_unquote(sub_stripped[2:]))
                elif ":" in sub_stripped:
                    sk, sv = sub_stripped.split(":", 1)
                    nested[sk.strip()] = _unquote(sv)
                else:
                    errors.append(f"malformed nested YAML line under '{key}': {sub!r}")
                j += 1
            data[key] = nested_list if nested_list and not nested else nested
            i = j
        else:
            data[key] = _unquote(rest_stripped)
            i += 1

    return data, body, errors


def check_skill_md(root: Path) -> list[str]:
    """Validate SKILL.md frontmatter, body budget, and reference links."""
    issues: list[str] = []
    skill_path = root / "SKILL.md"
    if not skill_path.is_file():
        return ["FAIL [layout] missing SKILL.md at repository root"]

    text = skill_path.read_text(encoding="utf-8")
    fm, body, parse_errors = parse_frontmatter(text)
    if fm is None:
        return [f"FAIL [frontmatter] {err}" for err in parse_errors]
    for err in parse_errors:
        issues.append(f"FAIL [frontmatter] {err}")

    extra_keys = sorted(set(fm.keys()) - ALLOWED_FRONTMATTER_KEYS)
    if extra_keys:
        issues.append(
            "FAIL [frontmatter] non-standard key(s) rejected by claude.ai / Skills API: "
            + ", ".join(extra_keys)
        )

    name = fm.get("name", "")
    if not isinstance(name, str) or not name:
        issues.append("FAIL [frontmatter] missing required 'name' field")
    else:
        if len(name) > MAX_NAME_LEN:
            issues.append(f"FAIL [frontmatter] name length {len(name)} > {MAX_NAME_LEN}")
        if not NAME_RE.match(name):
            issues.append(
                f"FAIL [frontmatter] name '{name}' must be lowercase alphanumeric + single hyphens"
            )
        if any(res in name.lower().split("-") or name.lower() == res for res in RESERVED_NAMES):
            issues.append(f"FAIL [frontmatter] name '{name}' uses reserved word")
        if "<" in name or ">" in name:
            issues.append("FAIL [frontmatter] name cannot contain angle brackets")

    desc = fm.get("description", "")
    if not isinstance(desc, str) or not desc.strip():
        issues.append("FAIL [frontmatter] missing required 'description' field")
    else:
        if len(desc) > MAX_DESC_LEN:
            issues.append(f"FAIL [frontmatter] description length {len(desc)} > {MAX_DESC_LEN}")
        if "<" in desc or ">" in desc:
            issues.append("FAIL [frontmatter] description cannot contain '<' or '>'")
        if re.match(r"^(I|You)\b", desc.strip()):
            issues.append("FAIL [frontmatter] description must be third-person (not 'I...' or 'You...')")
        if not re.search(r"\buse\s+when(ever)?\b", desc, re.IGNORECASE):
            issues.append("FAIL [activation] description must include explicit 'Use when...' / 'Use whenever...' trigger")

    compat = fm.get("compatibility")
    if compat is not None:
        if not isinstance(compat, str) or len(compat) > MAX_COMPAT_LEN:
            issues.append(f"FAIL [frontmatter] compatibility must be a string <= {MAX_COMPAT_LEN} chars")

    total_lines = len(text.splitlines())
    if total_lines > MAX_SKILL_LINES:
        issues.append(f"FAIL [size] SKILL.md has {total_lines} lines (hard cap {MAX_SKILL_LINES})")
    elif total_lines > WARN_MAX_LINES or total_lines < WARN_MIN_LINES:
        issues.append(
            f"WARN [size] SKILL.md has {total_lines} lines (recommended {WARN_MIN_LINES}–{WARN_MAX_LINES})"
        )

    # Check references/ links are 1 level deep and bidirectional
    linked_refs = set(REF_LINK_RE.findall(body))
    for rel in sorted(linked_refs):
        rel_path = Path(rel)
        if len(rel_path.parts) != 2 or rel_path.parts[0] != "references":
            issues.append(f"FAIL [references] link must be 1 level deep under references/: {rel}")
            continue
        if not (root / rel_path).is_file():
            issues.append(f"FAIL [references] broken reference link in SKILL.md: {rel}")

    refs_dir = root / "references"
    if not refs_dir.is_dir():
        issues.append("FAIL [references] missing references/ directory")
    else:
        actual_refs = {
            f"references/{p.name}"
            for p in refs_dir.iterdir()
            if p.is_file() and p.suffix == ".md"
        }
        for sub in refs_dir.iterdir():
            if sub.is_dir():
                issues.append(f"FAIL [references] nested directory not allowed in references/: {sub.name}")
        for orphan in sorted(actual_refs - linked_refs):
            issues.append(f"FAIL [references] orphaned reference file not linked in SKILL.md: {orphan}")

    return issues


def check_evals(root: Path) -> list[str]:
    """Ensure positive and negative eval fixtures exist with prompt.md and expected.md."""
    issues: list[str] = []
    evals_dir = root / "evals"
    if not evals_dir.is_dir():
        return ["FAIL [evals] missing evals/ directory"]

    cases = sorted(p for p in evals_dir.iterdir() if p.is_dir())
    if not cases:
        return ["FAIL [evals] evals/ contains no test cases"]

    positives = [c for c in cases if not c.name.startswith("negative-")]
    negatives = [c for c in cases if c.name.startswith("negative-")]

    if len(positives) < 2:
        issues.append(f"FAIL [evals] expected >= 2 positive eval cases, found {len(positives)}")
    if len(negatives) < 2:
        issues.append(f"FAIL [evals] expected >= 2 negative-* eval cases, found {len(negatives)}")

    for case in cases:
        for req in ("prompt.md", "expected.md"):
            if not (case / req).is_file():
                issues.append(f"FAIL [evals] {case.name} missing {req}")

    return issues


def check_repo_files(root: Path) -> list[str]:
    """Check README.md and MIT LICENSE presence."""
    issues: list[str] = []
    readme = root / "README.md"
    if not readme.is_file() or len(readme.read_text(encoding="utf-8").strip()) < 40:
        issues.append("FAIL [repo] README.md missing or too short")

    lic = root / "LICENSE"
    if not lic.is_file():
        issues.append("FAIL [repo] missing LICENSE file")
    elif "MIT License" not in lic.read_text(encoding="utf-8"):
        issues.append("FAIL [repo] LICENSE must include MIT License text")

    return issues


def validate_repo(root: Path) -> dict[str, list[str]]:
    """Run all validation checks and return grouped issues."""
    return {
        "SKILL.md": check_skill_md(root),
        "evals/": check_evals(root),
        "repo": check_repo_files(root),
    }


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    root = Path(args[0]).resolve() if args else Path(__file__).resolve().parent.parent

    report = validate_repo(root)
    fails = 0
    warns = 0
    for section, issues in report.items():
        if not issues:
            print(f"  PASS  {section}")
            continue
        for item in issues:
            level, msg = item.split(" ", 1)
            print(f"  {level}  {section}: {msg}")
            if level == "FAIL":
                fails += 1
            elif level == "WARN":
                warns += 1

    print(f"\nValidation summary: {fails} fail, {warns} warn")
    if fails:
        print("Undercooked. Fix the FAILs above.")
        return 1
    print("ZERG IT skill validated cleanly.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
