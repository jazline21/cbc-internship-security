# Day 8: XSS and output escaping

**What I built:** A Python program demonstrating unsafe HTML and safe output escaping using html.escape().

**What it printed:** Unsafe HTML containing a script tag and safe HTML with escaped characters.

**What I learned:** Stored XSS happens when user input is inserted into HTML without escaping. Output escaping prevents scripts from being interpreted as HTML. Content-Security-Policy provides an extra layer of security.

Today also: Tested the stored XSS vulnerability in my practice app using a script comment.

![output](output_day8.png)
