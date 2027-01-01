# Day 18 – SQL Injection Fundamentals

## 1. Objective
Understand SQL Injection and test authentication bypass in OWASP Juice Shop.

## 2. Lab Environment
- OS: Kali Linux
- Application: OWASP Juice Shop
- Browser: Firefox
- Testing Tool: Burp Suite Community Edition
- Target: http://127.0.0.1:3000

## 3. Concepts Covered
- SQL Injection (SQLi)
- Boolean-based SQL Injection
- Authentication Bypass
- SQL Query Manipulation
- Parameterized Queries
- Burp Suite Repeater

## 4. Endpoint Tested
POST /rest/user/login

## 5. Practical Testing

### Test 1: Normal Authentication
- Used the valid lab customer account.
- HTTP Status: 200 OK
- Returned Account: csrf.lab@example.com
- User ID: 26
- Role: Customer

### Test 2: SQL Injection
- Modified the email input using a Boolean SQL injection payload.
- HTTP Status: 200 OK
- Returned Account: admin@juice-sh.op
- User ID: 1
- Role: Administrator

### Test 3: Result Comparison
- Normal login authenticated as a customer.
- Injected login authenticated as an administrator.
- This demonstrates authentication bypass through SQL injection.

## 6. Security Finding

**Title:** SQL Injection Authentication Bypass

**Affected Endpoint:** POST /rest/user/login

**Severity:** Critical (within the tested lab scenario)

**Description:**
The login endpoint accepted manipulated email input and returned an administrator authentication response instead of the expected customer account.

This indicates that user-controlled input may be incorporated into a SQL query without safe parameterization.

**Impact:**
An attacker could potentially bypass authentication and gain unauthorized administrative access.

## 7. Recommended Remediation
- Use parameterized SQL queries.
- Never concatenate untrusted input into SQL statements.
- Apply secure ORM/database query methods.
- Use least-privilege database accounts.
- Add authentication security regression tests.
- Avoid returning sensitive authentication data unnecessarily.

## 8. Screenshot Evidence
- screenshots/01-normal-login.png
- screenshots/02-sqli-login-bypass.png

## 9. Conclusion
Successfully demonstrated SQL Injection authentication bypass in the local OWASP Juice Shop environment using Burp Suite Repeater.

