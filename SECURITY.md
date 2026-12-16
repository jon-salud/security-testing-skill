# Security Policy

## Scope and Safe Use

This skill is a read-only, local-only verification guide and surface classifier for the [Security Testing course](https://learn.jonsalud.net/security-testing/).

- Only inspect local repositories you are authorized to review. Never scan, fuzz, or test remote or production URLs without explicit written authorization.
- Matched credentials and secret values must always be redacted in output (`<REDACTED_SECRET>`).
- Findings are formative aids only and do not replace deterministic automated tests or qualified human security review.

## Reporting Security Issues

If you discover a security issue in `scripts/audit_surface.py` or the skill instructions (for example, unsafe command behavior or unintended secret leakage), please report it privately:

- Use **GitHub Private Vulnerability Reporting** on this repository (if enabled), or
- Email `me@jonsalud.net` with a description and reproduction steps.
