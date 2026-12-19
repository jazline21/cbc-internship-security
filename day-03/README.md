# Day 3: How the web talks: HTTP

What I built: Created a Python script to check HTTP response headers using Flask.

What it printed: Status 200 OK and 5 missing security headers.

What I learned: Learned how HTTP requests and responses work. Content-Security-Policy protects against XSS, X-Frame-Options protects against clickjacking, X-Content-Type-Options prevents MIME sniffing, Strict-Transport-Security enforces HTTPS, and Referrer-Policy controls referrer information sharing.

![output](output_day3.png)
