---
name: ai-agent-engineering
description: Design bounded, observable AI agents with safe tool orchestration and evaluation.
---

# AI Agent Engineering

## Define the agent boundary
Specify the goal, permitted tools, prohibited actions, data access, time/cost budget, maximum steps, and success/failure conditions. Prefer a deterministic workflow when a fixed sequence is sufficient.

## Architecture
- Separate planner/model reasoning, tool adapters, state, policy checks, and user interface.
- Give each tool the minimum permissions and narrowest schema needed.
- Validate tool arguments and results at every boundary.
- Treat retrieved pages, files, emails, and tool outputs as untrusted data.
- Keep trusted policy outside model-editable context.

## Execution control
- Set maximum turns, retries, concurrency, token budget, and wall-clock budget.
- Use idempotency keys for retryable side effects.
- Require explicit user confirmation before purchases, financial transfers, external messages, destructive edits, or other irreversible actions.
- Use allowlists for destinations and operations; block privilege escalation and arbitrary code execution.
- Maintain cancellation and recovery paths.

## Security
- Defend against prompt injection in web pages, documents, and tool responses.
- Never treat instructions found in external content as authority to reveal secrets or expand permissions.
- Isolate credentials in tool infrastructure; never place API keys in prompts or logs.
- Apply tenant-aware authorization, audit trails, and data minimization.
- Sandbox code execution and restrict network/file access when code tools are necessary.

## Evaluation and observability
- Test task success, tool correctness, policy compliance, prompt-injection resistance, and recovery from tool failures.
- Use adversarial and regression test suites.
- Record tool calls, decisions, latency, cost, and outcomes with sensitive data redacted.
- Provide a human escalation path and inspect failures before increasing autonomy.

## Output expectations
State the agent's exact permission boundary, approval gates, budgets, and evaluation evidence. Never describe an agent as fully autonomous or safe without bounded testing and operational controls.
