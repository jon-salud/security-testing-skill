# Specialist Verifier: Access Control & Tenant Isolation (4-Step Check)

Inspect routes, middleware, and queries in order:

1. **Authentication (Who is the user?):**
   - Verify tokens validate signature and reject `alg: "none"` or weak hardcoded secrets.
   - Verify unauthenticated calls to protected endpoints return `401`.
2. **Role Permissions (What may this role do?):**
   - Check admin-only routes enforce role checks (`403` for `member`) rather than hiding UI buttons.
   - Check profile/update endpoints reject mass-assignment of `role`, `tenant`, or `is_admin`.
3. **Object Ownership (May this user touch this record?):**
   - Verify single-record endpoints (`GET /tickets/:id`, attachments) check `record.owner == current_user` (or explicit shared ACL).
4. **Tenant Isolation (May this request cross customer boundaries?):**
   - Verify every query filters by `tenant` derived from the verified token, never from a client-supplied body/header.

Output format per finding: `file:line`, `step (1-4)`, `plain_impact`, `negative_test_skeleton`.
