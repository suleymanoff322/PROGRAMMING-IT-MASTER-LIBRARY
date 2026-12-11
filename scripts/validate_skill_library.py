#!/usr/bin/env python3
"""Static structure checker for the Programming & IT Master Library.

Uses only the Python standard library. Reads repository content as text and
never imports or executes SKILL.md content, hooks, installers, scripts, or CI.
This is a structural check, not a full YAML parser or security certification.
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"

SECRET_PATTERNS = {
    "private-key header": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    "GitHub token-like value": re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{30,})\b"),
    "AWS access-key identifier": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
}
LOCAL_LINK = re.compile(r"!??\[[^\]]*\]\(([^)]+)\)")
SCALAR = re.compile(r"^([A-Za-z0-9_-]+):\s*(.*?)\s*$", re.MULTILINE)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def scalar_fields(text: str) -> dict[str, str]:
    """Extract simple top-level YAML-like scalar values without parsing YAML."""
    fields: dict[str, str] = {}
    for key, value in SCALAR.findall(text):
        if value.startswith(("'", '"')) and value.endswith(("'", '"')) and len(value) >= 2:
            value = value[1:-1]
        fields.setdefault(key, value)
    return fields


def check_local_links(markdown_file: Path, errors: list[str]) -> int:
    checked = 0
    for raw_target in LOCAL_LINK.findall(read_text(markdown_file)):
        target = raw_target.strip().split("#", 1)[0].strip()
        if not target or target.startswith(("https://", "http://", "mailto:", "tel:", "data:")):
            continue
        candidate = (markdown_file.parent / target).resolve()
        checked += 1
        if not candidate.exists():
            errors.append(f"{markdown_file.relative_to(ROOT)}: broken local link: {target}")
    return checked


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Skill package structure and metadata.")
    parser.add_argument(
        "--strict-metadata",
        action="store_true",
        help="require every canonical field defined in METADATA_SCHEMA.md",
    )
    args = parser.parse_args()

    if not SKILLS_DIR.is_dir():
        print("ERROR: skills/ directory was not found.")
        return 2

    skill_files = sorted(SKILLS_DIR.rglob("SKILL.md"))
    errors: list[str] = []
    categories: set[str] = set()
    names: dict[str, str] = {}
    secret_scanned = 0
    links_checked = 0

    for skill_file in skill_files:
        relative = skill_file.relative_to(ROOT)
        parts = relative.parts
        if len(parts) < 4:
            errors.append(f"{relative}: expected skills/<category>/<skill>/SKILL.md")
            continue

        category = parts[1]
        categories.add(category)
        package_dir = skill_file.parent
        metadata = package_dir / "metadata.yaml"
        audit = package_dir / "audit.md"

        for required_file in (skill_file, metadata, audit):
            if not required_file.is_file() or required_file.stat().st_size == 0:
                errors.append(f"{required_file.relative_to(ROOT)}: missing or empty")

        if not skill_file.is_file() or not metadata.is_file():
            continue

        skill_text = read_text(skill_file)
        match = re.match(r"\A---\s*\n(.*?)\n---\s*(?:\n|$)", skill_text, re.DOTALL)
        if not match:
            errors.append(f"{relative}: missing or malformed YAML frontmatter")
            frontmatter = {}
        else:
            frontmatter = scalar_fields(match.group(1))

        meta_fields = scalar_fields(read_text(metadata))
        if args.strict_metadata:
            canonical_keys = (
                "name", "title", "category", "description", "source_type",
                "source_url", "source_commit", "source_path", "license",
                "reviewed_at", "review_status", "risk_level", "reviewed_by",
                "execution_required_for_review", "tags",
            )
            for key in canonical_keys:
                if key not in meta_fields:
                    errors.append(f"{metadata.relative_to(ROOT)}: missing canonical field {key}")
            allowed_review = {"discovered", "quarantined", "draft", "reviewed", "approved", "active", "rejected"}
            allowed_risk = {"low", "medium", "high", "critical"}
            allowed_source = {"original", "external", "unspecified"}
            if meta_fields.get("review_status") not in allowed_review:
                errors.append(f"{metadata.relative_to(ROOT)}: invalid review_status")
            if meta_fields.get("risk_level") not in allowed_risk:
                errors.append(f"{metadata.relative_to(ROOT)}: invalid risk_level")
            if meta_fields.get("source_type") not in allowed_source:
                errors.append(f"{metadata.relative_to(ROOT)}: invalid source_type")
            if meta_fields.get("execution_required_for_review") not in {"true", "false"}:
                errors.append(f"{metadata.relative_to(ROOT)}: execution_required_for_review must be true or false")
        for key in ("name", "category"):
            if not meta_fields.get(key):
                errors.append(f"{metadata.relative_to(ROOT)}: missing required field {key}")
        if not (meta_fields.get("status") or meta_fields.get("review_status")):
            errors.append(f"{metadata.relative_to(ROOT)}: expected status or review_status")
        if not (meta_fields.get("description") or meta_fields.get("summary")):
            errors.append(f"{metadata.relative_to(ROOT)}: expected description or summary")
        if not (meta_fields.get("source_type") or meta_fields.get("origin")):
            errors.append(f"{metadata.relative_to(ROOT)}: expected source_type or origin")

        skill_name = frontmatter.get("name", "")
        metadata_name = meta_fields.get("name", "")
        if not skill_name:
            errors.append(f"{relative}: frontmatter name is missing")
        elif metadata_name and skill_name != metadata_name:
            errors.append(f"{relative}: frontmatter name does not match metadata name")

        if metadata_name:
            if metadata_name in names:
                errors.append(f"{metadata.relative_to(ROOT)}: duplicate skill name also used by {names[metadata_name]}")
            else:
                names[metadata_name] = str(relative)

        for file_path in (skill_file, metadata, audit):
            if not file_path.is_file():
                continue
            content = read_text(file_path)
            secret_scanned += 1
            for label, pattern in SECRET_PATTERNS.items():
                if pattern.search(content):
                    errors.append(f"{file_path.relative_to(ROOT)}: possible {label} detected")

    missing_indexes = [
        SKILLS_DIR / category / "README.md"
        for category in sorted(categories)
        if not (SKILLS_DIR / category / "README.md").is_file()
    ]
    errors.extend(f"{path.relative_to(ROOT)}: category index missing" for path in missing_indexes)

    for index_file in (SKILLS_DIR / category / "README.md" for category in sorted(categories)):
        if index_file.is_file():
            links_checked += check_local_links(index_file, errors)

    for required in (
        "README.md",
        "SOURCE_CATALOG.md",
        "SECURITY_POLICY.md",
        "CONTRIBUTING.md",
        "SKILL_AUTHORING_STANDARD.md",
    ):
        if not (ROOT / required).is_file():
            errors.append(f"{required}: required root document missing")

    print(f"Skill packages found: {len(skill_files)}")
    print(f"Unique metadata names: {len(names)}")
    print(f"Categories found: {len(categories)}")
    print(f"Package text files scanned for secret-like patterns: {secret_scanned}")
    print(f"Local category-index links checked: {links_checked}")
    print("Checks: frontmatter, metadata fields, name consistency, sidecars, category indexes, local links, root documents, secret-like patterns")
    print("Limitations: no full YAML parsing, semantic quality review, or security certification.")

    if errors:
        print(f"\nFAILED: {len(errors)} issue(s)")
        for item in errors:
            print(f"- {item}")
        return 1

    print("\nPASS: no configured structural or secret-pattern issues were found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
