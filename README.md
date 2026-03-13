# ThreatIntel Log Analyzer

ThreatIntel Log Analyzer is a Python-based automation tool that simulates a Security Operations Center (SOC) investigation workflow.

The tool parses security logs, extracts IP addresses, checks their reputation using threat intelligence APIs, and generates a SOC-style investigation report.

---

## Features

- Log parsing using regex
- Automatic IP extraction from logs
- Threat intelligence lookup using AbuseIPDB API
- Threat scoring (HIGH / MEDIUM / LOW)
- SOC investigation report generation
- Automatic report saving

---

## Workflow

Logs → Extract IPs → Threat Intelligence Check → Threat Scoring → Generate Report

---

## Example Output

```
===== SOC Investigation Report =====

IP: 185.220.101.4
Country: DE
Abuse Score: 100
Threat Level: HIGH
Recommended Action: BLOCK IP
```

---

## Technologies Used

- Python
- Regular Expressions (Regex)
- Threat Intelligence API (AbuseIPDB)

---

## Project Structure

```
soc-investigation-tool
│
├── main.py
├── log_parser.py
├── ip_reputation.py
├── logs
└── reports
```

---

## Purpose

This project demonstrates SOC analyst workflows such as log analysis, threat intelligence investigation, and automated security report generation.
