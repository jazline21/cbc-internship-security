# Day 10: Secrets on GitHub

**What I built:** A Python secret scanner to detect exposed passwords, AWS access keys and other sensitive information in a repository.

**What it printed:** Found 3 possible security issues: 2 in the demo settings.py file and 1 in practice-app/app.py.

**What I learned:** Never hardcode passwords or API keys. Store secrets in a .env file, add .env to .gitignore, and rotate leaked keys.

![output](output_day10.png)
