# Mini SIEM Log Analyzer

A Python-based Security Information and Event Management (SIEM) project designed to analyze security logs and detect suspicious activities such as brute-force login attempts.

## Overview

This project simulates the core functionality of a SIEM system by monitoring authentication logs, identifying malicious patterns, and generating security alerts. It was developed as a hands-on cybersecurity project to strengthen knowledge in log analysis, threat detection, Linux environments, and security monitoring workflows.

## Features

* Log file monitoring and analysis
* Detection of repeated failed login attempts
* Brute-force attack identification
* Suspicious activity alert generation
* Linux-based development environment
* Modular and extensible project structure

## Technologies Used

* Python
* Linux (Kali Linux)
* Git
* GitHub

## Project Structure

```bash
mini-siem/
│
├── logs.txt
├── main.py
└── README.md
```

## Detection Logic

The system scans log entries and counts repeated `FAILED_LOGIN` events. If failed login attempts exceed a defined threshold, the script generates an alert indicating a possible brute-force attack.

## Sample Alert

```bash
ALERT: Brute force attack detected!
```

## Future Enhancements

* IP-based attack tracking
* Real-time log monitoring
* JSON log parsing
* Dashboard visualization
* ELK Stack integration
* Threat severity classification
* Email alerting system
* Geolocation-based threat analysis

## Learning Outcomes

Through this project, the following concepts were explored:

* Security log analysis
* SIEM fundamentals
* Linux command-line operations
* Python scripting
* Cybersecurity monitoring workflows
* Git and GitHub version control

