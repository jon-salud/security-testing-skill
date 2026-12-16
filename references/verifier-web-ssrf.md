# Specialist Verifier: Web Input/Output, Headers & SSRF

Inspect HTTP handlers, UI renderers, and outbound fetchers:

1. **SQL & Command Inputs:** Verify parameterized queries (`?` / `$1`) instead of string interpolation.
2. **HTML & AI Markdown Rendering:** Verify user comments and AI Markdown output are escaped or sanitized before DOM insertion (`XSS`).
3. **CSRF, CSP & Cookies:** Verify state-changing requests validate anti-forgery tokens, `Content-Security-Policy` restricts scripts, and cookies set `HttpOnly` + `SameSite`.
4. **Outbound Requests (`SSRF`):** Verify webhook/URL fetchers allow-list HTTPS hosts and block loopback (`127.0.0.1`), private ranges, and cloud metadata (`169.254.169.254`).
5. **Rate Limits & Error Hygiene:** Verify login/OTP routes throttle repeated failures (`429`) and never return raw stack traces.

Output format per finding: `file:line`, `boundary`, `plain_impact`, `negative_test_skeleton`.
