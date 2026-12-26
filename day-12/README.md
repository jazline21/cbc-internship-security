# Day 12: Find the Weak Spots

**What I built:**  
Created a Python security testing script (`find_issues.py`) to test the Flask practice application for seven common security vulnerabilities.

**What it printed:**  
The script detected all 7 security weaknesses: SQL Injection, XSS, Stored XSS, Unauthorized Admin Access, Debug/Secret Exposure, Missing Security Headers, and Plain-text Password Storage.

**What I learned:**  
I learned how to identify security vulnerabilities using automated tests, understand their risks, and classify them as High or Medium severity.

**Test Result:**  
7 of 7 weak spots found in `practice-app/app.py`.

**Severity Ratings:**
- SQL Injection – High
- XSS on Search – High
- Stored XSS – High
- Unauthorized Admin Access – High
- Debug Mode / Secret Exposure – High
- Missing Security Headers – Medium
- Plain-text Passwords – High

**Screenshot:**

![output](output_day12.png)
