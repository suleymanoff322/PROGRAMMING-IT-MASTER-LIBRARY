# Canonical Skill Metadata Schema

## Purpose

All Skill packages should expose a consistent set of metadata fields so repository tooling can index, filter, review, and audit them. Existing packages may contain additional legacy or domain-specific fields; keep useful information rather than deleting it during migration.

## Canonical fields

| Field | Type | Requirement | Meaning |
|---|---|---|---|
| `name` | string | Required | Stable unique slug; must match the Skill frontmatter name. |
| `title` | string | Required | Human-readable display title. |
| `category` | string | Required | Repository category or nested category path. |
| `description` | string | Required | Concise capability description. |
| `source_type` | string | Required | `original`, `external`, or `unspecified`. |
| `source_url` | string/null | Required | Exact upstream URL; null for original content or unknown provenance. |
| `source_commit` | string/null | Required | Immutable upstream revision where applicable. |
| `source_path` | string/null | Required | Exact upstream file path where applicable. |
| `license` | string | Required | Verified license identifier or `pending-repository-policy`. Never guess. |
| `reviewed_at` | date/null | Required | Date of the most recent documented review. |
| `review_status` | enum | Required | `discovered`, `quarantined`, `draft`, `reviewed`, `approved`, `active`, or `rejected`. |
| `risk_level` | enum | Required | `low`, `medium`, `high`, or `critical`. |
| `reviewed_by` | string/null | Required | Reviewer or accountable role; null when not reviewed. |
| `execution_required_for_review` | boolean | Required | Whether review requires controlled execution. Default false. |
| `tags` | list[string] | Required | Search and grouping labels. |

## Package path and value rules

- The `category` value must match the package's category directory or a nested category path beneath it. For example, a Skill under `skills/programming/languages/c/` may use `programming/languages`.
- `source_type` is restricted to `original`, `external`, or `unspecified`. Legacy labels such as `original-repository-authored`, `repository-authored`, or `internal` normalize to `original`; unknown labels normalize to `unspecified` unless provenance is verified.
- `review_status` must use one of the lifecycle values above. Legacy `internal-draft` maps to `draft`. Do not infer approval from the existence of files.
- `risk_level` is one of `low`, `medium`, `high`, or `critical`. `execution_required_for_review` must be a YAML boolean.
- `tags` must be a non-empty YAML list of strings.
- Every Skill `SKILL.md` frontmatter `name` must match the metadata `name`; names must be unique across the repository.

## Optional preserved fields

Existing useful fields such as `version`, `subcategory`, `language`, `requires_human_approval_for`, `status`, `origin`, and domain-specific configuration must be preserved unless a separately reviewed migration explicitly replaces them.

## Status mapping

Legacy `status: internal-draft` maps to `review_status: draft`. Legacy `status: approved`, `active`, or `rejected` may map to the same canonical value only when the audit record supports that claim. When evidence is absent or ambiguous, use `draft`; do not upgrade a review status merely because files exist.

## License and provenance

For original repository-authored materials, identify them as original but do not invent an external source URL or an independently verified public license. For external materials, record exact URL, source revision, path, author where known, and license evidence. Missing or unclear licensing means the content must not be copied pending review.

## Migration safety

`scripts/normalize_metadata.py` is a read-only preview by default. When explicitly run with `--write`, it adds only missing fields and creates a matching backup under `.metadata-backups/`. It is a lightweight text migration helper, not a full YAML parser. Review every diff and backup before committing migrated metadata.
