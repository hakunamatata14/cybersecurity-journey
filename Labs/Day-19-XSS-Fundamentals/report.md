# Day 19 – Cross-Site Scripting (XSS) Fundamentals

## 1. Objective
Understand Cross-Site Scripting (XSS), identify unsafe HTML rendering, and demonstrate JavaScript execution in OWASP Juice Shop.

## 2. Lab Environment
- OS: Kali Linux
- Application: OWASP Juice Shop
- Browser: Firefox
- Testing Tool: Burp Suite Community Edition
- Target: http://127.0.0.1:3000

## 3. Concepts Covered
- Cross-Site Scripting (XSS)
- DOM-based XSS
- HTML Injection
- JavaScript Event Handlers
- Angular innerHTML Binding
- Angular DomSanitizer
- Unsafe Trust Bypass

## 4. Endpoint and Input
- Endpoint: GET /rest/products/search
- Parameter: q
- Input source: URL query parameter

## 5. Practical Testing

### Test 1: HTML Injection
- Supplied HTML through the search parameter.
- Observed an actual HTML element inside `#searchValue`.
- Confirmed HTML injection through DOM inspection.

### Test 2: Source Code Analysis
Identified the following code:

`this.searchValue = this.sanitizer.bypassSecurityTrustHtml(t)`

The value was rendered using an Angular `innerHTML` binding.

This bypasses Angular's normal HTML sanitization for the trusted value.

### Test 3: JavaScript Execution
- Used an image error event handler as a proof of execution.
- Observed a browser alert displaying `Day19-XSS`.
- Confirmed JavaScript execution in the local lab.

## 6. Security Finding

**Title:** DOM-based Cross-Site Scripting through Unsafe HTML Binding

**Affected Component:** Product Search Results

**Affected Parameter:** `q`

**Severity:** High (provisional lab assessment)

**Description:**
User-controlled search input is passed to `bypassSecurityTrustHtml()` and rendered through `innerHTML`. This allows injected HTML event handlers to execute JavaScript in the browser.

**Impact:**
Depending on the application context, an attacker could execute JavaScript in a victim's browser and potentially access sensitive application data or perform actions with the victim's privileges.

## 7. Recommended Remediation
- Avoid `bypassSecurityTrustHtml()` for user-controlled input.
- Render untrusted search terms using Angular interpolation.
- Prefer safe text rendering instead of `innerHTML`.
- Apply context-appropriate HTML sanitization when HTML is genuinely required.
- Validate and encode untrusted data appropriately.
- Add security regression tests.

## 8. Screenshot Evidence
1. `screenshots/01-html-injection.png`
2. `screenshots/02-unsafe-innerhtml-source.png`
3. `screenshots/03-xss-alert-execution.png`

## 9. Conclusion
Successfully demonstrated HTML injection and JavaScript execution through unsafe HTML rendering in the local OWASP Juice Shop environment. Identified the unsafe trust bypass and documented remediation recommendations.

