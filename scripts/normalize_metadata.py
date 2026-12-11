#!/usr/bin/env python3
"""Safely add missing canonical metadata fields to Skill packages.

Default mode is a read-only preview. Pass --write to modify files. Before each
change, the original metadata file is copied to .metadata-backups/ preserving
its repository-relative path. Existing values are never overwritten.

This is a small YAML-text migration helper, not a general YAML parser.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
BACKUPS = ROOT / ".metadata-backups"
TOP_LEVEL_KEY = re.compile(r"^([A-Za-z_][A-Za-z0-9_-]*):(?:\s|$)", re.MULTILINE)
FRONTMATTER = re.compile(r"\A---\s*\n(.*?)\n---\s*(?:\n|$)", re.DOTALL)
SCALAR = re.compile(r"^([A-Za-z_][A-Za-z0-9_-]*):\s*(.*?)\s*$", re.MULTILINE)


def parse_simple_fields(text: str) -> dict[str, str]:
    fields: dict[str, str] = {}
    for key, value in SCALAR.findall(text):
        fields.setdefault(key, value.strip().strip('"').strip("'"))
    return fields


def yaml_string(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def missing_fields(metadata_text: str, skill_text: str, audit_text: str, package_name: str, category: str) -> list[str]:
    existing = set(TOP_LEVEL_KEY.findall(metadata_text))
    frontmatter_match = FRONTMATTER.match(skill_text)
    frontmatter = parse_simple_fields(frontmatter_match.group(1)) if frontmatter_match else {}

    current = parse_simple_fields(metadata_text)
    name = current.get("name") or frontmatter.get("name") or package_name
    title = current.get("title") or name.replace("-", " ").title()
    description = (
        current.get("description")
        or current.get("summary")
        or frontmatter.get("description")
        or "See SKILL.md for the skill purpose, workflow, and safety boundaries."
    )

    legacy_status = (current.get("status") or "").lower()
    audit_lower = audit_text.lower()
    audit_supports_approval = "review status:** approved" in audit_lower or "status: approved" in audit_lower
    audit_supports_active = "review status:** active" in audit_lower or "status: active" in audit_lower
    mapped_review_status = {
        "approved": "approved" if audit_supports_approval else "draft",
        "active": "active" if audit_supports_active else "draft",
        "rejected": "rejected" if "rejected" in audit_lower else "draft",
        "internal-draft": "draft",
        "draft": "draft",
        "discovered": "discovered",
        "quarantined": "quarantined",
    }.get(legacy_status, "draft")

    values: list[tuple[str, str]] = [
        ("name", yaml_string(name)),
        ("title", yaml_string(title)),
        ("category", yaml_string(current.get("category") or category)),
        ("description", yaml_string(description)),
        ("source_type", yaml_string(
            "original" if (current.get("source_type") or current.get("origin") or "").lower() in {"original", "original-repository-authored", "repository-authored", "internal"}
            else "external" if (current.get("source_type") or current.get("origin") or "").lower() == "external"
            else "unspecified"
        )),
        ("source_url", "null"),
        ("source_commit", "null"),
        ("source_path", "null"),
        ("license", yaml_string(current.get("license") or "pending-repository-policy")),
        ("reviewed_at", "null"),
        ("review_status", yaml_string(current.get("review_status") or mapped_review_status)),
        ("risk_level", yaml_string(current.get("risk_level") or "medium")),
        ("reviewed_by", "null"),
        ("execution_required_for_review", "false"),
        ("tags", ""),
    ]

    additions: list[str] = []
    for key, value in values:
        if key in existing:
            continue
        if key == "tags":
            additions.extend([f"tags:", f"  - {yaml_string(name)}"])
        else:
            additions.append(f"{key}: {value}")
    return additions


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="write changes; default is preview only")
    args = parser.parse_args()

    if not SKILLS.is_dir():
        print("ERROR: skills/ directory not found.", file=sys.stderr)
        return 2

    metadata_files = sorted(SKILLS.rglob("metadata.yaml"))
    changed = 0
    total_additions = 0
    if args.write:
        collisions = []
        for metadata in metadata_files:
            backup = (BACKUPS / metadata.relative_to(ROOT)).with_suffix(metadata.suffix + ".bak")
            if backup.exists():
                collisions.append(backup.relative_to(ROOT))
        if collisions:
            print("ERROR: backup files already exist; refusing to start migration:", file=sys.stderr)
            for path in collisions:
                print(f"- {path}", file=sys.stderr)
            return 3

    for metadata in metadata_files:
        skill_file = metadata.parent / "SKILL.md"
        if not skill_file.is_file():
            print(f"SKIP {metadata.relative_to(ROOT)}: SKILL.md missing")
            continue

        original = metadata.read_text(encoding="utf-8")
        skill_text = skill_file.read_text(encoding="utf-8")
        audit_file = metadata.parent / "audit.md"
        audit_text = audit_file.read_text(encoding="utf-8") if audit_file.is_file() else ""
        relative = metadata.relative_to(ROOT)
        parts = relative.parts
        category = "/".join(parts[1:-2]) if len(parts) > 3 else (parts[1] if len(parts) > 2 else "uncategorized")
        additions = missing_fields(original, skill_text, audit_text, metadata.parent.name, category)

        if not additions:
            continue

        changed += 1
        total_additions += len(additions)
        print(f"{'WRITE' if args.write else 'PREVIEW'} {relative}: add {', '.join(line.split(':', 1)[0] for line in additions if not line.startswith('  - '))}")

        if not args.write:
            continue

        backup = (BACKUPS / relative).with_suffix(metadata.suffix + ".bak")
        backup.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(metadata, backup)

        new_text = original.rstrip() + "\n\n# Canonical fields added by scripts/normalize_metadata.py\n" + "\n".join(additions) + "\n"
        metadata.write_text(new_text, encoding="utf-8")

    print(f"Metadata files inspected: {len(metadata_files)}")
    print(f"Files requiring additions: {changed}")
    print(f"Fields to add: {total_additions}")
    if args.write:
        print(f"Backups saved under: {BACKUPS.relative_to(ROOT)}")
    else:
        print("Preview only: no files were modified. Re-run with --write to apply.")
    print("Existing metadata values are preserved. Review the diff before committing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
