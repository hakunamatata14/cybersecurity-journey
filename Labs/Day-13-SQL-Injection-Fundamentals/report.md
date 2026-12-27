# Day 13 – SQL Injection Fundamentals

**Date:** 27 December 2026  
**Target:** OWASP Juice Shop (Localhost)  
**URL:** http://127.0.0.1:3000  
**Tools:** Kali Linux, Docker, Burp Suite Community Edition, Firefox

## 1. Objective
Understand basic SQL injection concepts and observe how a web application responds to normal and SQL injection-style search inputs.

## 2. Lab Environment
- OWASP Juice Shop running locally using Docker.
- Burp Suite configured as the HTTP proxy.
- API endpoint tested:
  `/rest/products/search`

## 3. Testing Performed

### Test 1 – Normal Search
- Input: `apple`
- HTTP Status: `200 OK`
- Result: Three matching products returned in JSON.
- Observation: Normal search functionality worked.

### Test 2 – Single Quote
- Input: `'`
- HTTP Status: `200 OK`
- Result: Empty JSON data array.
- Observation: No database error was returned.

### Test 3 – SQL Injection-Style Input
- Input: `' OR 1=1--`
- HTTP Status: `500 Internal Server Error`
- Error: `SQLITE_ERROR: incomplete input`
- Observation: The application returned a database-related error.

## 4. Findings

- SQL injection-style input triggered a SQLite error.
- The response exposed database error information.
- This may indicate unsafe SQL query handling.
- Exploitable SQL injection has not been confirmed.

## 5. Evidence
Screenshots:
- `screenshots/day13-normal-search.png`
- `screenshots/day13-sqli-error.png`

## 6. Conclusion
The local OWASP Juice Shop API returned successful results for normal searches but generated a database error for the SQL injection-style input.

Further controlled testing is required before confirming SQL injection.

## 7. Learning Outcomes
- Used Burp Suite Repeater to modify API requests.
- Compared normal and unusual search inputs.
- Observed HTTP 200 and HTTP 500 responses.
- Identified database error disclosure.
- Practised documenting findings without overstating their impact.

**Lab Status:** In Progress
