# Day 11 - Plan and Threat Model

import sys
import pathlib

sys.path.insert(0, "practice-app")
from app import app

risk = {
    "/login": "SQL injection, guessing passwords; no account lockout",
    "/search": "XSS in search text; unsafe special character handling",
    "/comments": "Stored XSS in comments; no comment length restriction",
    "/admin": "Anyone can open it (no login check); unauthorized data access",
    "/": "Missing headers, debug mode; error messages may expose information"
}

rows = []

for rule in sorted(app.url_map.iter_rules(), key=lambda r: r.rule):
    if rule.endpoint == "static":
        continue

    methods = ",".join(
        sorted(m for m in rule.methods if m in ("GET", "POST"))
    )

    rows.append(
        f"| {rule.rule} | {methods} | {risk.get(rule.rule, 'Risk needs review')} |"
    )

pathlib.Path("project").mkdir(exist_ok=True)

pathlib.Path("project/THREATS.md").write_text(
    "# Threat model\n\n"
    "| Entry point | Methods | Main risk |\n"
    "|---|---|---|\n"
    + "\n".join(rows) + "\n"
)

print("\n".join(rows))
print("\nEntry points:", len(rows), "| saved project/THREATS.md")
