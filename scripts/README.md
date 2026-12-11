# Maintenance Scripts

Only reviewed maintenance utilities belong here. Scripts must be documented, narrowly scoped, and safe by default.

Do not place unreviewed upstream skill scripts here. Never commit credentials or secrets.

## Available tools

### `validate_skill_library.py`

Run from the repository root:

```bash
python scripts/validate_skill_library.py --strict-metadata
```

Checks all Skill packages for required files, frontmatter, canonical metadata fields, enum values, duplicate keys and Skill names, tag format, category-path alignment, category-index coverage and links, root documents, and selected secret-like patterns.

### `normalize_metadata.py`

Preview missing canonical fields without changing files:

```bash
python scripts/normalize_metadata.py
```

Only after reviewing the preview and confirming a clean Git working tree, apply the migration:

```bash
python scripts/normalize_metadata.py --write
```

The migration preserves existing metadata and writes backups under `.metadata-backups/`. Do not overwrite or delete those backups before reviewing the resulting diff.

## Continuous integration

`.github/workflows/skill-library-validation.yml` runs automatically on every push and pull request. It compiles both maintenance scripts, verifies that the metadata preview has no pending additions, and runs the strict validator. It can also be started manually through GitHub Actions.

The workflow needs only `contents: read`; it does not use repository secrets or write permissions. Action dependencies are pinned to immutable commit SHAs.

Latest verified GitHub Actions run: [Skill Library Validation](https://github.com/suleymanoff322/PROGRAMMING-IT-MASTER-LIBRARY/actions/runs/48781085224) — successful on 2026-12-11.
