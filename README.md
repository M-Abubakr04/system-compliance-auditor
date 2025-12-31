# Cross-Platform Compliance Auditor (Linux & Windows)

# Overview
The **Cross-Platform Compliance Auditor** is a Python-based monitoring and compliance auditing script designed to run on **Linux and Windows systems**.  
It establishes a **baseline configuration** and continuously monitors for **configuration drift**, which is a common requirement in **DevOps, SecOps, and Compliance-driven environments**.

This tool is suitable for:
- Server compliance monitoring
- Configuration drift detection
- Security and operational audits
- DevOps / SRE automation use cases

---

# Key Features

# Cross-Platform Support
- Automatically detects the operating system
- Executes OS-specific compliance checks

# Baseline Establishment
- Installed packages / programs
- Services count
- Kernel and OS version
- User accounts and privileges

# Drift Detection
- Alerts when:
  - Package count changes
  - Services count changes
  - Programs are installed or removed
- Helps detect unauthorized or accidental system changes

---

# Linux Compliance Checks

- OS version and kernel details
- Total installed packages (APT-based systems)
- Automatically installed packages
- Service unit files and running services
- Firewall rules (iptables)
- Open ports (ss)
- Regular user accounts (shell-based users)
- System accounts (nologin / system users)
- Sudo privilege audit

---

# Windows Compliance Checks

- OS version and build information
- Installed programs (registry-based)
- Total services and running services
- Firewall rules (Windows Defender Firewall)
- Open ports (netstat)
- Local user accounts
- Administrator group members

---

# Monitoring Modes

# Continuous Monitoring (Server Mode)
- Uses an infinite `while True` loop
- Checks system state every **5 minutes**
- Ideal for long-running servers and VMs

# Scheduled Execution (Cron / Task Scheduler)
- Remove the `while True` loop and `time.sleep()`
- Run periodically using:
  - `cron` (Linux)
  - Task Scheduler (Windows)

⚠ **Important:**  
Do **NOT** use cron/scheduler together with the infinite loop, as it can create multiple running instances.

---

---

# Requirements

# Python
- Python 3.8 or later

# Linux
- `apt`
- `systemctl`
- `iptables`
- `ss`

# Windows
- PowerShell
- Administrative privileges for full auditing

---

# How to Run

# Linux
```bash
python3 compliance_auditor.py

# Windows
python compliance_auditor.py



