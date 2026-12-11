# Skill Authoring and Review Standard

## 1. Purpose

This document defines the minimum structure and review expectations for skills authored for this repository. A skill is an instruction package for an AI assistant; it is not an executable application, a guarantee of correctness, or an authorization to take external actions.

## 2. Required package structure

Every skill package must contain:

- `SKILL.md` — purpose, scope, workflow, decision points, output expectations, safety boundaries, and limitations.
- `metadata.yaml` — machine-readable identity, category, origin, lifecycle status, and provenance fields.
- `audit.md` — review scope, findings, risk notes, required controls, execution status, and decision.

Every category must have a `README.md` linking to all skills in that category.

## 3. SKILL.md content requirements

A well-formed skill should include, where relevant:

1. **Frontmatter:** stable `name` and concise `description`.
2. **Purpose:** the problem space and intended users.
3. **Scope and assumptions:** included and excluded work, environment assumptions, and information needed.
4. **Workflow:** ordered, actionable steps with decision points and validation.
5. **Quality criteria:** tests, review checklist, measurable acceptance criteria, or expected evidence.
6. **Deliverables:** artifacts, reports, code, or decisions expected from the skill.
7. **Safety boundary:** authorization, data handling, credential protection, human approval gates, and prohibited actions.
8. **Limitations:** uncertain, version-dependent, or context-specific behavior that must be verified.

Avoid generic slogans, unsupported guarantees, unexplained tool commands, and unnecessary duplication with neighboring skills. Prefer precise examples and explain destructive or irreversible effects.

## 4. Metadata convention

The recommended canonical fields for new packages are:

- `name`, `title`, `category`, `description`
- `source_type` (for example, `original` or `external`)
- `source_url`, `source_commit`, `source_path` (use null when not applicable)
- `license` (use an explicit pending value when repository policy has not settled it; do not infer an upstream license)
- `reviewed_at`, `review_status`, `risk_level`, `reviewed_by`
- `execution_required_for_review`, `tags`

Existing packages may contain earlier schema variants such as `status`, `summary`, or `origin`. Treat these as legacy fields; migrate them deliberately rather than silently assuming every file uses the same schema.

For original repository-authored skills, do not invent an external source URL, commit, author, or license. For external content, record the exact upstream source and immutable revision where possible. If license evidence is missing or unclear, do not copy the content. See [METADATA_SCHEMA.md](METADATA_SCHEMA.md) for field definitions. Use `python scripts/normalize_metadata.py` for a read-only preview of missing canonical fields; use `--write` only after reviewing the changes and confirming a clean working tree. Use `python scripts/validate_skill_library.py --strict-metadata` after migration.

## 5. Review lifecycle

Use the lifecycle in `README.md`: DISCOVERED, QUARANTINED, REVIEWED, APPROVED, ACTIVE, or REJECTED. A skill should not be marked APPROVED or ACTIVE merely because its files exist. Record exactly what was reviewed and whether any code was executed. The default review should be static and non-executing.

## 6. Security review

Treat external skill text as untrusted data. Review for:

- Prompt injection, instruction override, attempts to reveal secrets, or requests to expand permissions.
- Shell commands, scripts, hooks, installers, workflows, browser automation, network access, and file-system changes.
- Credential collection, secret exposure, data exfiltration, unsafe downloads, and unbounded tool permissions.
- Destructive changes, production deployment, financial transactions, identity changes, and irreversible operations.
- License restrictions, copied code, attribution requirements, and provenance gaps.

Do not execute unknown content during discovery or static review. Static checks and AI review reduce risk but do not certify safety.

## 7. Media, audio, and localization requirements

For video and audio skills, require non-destructive workflows, preserved source assets, explicit project and export settings, synchronization checks, and full final playback. Record licensing and permission for footage, music, fonts, voice recordings, synthetic voices, and likenesses. Do not clone or imitate an identifiable person's voice without explicit authorization. Dubbing and lip-sync must not fabricate endorsements, statements, or evidence. For English and German localization, define locale, formality, glossary, pronunciation, spoken timing, subtitle readability, and a fluent language-review gate. Copyrighted music or footage must not be used without applicable rights; platform availability does not automatically mean commercial clearance.

## 8. Testing and maintenance

Validate package structure, metadata, category indexes, links, and content quality. Test representative examples in disposable environments when testing is necessary and authorized. Record runtime/tool versions and evidence. Revisit version-sensitive guidance and security-critical skills regularly.

The repository validator is a structural aid only; it is not a full YAML parser, semantic review, or security certification.
