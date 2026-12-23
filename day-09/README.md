# Day 9: Log analysis: spot a brute force

**What I built:** A Python script to analyse Linux authentication logs and detect possible brute-force attacks.

**What it printed:** 80 log lines, 25 failed logins and 55 good logins. IP address 203.0.113.9 was flagged with 12 failed attempts and 0 successful logins.

**What I learned:** How to count failed and successful logins by IP address and identify suspicious login activity. I also learned why comparing failed and successful logins helps reduce false alerts.

![output](output_day9.png)
