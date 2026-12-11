#!/usr/bin/env python3
"""Validate Skill package structure, metadata consistency, and category indexes.

Uses only the Python standard library. Reads repository content as text and
never imports or executes Skill instructions, hooks, installers, scripts, or CI.
This is a structural/static check, not a full YAML parser or security certification.
"""
from __future__ import annotations

import argparse
import re
from collections import Counter
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
CANONICAL_FIELDS = (
    "name", "title", "category", "description", "source_type",
    "source_url", "source_commit", "source_path", "license",
    "reviewed_at", "review_status", "risk_level", "reviewed_by",
    "execution_required_for_review", "tags",
)
ALLOWED_SOURCE_TYPES = {"original", "external", "unspecified"}
ALLOWED_REVIEW_STATES = {
    "discovered", "quarantined", "draft", "reviewed",
    "approved", "active", "rejected",
}
ALLOWED_RISK_LEVELS = {"low", "medium", "high", "critical"}

SECRET_PATTERNS = {
    "private-key header": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    "GitHub token-like value": re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{30,})\b"),
    "AWS access-key identifier": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
}
LOCAL_LINK = re.compile(r"!??\[[^\]]*\]\(([^)]+)\)")
TOP_LEVEL_KEY = re.compile(r"^([A-Za-z_][A-Za-z0-9_-]*):(?:\s|$)", re.MULTILINE)
SCALAR = re.compile(r"^([A-Za-z_][A-Za-z0-9_-]*):\s*(.*?)\s*$", re.MULTILINE)
FRONTMATTER = re.compile(r"\A---\s*\n(.*?)\n---\s*(?:\n|$)", re.DOTALL)


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def scalar_fields(text: str) -> dict[str, str]:
    """Read simple top-level scalar fields without pretending to parse full YAML."""
    fields: dict[str, str] = {}
    for key, value in SCALAR.findall(text):
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
            value = value[1:-1]
        fields.setdefault(key, value)
    return fields


def duplicate_top_level_keys(text: str) -> list[str]:
    counts = Counter(TOP_LEVEL_KEY.findall(text))
    return sorted(key for key, count in counts.items() if count > 1)


def tags_are_nonempty_list(text: str) -> bool:
    lines = text.splitlines()
    for index, line in enumerate(lines):
        match = re.match(r"^tags:\s*(.*?)\s*$", line)
        if not match:
            continue
        inline = match.group(1)
        if inline:
            return inline.startswith("[") and inline.endswith("]") and bool(inline[1:-1].strip())
        for following in lines[index + 1:]:
            if following and not following[0].isspace():
                break
            if re.match(r"^\s+-\s*\S+", following):
                return True
        return False
    return False


def is_within(path: Path, parent: Path) -> bool:
    try:
        path.relative_to(parent)
        return True
    except ValueError:
        return False


def markdown_targets(markdown_file: Path, errors: list[str]) -> tuple[int, set[Path]]:
    checked = 0
    targets: set[Path] = set()
    root_resolved = ROOT.resolve()
    for raw_target in LOCAL_LINK.findall(read_text(markdown_file)):
        target = raw_target.strip().split("#", 1)[0].strip()
        if not target or target.startswith(("https://", "http://", "mailto:", "tel:", "data:")):
            continue
        checked += 1
        candidate = (markdown_file.parent / target).resolve()
        if not is_within(candidate, root_resolved):
            errors.append(f"{markdown_file.relative_to(ROOT)}: local link escapes repository: {target}")
            continue
        if not candidate.exists():
            errors.append(f"{markdown_file.relative_to(ROOT)}: broken local link: {target}")
            continue
        targets.add(candidate)
    return checked, targets


def validate_metadata(metadata: Path, skill_file: Path, strict: bool, errors: list[str]) -> dict[str, str]:
    metadata_text = read_text(metadata)
    skill_text = read_text(skill_file)
    fields = scalar_fields(metadata_text)
    relative_meta = metadata.relative_to(ROOT)
    relative_skill = skill_file.relative_to(ROOT)

    duplicates = duplicate_top_level_keys(metadata_text)
    for key in duplicates:
        errors.append(f"{relative_meta}: duplicate top-level metadata key: {key}")

    frontmatter_match = FRONTMATTER.match(skill_text)
    if not frontmatter_match:
        errors.append(f"{relative_skill}: missing or malformed YAML frontmatter")
        frontmatter: dict[str, str] = {}
    else:
        frontmatter = scalar_fields(frontmatter_match.group(1))
        if not frontmatter.get("name"):
            errors.append(f"{relative_skill}: frontmatter name is missing")
        if not frontmatter.get("description"):
            errors.append(f"{relative_skill}: frontmatter description is missing")

    for key in ("name", "category"):
        if not fields.get(key):
            errors.append(f"{relative_meta}: missing required field {key}")

    skill_name = frontmatter.get("name", "")
    metadata_name = fields.get("name", "")
    if skill_name and metadata_name and skill_name != metadata_name:
        errors.append(f"{relative_skill}: frontmatter name does not match metadata name")

    if not fields.get("title", "").strip():
        errors.append(f"{relative_meta}: title is missing or empty")
    if not (fields.get("description") or fields.get("summary")):
        errors.append(f"{relative_meta}: description/summary is missing or empty")
    if not (fields.get("source_type") or fields.get("origin")):
        errors.append(f"{relative_meta}: source_type/origin is missing")

    if strict:
        for key in CANONICAL_FIELDS:
            if key not in fields:
                errors.append(f"{relative_meta}: missing canonical field {key}")

        if fields.get("source_type") not in ALLOWED_SOURCE_TYPES:
            errors.append(f"{relative_meta}: invalid source_type (allowed: {', '.join(sorted(ALLOWED_SOURCE_TYPES))})")
        if fields.get("review_status") not in ALLOWED_REVIEW_STATES:
            errors.append(f"{relative_meta}: invalid review_status")
        if fields.get("risk_level") not in ALLOWED_RISK_LEVELS:
            errors.append(f"{relative_meta}: invalid risk_level")
        if fields.get("execution_required_for_review") not in {"true", "false"}:
            errors.append(f"{relative_meta}: execution_required_for_review must be true or false")
        if not tags_are_nonempty_list(metadata_text):
            errors.append(f"{relative_meta}: tags must be a non-empty YAML list")
        reviewed_at = fields.get("reviewed_at", "")
        if reviewed_at not in {"", "null", "~"}:
            try:
                date.fromisoformat(reviewed_at)
            except ValueError:
                errors.append(f"{relative_meta}: reviewed_at must be ISO YYYY-MM-DD or null")
        for optional_nullable in ("source_url", "source_commit", "source_path", "reviewed_by"):
            value = fields.get(optional_nullable)
            if value is not None and not value.strip():
                errors.append(f"{relative_meta}: {optional_nullable} must be a non-empty value or null")

        relative_parts = metadata.relative_to(ROOT).parts
        expected_category = "/".join(relative_parts[1:-2])
        actual_category = fields.get("category", "")
        if actual_category != expected_category and not actual_category.startswith(expected_category + "/"):
            errors.append(
                f"{relative_meta}: category '{actual_category}' does not match package path '{expected_category}'"
            )

    return fields


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate all Skill package structures and metadata.")
    parser.add_argument(
        "--strict-metadata",
        action="store_true",
        help="require all canonical metadata fields, valid enum values, tags, dates, and category/path alignment",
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
    category_targets: dict[str, set[Path]] = {}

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

        fields = validate_metadata(metadata, skill_file, args.strict_metadata, errors)
        metadata_name = fields.get("name", "")
        if metadata_name:
            if metadata_name in names:
                errors.append(
                    f"{metadata.relative_to(ROOT)}: duplicate Skill name also used by {names[metadata_name]}"
                )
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

    for category in sorted(categories):
        index_file = SKILLS_DIR / category / "README.md"
        if not index_file.is_file():
            errors.append(f"{index_file.relative_to(ROOT)}: category index missing")
            continue
        checked, targets = markdown_targets(index_file, errors)
        links_checked += checked
        category_targets[category] = targets

    for skill_file in skill_files:
        category = skill_file.relative_to(SKILLS_DIR).parts[0]
        index_file = SKILLS_DIR / category / "README.md"
        if not index_file.is_file():
            continue
        targets = category_targets.get(category, set())
        skill_dir = skill_file.parent.resolve()
        skill_resolved = skill_file.resolve()
        covered = any(
            target == skill_dir or target == skill_resolved or target in skill_dir.parents
            for target in targets
        )
        if not covered:
            errors.append(
                f"{index_file.relative_to(ROOT)}: Skill is not linked in category index: {skill_file.parent.name}"
            )

    for required in (
        "README.md",
        "SOURCE_CATALOG.md",
        "SECURITY_POLICY.md",
        "CONTRIBUTING.md",
        "SKILL_AUTHORING_STANDARD.md",
        "METADATA_SCHEMA.md",
    ):
        if not (ROOT / required).is_file():
            errors.append(f"{required}: required root document missing")

    print(f"Skill packages found: {len(skill_files)}")
    print(f"Unique metadata names: {len(names)}")
    print(f"Categories found: {len(categories)}")
    print(f"Package text files scanned for secret-like patterns: {secret_scanned}")
    print(f"Local category-index links checked: {links_checked}")
    print(f"Strict canonical metadata mode: {'ON' if args.strict_metadata else 'OFF'}")
    print("Checks: frontmatter, sidecars, required fields, duplicate keys/names, category path, index coverage/links, root docs, secret-like patterns")
    print("Limitations: lightweight YAML text checks only; no full YAML parser, semantic/technical review, or security certification.")

    if errors:
        print(f"\nFAILED: {len(errors)} issue(s)")
        for item in errors:
            print(f"- {item}")
        return 1

    print("\nPASS: no configured structural or metadata issues were found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
