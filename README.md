# Security Verification Router Skill

Companion multi-agent security verification skill for the [Security Testing (Web, API & AI/Agentic Systems) course](https://learn.jonsalud.net/security-testing/).

This skill inspects a **local repository** (`127.0.0.1` / local workspace only) for common Web, API, Access Control, AI/Agentic, RAG, MCP, and CI/CD security testing gaps, and guides parallel read-only verifiers to produce evidence-backed findings with deterministic negative regression test ideas.

## Install

```bash
npx skills add jon-salud/security-testing-skill
```

## Quick Start

Run the zero-dependency surface classifier against a local repository:

```bash
python3 scripts/audit_surface.py /path/to/your-project
```

If installed globally via `npx skills add`:

```bash
SKILL_DIR="${SKILL_DIR:-$HOME/.agents/skills/security-testing-skill}"
python3 "$SKILL_DIR/scripts/audit_surface.py" /path/to/your-project
```

## Included Files

- `SKILL.md` - Router instructions, scope guardrails, and aggregation workflow.
- `scripts/audit_surface.py` - Zero-dependency Python classifier that detects applicable security surfaces in a local codebase.
- `references/verifier-authz.md` - 4-Step Access Control (AuthN, Role Permissions, Object Ownership, Tenant Isolation).
- `references/verifier-web-ssrf.md` - Input validation, XSS/AI Markdown escaping, CSRF/CSP, SSRF, and rate limits.
- `references/verifier-agent-mcp.md` - Prompt/indirect injection, tool approval gates, argument validation, and MCP `aud`/scope checks.
- `references/verifier-rag-ci.md` - Tenant ACL filters, trace/log redaction, memory boundaries, secrets, and CI gates.

## Safety & Scope Guardrails

1. **Read-only & local-only:** Inspect local files and repositories you are authorized to review. Never scan, fuzz, or exploit remote or production URLs.
2. **Secret redaction:** Never print raw `.env` values, API keys, private keys, or live tokens; redact matched credentials to `<REDACTED_SECRET>`.
3. **Formative only:** Findings assist engineers and QA reviewers and never replace deterministic automated CI tests or qualified human security review.

See [SKILL.md](SKILL.md) for the full workflow and [LICENSE](LICENSE) for MIT licensing terms.
