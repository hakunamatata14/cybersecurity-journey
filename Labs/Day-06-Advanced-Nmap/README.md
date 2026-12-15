# Day 6 Lab — Advanced Nmap Scanning

**Date:** 15 December 2026

## Objective
Learn advanced Nmap scanning techniques, TCP SYN scanning, UDP scanning, full port scanning, timing options, service detection, and Nmap scripting.

## Environment
- Operating System: Kali Linux
- Tool: Nmap 7.991
- Target: 127.0.0.1 (localhost)

## Commands Practised
- sudo nmap -sS 127.0.0.1
- sudo nmap -sU -p 53,123,161 127.0.0.1
- sudo nmap -sS -p- 127.0.0.1
- sudo nmap -sS -T4 127.0.0.1
- sudo nmap -sS -sV -p 1-1000 127.0.0.1
- ls /usr/share/nmap/scripts/ | head -20
- python3 -m http.server 8000 --bind 127.0.0.1
- nmap -p 8000 --script http-title 127.0.0.1

## Observations
- TCP SYN scan found all 1,000 default scanned ports closed.
- UDP scan found ports 53, 123, and 161 closed.
- Full TCP scan checked 65,535 ports; all were closed.
- Faster timing scan using -T4 completed successfully.
- Service detection found no services on the scanned closed ports.
- Nmap NSE scripts were inspected.
- A local HTTP server was used to practise the http-title NSE script.

## Key Concepts
- -sS performs a TCP SYN scan.
- -sU performs a UDP scan.
- -p- scans all TCP ports.
- -T4 selects a faster timing template.
- -sV attempts service version detection.
- NSE extends Nmap with automated scripts.
- http-title retrieves the title of an HTTP page.

## Safety
All scans were performed against localhost or a locally controlled HTTP server.

## Key Takeaway
Learned advanced Nmap scanning options and practised using the Nmap Scripting Engine against a local service.
