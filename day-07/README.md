# Day 7: SQL injection and the fix

**What I built:** Created a login system using SQLite and demonstrated SQL injection.

**What it printed:** The bad login allowed an attacker to log in as admin without the password. The fixed login rejected the attack.

**What I learned:** SQL injection happens when user input is treated as SQL code. The input `admin' --` comments out the password check in the bad code. Parameterised queries keep input as data and prevent this attack.

![output](output_day7.png)
