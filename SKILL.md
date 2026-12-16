---
name: security-testing-skill
description: Read-only, stack-aware router and parallel multi-agent security verification skill for Web, API, AuthZ, AI/Agentic, RAG/MCP, and CI supply-chain checks. Formative only; never replaces deterministic CI tests or qualified human R3 sign-off.
---

# Security Verification Router (Parallel Multi-Agent)

Use this skill to inspect a **local repository** (`127.0.0.1` / local workspace only) for common Web, API, Access Control, AI/Agentic, RAG, and CI/CD security testing gaps, and produce evidence-backed findings plus deterministic regression test skeletons.

Install standalone via:

```bash
npx skills add jon-salud/security-testing-skill
```

## Mandatory Safety & Scope Guardrails

1. **Read-only & local-only:** Inspect files and run `scripts/audit_surface.py` on local codebases only. **Never** scan, fuzz, or exploit remote/production URLs.
2. **Secret redaction:** **Never** print raw `.env` values, API keys, private keys, or live tokens in reports. Redact matched credentials to `<REDACTED_SECRET>`.
3. **Formative only (not high-stakes sign-off):** Findings assist engineers and QA reviewers; they **never** replace deterministic automated tests or qualified human security review.
4. **Evidence required:** Every reported issue must include an exact file path, line range, plain-language explanation, and a negative regression test idea.

## Step 1 · Inspect Repo Surface

Point `SKILL_DIR` at your installed skill directory (or run from a clone of `security-testing-skill`) and run the zero-dependency surface classifier against your target project:

```bash
SKILL_DIR="${SKILL_DIR:-$HOME/.agents/skills/security-testing-skill}"
python3 "$SKILL_DIR/scripts/audit_surface.py" /path/to/your-project
```

*(If running from inside a local clone of `security-testing-skill`, `python3 scripts/audit_surface.py /path/to/your-project` resolves from the skill root.)*

## Step 2 · Fan Out to Applicable Parallel Verifiers

Dispatch **only** the specialist verifiers matching the detected surfaces in parallel (read-only):

| Detected Surface | Specialist Reference | Focus |
|---|---|---|
| Auth middleware, JWT/sessions, multi-tenant routes, admin endpoints | `references/verifier-authz.md` | 4-Step Access Control (AuthN, Role Permissions, Object Ownership, Tenant Isolation) |
| HTTP handlers, templates, Markdown renderers, outbound URLs, login | `references/verifier-web-ssrf.md` | Input validation, XSS/AI Markdown escaping, CSRF/CSP, SSRF, rate limits |
| LLM prompts, tool/function schemas, MCP configs/proxies | `references/verifier-agent-mcp.md` | Prompt/indirect injection, tool approval gates, argument validation, MCP `aud`/scope |
| Vector/RAG queries, session memory, GitHub Actions, lockfiles | `references/verifier-rag-ci.md` | Tenant ACL filters, trace/log redaction, memory boundaries, secrets & CI gates |

## Step 3 · Aggregate & Verify

1. Deduplicate findings by `(file, line, boundary)`.
2. Present severity using plain-language impact + reproduction condition.
3. Pair each finding with a deterministic `unittest` / `pytest` / Playwright negative test skeleton.
4. Confirm fixes by running the repository's own test suite locally.
