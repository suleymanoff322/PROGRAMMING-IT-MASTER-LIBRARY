# Contributing

## Adding a skill
1. Register the upstream source in `SOURCE_CATALOG.md`.
2. Record exact upstream commit and source path.
3. Keep unreviewed materials in quarantine.
4. Review license, instructions, references, scripts, and tool permissions.
5. Record findings under `audit/`.
6. Normalize only after approval.
7. Update coverage and import reports.

## Approved skill package
```text
skills/<category>/<skill-name>/
  SKILL.md
  metadata.yaml
  references/
  audit.md
```

Copy only files needed by the skill. Do not copy unrelated repository content.

## Metadata fields
`name`, `description`, `category`, `source_url`, `source_commit`, `source_path`, `license`, `reviewed_at`, `review_status`, `risk_level`, `reviewed_by`.

## Quality requirements
- One clear purpose per skill
- Accurate, concise instructions
- Explicit inputs, outputs, and prerequisites
- Verifiable examples
- Least-privilege permissions
- No secrets
- No unexplained duplicate capabilities

Use descriptive commit messages, for example `docs: add source metadata`, `security: record audit findings`, or `feat: add approved Python testing skill`.
