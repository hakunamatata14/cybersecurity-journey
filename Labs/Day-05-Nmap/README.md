# Day 5 Lab — Introduction to Nmap

**Date:** 14 December 2026

## Objective
Learn basic Nmap commands and understand port scanning, service detection, OS detection, and scan-result saving.

## Environment
- Operating System: Kali Linux
- Tool: Nmap 7.991
- Target: 127.0.0.1 (localhost)

## Commands Practised
- nmap --version
- nmap 127.0.0.1
- nmap -p 22,80,443 127.0.0.1
- nmap -sV -p 22,80,443 127.0.0.1
- sudo nmap -O 127.0.0.1
- nmap -oN day5-scan.txt 127.0.0.1

## Observations
- Host was up and reachable.
- Nmap scanned its default 1,000 TCP ports.
- All 1,000 default scanned ports were closed.
- Ports 22, 80, and 443 were closed.
- Service version detection found no running services on these ports.
- OS detection could not identify a specific OS because multiple fingerprints matched.
- Network distance was 0 hops.
- Scan results were successfully saved in day5-scan.txt.

## Key Concepts
- Nmap is used for network discovery and security auditing.
- -p specifies ports.
- -sV detects service versions.
- -O enables OS detection.
- -oN saves results in normal text format.
- Open ports indicate services accepting connections.
- Closed ports indicate no service is listening.

## Key Takeaway
Learned how to perform basic Nmap scans, check selected ports, attempt service and OS detection, and save scan results.

## Safety
All practical scans were performed against my own localhost (127.0.0.1).

## Next Topic
Advanced Nmap scanning and network discovery in an authorized lab.
