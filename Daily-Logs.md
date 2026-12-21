---

## Day 9 — Nmap NSE Scripts
**Date:** 21 December 2026

### Today's Focus
Advanced service enumeration using Nmap Scripting Engine (NSE).

### What I Learned
- Introduction to Nmap NSE scripts.
- HTTP title detection.
- HTTP header enumeration.
- HTTP methods detection.
- Understanding NSE script results.

### Commands Practised
- nmap --script-help default
- nmap -p 8000 --script http-title 127.0.0.1
- nmap -p 8000 --script http-headers 127.0.0.1
- nmap -p 8000 --script http-methods 127.0.0.1

### Practical Work
- Started a local Python HTTP server.
- Identified the webpage title.
- Retrieved HTTP response headers.
- Identified supported HTTP methods: GET and HEAD.
- Saved screenshots and documented results.

### Key Takeaway
Nmap NSE scripts help automate detailed service enumeration and gather useful information about web services.

### Next Topic
Web application security fundamentals.

