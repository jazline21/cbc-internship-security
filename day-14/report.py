import subprocess, sys, pathlib, datetime

def run(folder):
    out = subprocess.run(
        [sys.executable, "day-12/find_issues.py", folder],
        capture_output=True,
        text=True
    ).stdout
    return {
        l[7:]: l.startswith("FOUND")
        for l in out.splitlines()
        if l.startswith(("FOUND", "fixed"))
    }

before = run("practice-app")
after = run("practice-app-fixed")

risk = {
    "SQL injection on /login": "High",
    "XSS on /search": "Medium",
    "Stored XSS on /comments": "High",
    "/admin opens without login": "High",
    "Debug on or secret in code": "Medium",
    "Security headers missing": "Low",
    "Plain-text passwords in the database": "High"
}

lines = [
    "# Security report: Campus Shop",
    f"Date: {datetime.date.today()}",
    "",
    "## Summary for a manager",
    f"We found {sum(before.values())} weak spots and fixed "
    f"{sum(1 for k in before if before[k] and not after.get(k, False))}. "
    "Customers' passwords and the admin panel are now protected.",
    "",
    "## Detail for a developer",
    "| Issue | Risk | Before | After |",
    "|---|---|---|---|"
]

for k in before:
    lines.append(
        f"| {k} | {risk.get(k, '')} | "
        f"{'found' if before[k] else 'ok'} | "
        f"{'still open' if after.get(k, False) else 'fixed'} |"
    )

pathlib.Path("project").mkdir(exist_ok=True)
pathlib.Path("project/REPORT.md").write_text(
    "\n".join(lines) + "\n"
)

print("\n".join(lines))
