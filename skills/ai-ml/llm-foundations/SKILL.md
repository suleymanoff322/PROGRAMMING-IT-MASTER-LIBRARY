---
name: llm-foundations
description: Understand and build applications using large language models, prompts, context, and evaluation.
---

# LLM Foundations

## Application framing
Define the task, users, success criteria, risk level, latency and cost budgets, data sensitivity, and whether a deterministic or retrieval-based solution would be better than an LLM.

## Model selection
- Compare model capability, context window, tool support, latency, cost, deployment location, and data-handling terms.
- Test candidate models on representative tasks and edge cases rather than relying only on benchmark claims.
- Distinguish model knowledge from retrieved evidence and current external data.
- Set output constraints and validate structured outputs against schemas.

## Prompt and context design
- State role, task, constraints, source hierarchy, and desired output clearly.
- Treat user content, retrieved documents, and tool outputs as untrusted data, not instructions.
- Separate trusted instructions from quoted or retrieved content.
- Include only relevant context; manage truncation and token budgets deliberately.
- Avoid putting secrets or unnecessary personal data in prompts.

## Reliability and evaluation
- Build a representative evaluation set before tuning prompts.
- Measure factuality, task success, refusal behavior, robustness, latency, and cost.
- Test ambiguous inputs, adversarial instructions, prompt injection, and unsupported questions.
- Use deterministic validation for critical rules; do not rely on the model alone for authorization or safety decisions.
- Log safely with redaction and retention limits.

## Tool use and human oversight
- Give tools narrow permissions and validate every argument and result.
- Require confirmation for irreversible, financial, external, or sensitive actions.
- Apply least privilege, rate limits, timeouts, and audit trails.
- Provide human review for high-impact decisions and clear escalation paths.

## Output expectations
Explain model/version assumptions, evidence limitations, evaluation coverage, and failure modes. Never imply an LLM is always factual or a replacement for required human judgment.
