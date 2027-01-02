## Day 19 – Cross-Site Scripting (XSS) Fundamentals

**Topics Covered:**
- Cross-Site Scripting (XSS)
- DOM-based XSS
- HTML Injection
- Angular innerHTML Binding
- Angular DomSanitizer
- Unsafe HTML Rendering

**Practical Work:**
- Identified the Juice Shop product search parameter `q`.
- Inspected the `/rest/products/search` endpoint using Burp Suite.
- Examined the `#searchValue` element using Firefox Inspector.
- Identified `bypassSecurityTrustHtml()` in the frontend source.
- Confirmed HTML injection through DOM inspection.
- Demonstrated JavaScript execution using a harmless browser alert in the local lab.

**Finding:**
- DOM-based XSS through unsafe HTML rendering.
- Affected component: Product Search Results.
- Affected parameter: `q`.
- JavaScript execution successfully demonstrated.
- Recommended removing unsafe trust bypasses and rendering untrusted input as text.

**Evidence:**
- `Labs/Day-19-XSS-Fundamentals/screenshots/01-html-injection.png`
- `Labs/Day-19-XSS-Fundamentals/screenshots/02-unsafe-innerhtml-source.png`
- `Labs/Day-19-XSS-Fundamentals/screenshots/03-xss-alert-execution.png`

**Status:** Completed
