# Day 4: Passwords and hashing

What I built: I created a Python program to securely hash passwords using PBKDF2 and SHA-256.

What it printed: It printed 97 characters, different stored values for the same password, True for the correct password and False for the wrong password.

What I learned: I learned that random salts generate different password hashes even for the same password. PBKDF2 makes password hashing slower and improves security.

![output](output_day4.png)
