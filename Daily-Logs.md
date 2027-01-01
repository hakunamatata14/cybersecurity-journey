## Day 18 – SQL Injection Fundamentals

**Topics Covered:**
- SQL Injection (SQLi)
- Boolean-based SQL Injection
- Authentication Bypass
- SQL Query Manipulation
- Parameterized Queries
- Burp Suite Repeater

**Practical Work:**
- Captured the Juice Shop login API request.
- Tested normal customer authentication.
- Modified the email parameter with a SQL injection payload.
- Compared normal and injected authentication responses.
- Observed administrator authentication through the injected request.

**Finding:**
- SQL Injection authentication bypass in `POST /rest/user/login`.
- Normal login returned customer ID 26.
- Injected login returned administrator ID 1.
- Recommended parameterized SQL queries.

**Evidence:**
- `Labs/Day-18-SQL-Injection-Fundamentals/screenshots/01-normal-login.png`
- `Labs/Day-18-SQL-Injection-Fundamentals/screenshots/02-sqli-login-bypass.png`

**Status:** Completed
