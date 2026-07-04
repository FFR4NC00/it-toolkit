# it-toolkit

A collection of Python scripts for common IT support and system administration tasks.
Built to assist with triage, diagnostics, and cleanup on Windows and Linux machines.

---

## Scripts

### system_info.py
Displays a quick snapshot of a machine's OS, CPU, RAM, and disk usage.
Useful as a first step when troubleshooting performance issues or documenting a workstation.

```bash
python system_info.py
```

**Requires:** `psutil` — install with `pip install psutil`

---

### ping_check.py
Pings a configurable list of hosts and reports which are reachable.
Useful for diagnosing network connectivity issues quickly.

```bash
python ping_check.py
```

Edit the `HOSTS` list at the top of the file to target specific servers or IPs.

**No external dependencies.**

---

### disk_cleanup_report.py
Scans a directory for large files and files that haven't been accessed in a long time.
Generates a report to help identify cleanup candidates and recover disk space.

```bash
python disk_cleanup_report.py
```

Configure `SCAN_PATH`, `SIZE_THRESHOLD_MB`, and `DAYS_UNUSED` at the top of the file.

**No external dependencies.**

---

## Setup

1. Clone the repo:
   ```bash
   git clone https://github.com/FFR4NC00/it-toolkit.git
   cd it-toolkit
   ```

2. Install dependencies for system_info.py:
   ```bash
   pip install psutil
   ```

3. Run any script directly with Python 3.

---

## About

Built as part of building hands-on IT skills alongside a Computer Science degree.
Scripts are written to be readable and easy to extend.
