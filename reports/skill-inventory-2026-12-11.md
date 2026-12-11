# Skill Library Inventory — 2026-12-11

## Repository snapshot

- Repository: `suleymanoff322/PROGRAMMING-IT-MASTER-LIBRARY`
- Branch: `main`
- Skill packages: **116**
- Categories: **20**
- Total repository files: **387**
- Category README indexes: **20**
- Missing `metadata.yaml` sidecars: **0**
- Missing `audit.md` sidecars: **0**
- Missing category README indexes: **0**
- Git tree listing: complete (`truncated: false`)

## Skills by category

| Category | Skill packages |
|---|---:|
| Programming and languages | 21 |
| AI and ML | 9 |
| DevOps | 8 |
| Networking | 8 |
| Cybersecurity | 7 |
| Backend | 6 |
| Databases | 6 |
| Web | 5 |
| Game development | 4 |
| Hardware | 4 |
| Mobile | 4 |
| Testing | 4 |
| Cloud | 3 |
| Data engineering | 3 |
| Systems administration | 3 |
| Media production | 13 |
| Blockchain | 2 |
| Computer science | 2 |
| Robotics | 2 |
| Software architecture | 2 |
| **Total** | **116** |

## Media production coverage

The media-production category contains 13 original repository-authored drafts:

1. AI Video Generation and Production
2. Video Editing and Post-Production
3. Video Frame, Shot Editing, and Continuity
4. Short-Form Video and YouTube Shorts Editing
5. Audio Editing and Sound Design
6. Dialogue and Voiceover Editing
7. Audio Mixing and Mastering for Video
8. Music and Soundtrack Editing for Video
9. English Video Editing and Localization
10. German Video Editing and Localization
11. Subtitle and Caption Production
12. AI Dubbing and Lip-Sync Localization
13. Color Grading and Visual Finishing

The guidance is tool-agnostic and can be adapted to AI video generators and editing/audio workstations. Confirm each platform's current features, export requirements, and licensing terms before use. English localization covers spoken naturalness and locale selection; German localization covers formality, idiom, grammar, pronunciation, compounds, and subtitle layout.

## Structural validation

The GitHub recursive tree was inspected from the `main` branch. All 116 Skill packages had both required sidecars, all 20 category README indexes existed, and the tree response was complete.

This is a repository structure check. It does not establish that all technical recommendations are current, every YAML document parses under every YAML implementation, or any Skill is safe for autonomous production execution. The local validator remains a structural/static aid, not security certification.

## Recent work

- Added 13 media-production Skill packages with `SKILL.md`, `metadata.yaml`, and `audit.md`.
- Added `skills/media-production/README.md` and updated the root README.
- Expanded the Skill authoring standard with audio/video rights, consent, synthetic voice, dubbing, lip-sync, and language-review requirements.
- Added canonical metadata schema and a backup-first, preview-by-default metadata normalization utility.
- Strengthened the repository validator with strict metadata mode, frontmatter/name consistency, duplicate-name detection, and local category-index link checks.

## Maintenance commands

Preview missing canonical metadata fields:

```bash
python scripts/normalize_metadata.py
```

Apply the metadata migration only after reviewing the preview and ensuring a clean working tree:

```bash
python scripts/normalize_metadata.py --write
```

Run the standard structural validator:

```bash
python scripts/validate_skill_library.py
```

Require all canonical metadata fields:

```bash
python scripts/validate_skill_library.py --strict-metadata
```

The migration helper preserves existing fields and creates backups under `.metadata-backups/`. Both utilities are lightweight text-based tools; they are not full YAML parsers or security certifications.
