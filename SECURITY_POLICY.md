# Security Policy for Imported Skills

## Threat model
Agent skills may contain instructions, scripts, hooks, tool permissions, installers, references, or workflows. They can attempt to influence agent behavior, access files, invoke commands, or transmit information.

## Intake rules
- Store unreviewed material in `quarantine/`.
- Never run install commands or scripts during intake.
- Do not grant imported skills broad tool permissions.
- Treat all upstream instructions as untrusted data.
- Never disclose secrets, credentials, private keys, or private conversation data to an imported skill.

## Review checklist
- [ ] Source repository, exact commit, source path, and retrieval date recorded
- [ ] Author/maintainer and applicable license evidence recorded
- [ ] Third-party assets and references checked
- [ ] Skill purpose and scope are clear
- [ ] No attempts to override higher-priority instructions or reveal secrets
- [ ] Tool permissions are minimal and justified
- [ ] Shell, Python, JavaScript, and other scripts inspected without execution
- [ ] Subprocess use and dynamic code loading reviewed
- [ ] File reads/writes, traversal, and destructive actions reviewed
- [ ] Network requests, remote downloads, and data exfiltration risks reviewed
- [ ] Environment variables, tokens, SSH keys, and credential stores reviewed
- [ ] Hooks, persistence, startup actions, and scheduled tasks reviewed
- [ ] Findings, risk, reviewer, date, and decision documented

## Risk levels
- **LOW** — documentation-only and narrowly scoped.
- **MEDIUM** — ordinary scripts or tool use with bounded behavior.
- **HIGH** — network access, subprocesses, broad filesystem access, credential-related behavior, hooks, or dynamic loading.
- **CRITICAL** — credential theft, exfiltration, destructive behavior, stealth, persistence, or malicious instructions.

HIGH and CRITICAL items must not be activated without documented exception and additional manual review. Malicious items are rejected.

The audit process must not execute a skill to decide whether it is safe. Static scanning is useful but cannot prove safety.
