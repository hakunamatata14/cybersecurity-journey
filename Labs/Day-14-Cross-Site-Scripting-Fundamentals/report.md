# Day 14 – Cross-Site Scripting (XSS) Fundamentals

**Date:** 28 December 2026  
**Target:** OWASP Juice Shop (Localhost)  
**Environment:** Kali Linux  
**Tools:** Firefox, Burp Suite Community Edition, Docker

## Objective
Understand Cross-Site Scripting (XSS) and test how user-controlled search input is rendered in the browser.

## Testing Performed

1. Entered HTML input:
   `<b>Vinayak</b>`
2. Inspected the rendered DOM using Firefox Developer Tools.
3. Identified the search value inside:
   `<span id="searchValue">`
4. Tested a JavaScript execution payload against the local application:
   `<img src=x onerror=alert(1)>`
5. Observed a JavaScript alert displaying `1`.

## Finding

**Title:** DOM-based Cross-Site Scripting (XSS)

**Evidence:** User-controlled search input was rendered as HTML, and the injected event handler executed JavaScript in the browser.

**Impact:** If exploitable in a real application, this behavior could allow malicious scripts to execute in another user's browser under the application's origin.

**Severity:** To be assessed. A full impact assessment and affected-user analysis are still required.

## Remediation

- Avoid inserting untrusted input using unsafe HTML rendering methods.
- Use safe DOM APIs such as `textContent`.
- Apply context-aware output encoding.
- Use a Content Security Policy as an additional security layer.

## Evidence

- `screenshots/day14-dom-xss-alert.png`

## Status

Completed – Local XSS execution demonstrated.

