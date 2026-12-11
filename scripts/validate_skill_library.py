#!/usr/bin/env python3
"""Validate the structure of the Programming & IT Master Library.

This checker is intentionally standard-library-only. It reads repository files
as data; it never imports or executes any SKILL.md content, scripts, hooks,
installers, or workflow definitions.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"

SECRET_PATTERNS = {
    "private-key header": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    "GitHub token-like value": re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{30,})\b"),
    "AWS access-key identifier": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
}
TEXT_SUFFIXES = {".md", ".yaml", ".yml", ".txt", ".json", ".py"}


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def main() -> int:
    if not SKILLS_DIR.is_dir():
        print("ERROR: skills/ directory was not found.")
        return 2

    skill_files = sorted(SKILLS_DIR.rglob("SKILL.md"))
    errors: list[str] = []
    categories: set[str] = set()
    scanned = 0

    for skill_file in skill_files:
        relative = skill_file.relative_to(ROOT)
        parts = relative.parts
        if len(parts) < 4:
            errors.append(f"{relative}: expected skills/<category>/<skill>/SKILL.md")
            continue

        category = parts[1]
        categories.add(category)
        package_dir = skill_file.parent
        sidecars = (package_dir / "metadata.yaml", package_dir / "audit.md")

        if not skill_file.is_file() or skill_file.stat().st_size == 0:
            errors.append(f"{relative}: missing or empty SKILL.md")
            continue

        for sidecar in sidecars:
            if not sidecar.is_file() or sidecar.stat().st_size == 0:
                errors.append(f"{sidecar.relative_to(ROOT)}: missing or empty")

        metadata = package_dir / "metadata.yaml"
        if metadata.is_file():
            metadata_text = read_text(metadata)
            for key in ("name:", "category:", "status:"):
                if key not in metadata_text:
                    errors.append(f"{metadata.relative_to(ROOT)}: missing required field {key}")

        for file_path in (skill_file, *sidecars):
            if not file_path.is_file() or file_path.suffix.lower() not in TEXT_SUFFIXES:
                continue
            content = read_text(file_path)
            scanned += 1
            for label, pattern in SECRET_PATTERNS.items():
                if pattern.search(content):
                    errors.append(f"{file_path.relative_to(ROOT)}: possible {label} detected")

    missing_indexes = [
        f"skills/{category}/README.md"
        for category in sorted(categories)
        if not (SKILLS_DIR / category / "README.md").is_file()
    ]
    errors.extend(f"{path}: category index missing" for path in missing_indexes)

    for required in ("README.md", "SOURCE_CATALOG.md", "SECURITY_POLICY.md", "CONTRIBUTING.md"):
        if not (ROOT / required).is_file():
            errors.append(f"{required}: required root document missing")

    print(f"Skill packages found: {len(skill_files)}")
    print(f"Categories found: {len(categories)}")
    print(f"Text files scanned for secret-like patterns: {scanned}")
    print("Checks: package sidecars, metadata fields, category indexes, root documents, secret-like patterns")
    print("Note: this is a structural/static check, not a full YAML parser or security certification.")

    if errors:
        print(f"\nFAILED: {len(errors)} issue(s)")
        for item in errors:
            print(f"- {item}")
        return 1

    print("\nPASS: no structural issues or configured secret-like patterns were found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
