#!/usr/bin/env python3
"""Read-only, secret-redacting surface classifier for security-testing-skill."""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Dict, List

SKIP_DIRS = {".git", ".venv", "venv", "node_modules", "__pycache__", "dist"}
SECRET_PATTERNS = [
    re.compile(r"sk-live-[A-Za-z0-9-]+"),
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"-----BEGIN [A-Z ]+PRIVATE KEY-----"),
]


def scan_repo(root: Path) -> Dict[str, object]:
    surfaces = {"authz": [], "web_ssrf": [], "agent_mcp": [], "rag_ci": []}
    alerts: List[Dict[str, str]] = []

    for path in sorted(root.rglob("*")):
        if any(part in SKIP_DIRS for part in path.parts) or not path.is_file():
            continue
        if path.suffix not in {".py", ".js", ".ts", ".yml", ".yaml", ".json", ".txt", ".md"}:
            continue
        rel = str(path.relative_to(root))
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue

        low = text.lower()
        if any(k in low for k in ("authorization", "jwt", "tenant", "role")):
            surfaces["authz"].append(rel)
        if any(k in low for k in ("content-security-policy", "csrf", "html.escape", "webhook", "urlparse")):
            surfaces["web_ssrf"].append(rel)
        if any(k in low for k in ("tool", "mcp", "prompt", "agent")):
            surfaces["agent_mcp"].append(rel)
        if any(k in low for k in ("rag", "memory", "continue-on-error", "sha256", "workflow")):
            surfaces["rag_ci"].append(rel)

        # Avoid flagging intentional test assertions that search for anti-patterns
        if rel.startswith("tests/"):
            continue
        for lineno, line in enumerate(text.splitlines(), start=1):
            if "continue-on-error: true" in line:
                alerts.append({"file": rel, "line": str(lineno), "kind": "ci_gate_silenced", "detail": "Found continue-on-error: true"})
            for pat in SECRET_PATTERNS:
                if pat.search(line):
                    alerts.append({"file": rel, "line": str(lineno), "kind": "potential_secret", "detail": "Matched credential pattern (<REDACTED_SECRET>)"})

    return {
        "repo": str(root),
        "mode": "read_only_formative",
        "recommended_verifiers": [k for k, v in surfaces.items() if v],
        "surface_counts": {k: len(v) for k, v in surfaces.items()},
        "alerts": alerts,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Classify local repo security testing surfaces (read-only).")
    parser.add_argument("target", nargs="?", default=".", help="Local directory to inspect")
    args = parser.parse_args()
    result = scan_repo(Path(args.target).resolve())
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
