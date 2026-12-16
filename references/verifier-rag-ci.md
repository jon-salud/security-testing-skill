# Specialist Verifier: RAG Isolation, Secrets & CI Supply-Chain Gates

Inspect retrieval stores, logs, memory persistence, manifests, and CI workflows:

1. **Document Retrieval (`RAG`) Tenant Filters:** Verify vector/SQLite retrieval applies `tenant = current_user.tenant` before returning context to the model.
2. **Trace & Log Redaction:** Verify agent execution traces, test failures, and logs strip secrets, tokens, and customer personal data.
3. **Session Memory Isolation:** Verify untrusted chat inputs cannot write persistent rules into cross-user or global memory.
4. **Secrets & Pinned Manifests:** Flag committed credential patterns (`<REDACTED_SECRET>`), floating `latest` MCP/container tags without digests, and unpinned dependencies.
5. **CI Gate Policy:** Flag `continue-on-error: true` or silenced security scanners on protected branches.

Output format per finding: `file:line`, `control_area`, `plain_impact`, `negative_test_skeleton`.
