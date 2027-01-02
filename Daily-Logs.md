# Cybersecurity Daily Learning Log

A chronological record of my hands-on cybersecurity learning, practical exercises, tools, observations and lab findings.

**Environment:** Kali Linux
**Primary focus:** Linux, Networking, Nmap, Web Application Security and VAPT
**Practice approach:** Hands-on exercises in localhost and intentionally vulnerable lab environments.

---

## Day 1 — Linux Fundamentals
**Date:** 10 December 2026
**Status:** Completed

### Topics
- Introduction to Linux and Kali Linux.
- Terminal vs graphical interface.
- Basic Linux commands and directory navigation.

### Commands Practised
`pwd`, `whoami`, `hostname`, `uname -a`, `ls`, `ls -la`, `clear`, `cd ~`

### Practical Work
- Practised basic commands in Kali Linux.
- Created my cybersecurity workspace.
- Organised folders for labs, reports, projects and notes.

**Key Learning:** Linux fundamentals are an important foundation for penetration testing and cybersecurity.

---

## Day 2 — Linux Filesystem and File Management
**Date:** 11 December 2026
**Status:** Completed

### Topics
- Directory navigation.
- File and directory creation.
- Copying, moving and searching for files.

### Commands Practised
`cd`, `cd ..`, `cd ~`, `mkdir`, `touch`, `echo`, `cat`, `cp`, `mv`, `find`, `pwd`

### Practical Work
- Created directories and text files.
- Added content to files.
- Copied and renamed files.
- Used `find` to search for files.

**Key Learning:** Learned how to manage files and directories through the Linux terminal.

**Evidence:** `Labs/Day-02-Linux/`

---

## Day 3 — Linux File Permissions and Ownership
**Date:** 12 December 2026
**Status:** Completed

### Topics
- Linux permissions and ownership.
- Read, write and execute permissions.
- User IDs, group IDs and group membership.

### Commands Practised
`ls -l`, `chmod`, `stat`, `chown` (studied), `whoami`, `id`, `groups`, `sudo`

### Practical Work
- Created a permission practice file.
- Checked permissions using `ls -l` and `stat`.
- Practised numeric permissions: 600, 644, 750 and 640.
- Practised symbolic permissions.
- Checked user and group information.

**Key Learning:** Learned how Linux controls access to files through permissions and ownership.

**Evidence:** `Labs/Day-03-Linux/`

---

## Day 4 — Linux Networking Fundamentals
**Date:** 13 December 2026
**Status:** Completed

### Topics
- IP and MAC addresses.
- DNS and default gateways.
- TCP, UDP and network sockets.

### Commands Practised
`ip a`, `hostname`, `hostname -I`, `ip link show`, `ping`, `ip route`, `ss -tuln`, `ss -tulnp`

### Practical Work
- Inspected network interfaces and IP configuration.
- Checked MAC address and default gateway.
- Tested connectivity to an external IP and domain.
- Inspected listening network sockets and associated processes.

**Key Learning:** Learned to inspect network configuration, test connectivity and identify network sockets.

**Evidence:** `Labs/Day-04-Linux/`

---

## Day 5 — Introduction to Nmap
**Date:** 14 December 2026
**Status:** Completed

### Topics
- Port scanning.
- Service version detection.
- OS detection.
- Saving scan results.

### Commands Practised
`nmap --version`, `nmap 127.0.0.1`, `nmap -p 22,80,443 127.0.0.1`, `nmap -sV`, `nmap -O`, `nmap -oN`

### Practical Work
- Scanned localhost using Nmap.
- Checked selected ports: 22, 80 and 443.
- Practised service and OS detection.
- Saved scan output to a text file.

### Observation
The default 1,000 scanned TCP ports on localhost were closed during the test.

**Key Learning:** Learned basic Nmap scanning, port selection and scan-result documentation.

**Safety:** Scans were performed against my own localhost.

**Evidence:** `Labs/Day-05-Nmap/`

---

## Day 6 — Advanced Nmap Scanning
**Date:** 15 December 2026
**Status:** Completed

### Topics
- TCP SYN scanning.
- UDP scanning.
- Full port scanning.
- Timing templates.
- Nmap Scripting Engine fundamentals.

### Commands Practised
`nmap -sS`, `nmap -sU`, `nmap -p-`, `nmap -T4`, `nmap -sV`

### Practical Work
- Practised TCP SYN and UDP scans.
- Scanned all TCP ports on localhost.
- Tested service detection.
- Inspected available Nmap scripts.
- Started a local Python HTTP server for NSE practice.

### Observation
The scanned localhost ports were closed. A local HTTP service was used for HTTP title detection.

**Key Learning:** Learned advanced Nmap scanning options and basic NSE usage.

**Safety:** Testing was limited to localhost and a locally controlled HTTP server.

**Evidence:** `Labs/Day-06-Advanced-Nmap/`

---

## Day 7 — Network Discovery and Host Enumeration
**Date:** 16 December 2026
**Status:** Completed

### Topics
- Host discovery.
- CIDR notation.
- ARP discovery.
- Network neighbour information.

### Commands Practised
`ip -4 addr show`, `ip route`, `nmap -sn`, `nmap -PR`, `ip neigh`

### Practical Work
- Inspected the VirtualBox NAT network.
- Performed Nmap host discovery on the lab subnet.
- Practised ARP-based discovery.
- Saved scan results.
- Inspected neighbour table entries.

### Observation
Three active hosts were discovered in the VirtualBox NAT subnet.

**Key Learning:** Understood the difference between host discovery and port scanning.

**Safety:** Scanning was limited to my own VirtualBox NAT lab network.

**Evidence:** `Labs/Day-07-Network-Discovery/`

---

## Day 8 — Service Enumeration and Banner Grabbing
**Date:** 20 December 2026
**Status:** Completed

### Topics
- Service enumeration.
- Service version detection.
- HTTP header inspection.
- Manual banner grabbing.

### Tools Practised
Nmap, Netcat, curl and `ss`.

### Practical Work
- Inspected listening TCP and UDP sockets.
- Detected a local Python HTTP service on port 8000.
- Used Nmap service version detection.
- Retrieved HTTP headers using curl.
- Used Netcat to manually retrieve HTTP response headers.

### Observation
The local server disclosed its software and version information through the HTTP Server header.

**Key Learning:** Learned how service banners and HTTP headers can reveal technology information.

**Safety:** Testing was performed against localhost.

**Evidence:** `Labs/Day-08-Service-Enumeration/`

---

## Day 9 — Nmap NSE Scripts
**Date:** 21 December 2026
**Status:** Completed

### Topics
- Nmap Scripting Engine.
- HTTP title detection.
- HTTP header enumeration.
- HTTP methods detection.

### Commands Practised
`nmap --script-help default`
`nmap -p 8000 --script http-title 127.0.0.1`
`nmap -p 8000 --script http-headers 127.0.0.1`
`nmap -p 8000 --script http-methods 127.0.0.1`

### Practical Work
- Started a local Python HTTP server.
- Identified the webpage title.
- Retrieved HTTP response headers.
- Identified supported HTTP methods: GET and HEAD.
- Saved screenshots and documented results.

**Key Learning:** NSE scripts automate useful service-enumeration tasks.

**Evidence:** `Labs/Day-09-NSE-Scripts/`

---

## Day 10 — Web Application Security Fundamentals
**Date:** 23 December 2026
**Status:** Completed

### Topics
- HTTP requests and responses.
- GET, POST and HEAD methods.
- Request and response headers.
- HTTP status codes.

### Tools Practised
Burp Suite Community Edition, curl and a local Python HTTP server.

### Practical Work
- Configured Burp Suite as an intercepting proxy.
- Inspected GET, POST and HEAD requests.
- Observed HTTP 200, 404 and 501 responses.
- Captured and documented request and response details.

**Key Learning:** Understanding HTTP communication is essential for web application security testing.

**Evidence:** `Labs/Day-10-Web-Application-Security/`

---

## Day 11 — Web Application Reconnaissance
**Date:** 24 December 2026
**Status:** Completed

### Topics
- Technology detection.
- Directory enumeration.
- robots.txt and sitemap.xml.
- HTTP status codes and server fingerprinting.

### Tools Practised
WhatWeb, Gobuster and curl.

### Practical Work
- Identified the local Python HTTP server using WhatWeb.
- Discovered index.html using Gobuster.
- Checked robots.txt and sitemap.xml.
- Saved screenshots and documented results.

**Key Learning:** Reconnaissance helps identify technologies and exposed resources before vulnerability assessment.

**Evidence:** `Labs/Day-11-Web-Application-Reconnaissance/`

---

## Day 12 — Web Application Vulnerability Assessment
**Date:** 25 December 2026
**Status:** Completed

### Topics
- Web application vulnerability assessment.
- Local lab deployment.
- Initial SQL injection and XSS input testing.

### Tools Practised
Kali Linux, Docker, OWASP Juice Shop, Burp Suite and curl.

### Practical Work
- Installed and configured Docker.
- Deployed OWASP Juice Shop locally.
- Verified the application using curl (HTTP 200 OK).
- Practised SQL injection-style and XSS input testing.
- Documented observations and saved screenshots.

### Result
SQL injection and XSS were explored, but neither vulnerability was confirmed during the tests performed on this day.

**Key Learning:** Learned to distinguish suspicious input behaviour from a confirmed vulnerability.

**Evidence:** `Labs/Day-12-Web-Application-Vulnerability-Assessment/`

---

## Day 13 — SQL Injection Fundamentals
**Date:** 27 December 2026
**Status:** In Progress

### Topics
- SQL injection fundamentals.
- Search parameter testing.
- Database error disclosure.
- Burp Suite Repeater.

### Practical Work
- Tested normal product search.
- Compared normal input with unusual and SQL injection-style inputs.
- Observed HTTP 200 and HTTP 500 responses.
- Identified a SQLite database error in the response.

### Finding
SQL injection-style input triggered a database error. This suggests a possible issue with query handling, but exploitable SQL injection was not confirmed.

**Key Learning:** Database error disclosure is a useful observation, but it is not sufficient by itself to confirm SQL injection.

**Evidence:** `Labs/Day-13-SQL-Injection-Fundamentals/`

---

## Day 14 — Cross-Site Scripting Fundamentals
**Date:** 28 December 2026
**Status:** Completed

### Topics
- Cross-Site Scripting.
- DOM-based XSS.
- HTML injection.
- Browser DOM inspection.

### Practical Work
- Tested HTML input in the local Juice Shop search functionality.
- Inspected rendered content using Firefox Developer Tools.
- Identified user-controlled input inside the search result DOM.
- Demonstrated JavaScript execution using a harmless browser alert.

### Finding
DOM-based XSS was demonstrated in the local lab.

**Key Learning:** User-controlled input must be rendered safely and should not be treated as trusted HTML.

**Evidence:** `Labs/Day-14-Cross-Site-Scripting-Fundamentals/`

---

## Day 15 — CSRF Fundamentals
**Status:** Assessment Completed — No CSRF vulnerability confirmed

### Topics
- Cross-Site Request Forgery.
- JWT authentication.
- Cookie security attributes.
- Authorization headers.
- SameSite cookie behaviour.

### Practical Work
- Inspected the login response and JWT authentication.
- Reviewed token cookie attributes.
- Tested authenticated basket API requests.
- Removed the Authorization header and observed the server response.
- Inspected a state-changing basket request.

### Finding
The tested API rejected requests without Bearer authentication. Cookie security observations were documented, but a CSRF vulnerability was not confirmed.

**Key Learning:** Cookie attributes and authentication requirements are important parts of CSRF assessment. A missing visible CSRF token alone does not prove a vulnerability.

**Evidence:** `Labs/Day-15-CSRF-Fundamentals/`

---

## Day 16 — Authentication and Session Management
**Status:** Completed

### Topics
- Authentication vs authorization.
- Login request and response analysis.
- JWT structure and RS256.
- JWT payload decoding.
- Session invalidation testing.

### Tools Practised
Kali Linux, OWASP Juice Shop, Burp Suite, Firefox and Python.

### Practical Work
- Captured failed and successful login requests.
- Analysed HTTP 401 and HTTP 200 responses.
- Decoded a JWT locally using Python.
- Inspected token claims and checked for an expiration claim.
- Tested an authenticated request before and after logout.

### Observations
- Identified sensitive fields in the decoded JWT payload.
- Did not observe an expiration claim in the inspected token.
- The previously issued token continued to work in the specific request tested after logout. This observation does not establish whether all sessions or endpoints remain valid.

**Key Learning:** Learned to inspect JWT claims and investigate session behaviour. Decoding a JWT does not independently verify its signature.

**Evidence:** `Labs/Day-16-Authentication-and-Session-Management/`

---

## Day 17 — Broken Access Control and IDOR
**Status:** Completed

### Topics
- Broken access control.
- Insecure Direct Object References (IDOR).
- Horizontal privilege escalation.
- Resource ownership validation.
- Burp Suite Repeater.

### Practical Work
- Captured an authenticated basket API request.
- Tested access to the user's own basket.
- Compared responses for different basket IDs.
- Identified a response containing another user's basket data.
- Repeated the request to check consistent behaviour.

### Finding
Cross-user basket data access was demonstrated in the intentionally vulnerable local Juice Shop environment through `GET /rest/basket/:id`.

**Recommendation:** Enforce server-side ownership and authorization checks for every requested resource.

**Evidence:** `Labs/Day-17-Broken-Access-Control-and-IDOR/`

---

## Day 18 — SQL Injection Fundamentals
**Status:** Completed

### Topics
- SQL Injection.
- Boolean-based SQL injection.
- Authentication bypass.
- SQL query manipulation.
- Parameterized queries.

### Practical Work
- Captured the local Juice Shop login API request.
- Tested normal customer authentication.
- Modified the email parameter with a SQL injection test input.
- Compared normal and injected authentication responses.
- Observed administrator authentication through the injected request.

### Finding
SQL injection authentication bypass was demonstrated in the local Juice Shop login endpoint: `POST /rest/user/login`.

**Recommendation:** Use parameterized SQL queries and avoid constructing SQL statements through unsafe string concatenation.

**Evidence:** `Labs/Day-18-SQL-Injection-Fundamentals/`

---

## Day 19 — Cross-Site Scripting Fundamentals
**Status:** Completed

### Topics
- Cross-Site Scripting.
- DOM-based XSS.
- HTML injection.
- Angular innerHTML binding.
- Angular DomSanitizer.
- Unsafe HTML rendering.

### Practical Work
- Identified the Juice Shop product search parameter `q`.
- Inspected `/rest/products/search` using Burp Suite.
- Examined the `#searchValue` element using Firefox Inspector.
- Identified `bypassSecurityTrustHtml()` in the frontend source.
- Confirmed HTML injection through DOM inspection.
- Demonstrated JavaScript execution using a harmless browser alert in the local lab.

### Finding
DOM-based XSS was demonstrated through unsafe HTML rendering in the local lab.

**Affected component:** Product Search Results
**Affected parameter:** `q`

**Recommendation:** Avoid trusting untrusted HTML. Render user input as text and use context-appropriate sanitization.

**Evidence:**
- `Labs/Day-19-XSS-Fundamentals/screenshots/01-html-injection.png`
- `Labs/Day-19-XSS-Fundamentals/screenshots/02-unsafe-innerhtml-source.png`
- `Labs/Day-19-XSS-Fundamentals/screenshots/03-xss-alert-execution.png`

---

## Overall Learning Progress

### Areas Practised
- Linux fundamentals and file permissions.
- Linux networking and network discovery.
- Nmap scanning and service enumeration.
- Nmap NSE scripts.
- HTTP requests and responses.
- Web application reconnaissance.
- Vulnerability assessment fundamentals.
- SQL injection testing.
- Cross-site scripting testing.
- CSRF fundamentals.
- Authentication and session management.
- Broken access control and IDOR.

### Tools Used
- Kali Linux
- Nmap
- Burp Suite Community Edition
- OWASP Juice Shop
- Docker
- Firefox Developer Tools
- WhatWeb
- Gobuster
- curl
- Netcat
- Python

### Important Practice Principle
All documented vulnerability demonstrations were performed in my own local lab or authorized practice environments. Findings are described according to the evidence collected, and unconfirmed vulnerabilities are not presented as confirmed.

---

**Repository:** [cybersecurity-journey](https://github.com/hakunamatata14/cybersecurity-journey)
