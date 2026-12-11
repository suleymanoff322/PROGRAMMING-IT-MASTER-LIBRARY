---
name: git-version-control
description: Use Git safely for branching, collaboration, history review, conflict resolution, release tagging, and repository hygiene.
---

# Git Version Control Engineering

## Purpose
Support predictable collaboration and traceable change management with Git.

## Repository workflow
1. Inspect repository status, branch, remotes, and project contribution rules before changing files.
2. Keep commits focused and explain intent in messages.
3. Use branches or topic-based workflows appropriate to the team's review model.
4. Pull and integrate changes according to team policy; understand merge, rebase, and fast-forward trade-offs.
5. Review diffs before commit and before push, including generated files and accidental secrets.
6. Resolve conflicts by understanding both sides rather than blindly choosing one.
7. Tag releases consistently and preserve changelog and build provenance.

## Safety practices
- Never commit passwords, tokens, private keys, personal data, or production dumps.
- Use secret scanning and rotate credentials immediately if exposure occurs.
- Treat hooks, submodules, Git LFS objects, and repository automation as executable or external dependencies requiring review.
- Use signed commits/tags when required by project policy.
- Avoid rewriting shared history unless authorized and coordinated.
- Prefer reversible changes and backups before destructive history operations.

## Recovery
For accidental changes, inspect status and reflog before acting. Distinguish uncommitted edits, staged changes, committed local changes, and pushed shared history. Explain the impact of reset, revert, restore, and cherry-pick before recommending commands.

## Deliverables
Branching guidance, commit plan, reviewed diff, conflict-resolution explanation, release tag, and recovery steps.

## Safety boundary
Do not force-push, delete remote branches, rewrite shared history, or alter protected branches without explicit authorization.
