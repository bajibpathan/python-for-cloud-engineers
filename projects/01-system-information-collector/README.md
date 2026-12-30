
# Project 01 — System Information Collector

![Python](https://img.shields.io/badge/Python-3.14-blue?logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-Standard%20Library-green)
![Category](https://img.shields.io/badge/Category-Infrastructure%20Automation-orange)
![Status](https://img.shields.io/badge/Status-Implemented-green)

## Overview

A lightweight Python-based infrastructure automation project designed to collect system information and evaluate application health using predefined CPU utilization thresholds.

This project is part of my Python for Cloud Engineers learning journey, focusing on practical Python programming for Cloud Engineering, Infrastructure Automation, Observability and Site Reliability Engineering (SRE).

## Objectives

- Collect underlying system information programmatically.
- Implement platform-specific operating system detection.
- Generate readable terminal-based reports.
- Evaluate application health using conditional logic.
- Validate application behavior through boundary value testing.
- Develop the ability to understand, modify and test AI-generated code independently.

## Project Structure

```text
01-system-information-collector/
├── README.md
├── system_info.py
└── health_check.py
```

## 1. System Information Collector

### Purpose

Collect essential system attributes that can be used for infrastructure inventory, troubleshooting and operational visibility.

### Features

- Hostname detection
- Operating system identification
- OS-specific version retrieval
- System release information
- Processor architecture
- Logical CPU count
- Python runtime version
- Collection timestamp
- Fallback handling for unexpected operating systems
- Consistent terminal output formatting

### Workflow

```mermaid
flowchart TD
    A[Start] --> B[Collect Hostname and OS]
    B --> C{Operating System}
    C -->|Darwin| D[Retrieve macOS Version]
    C -->|Windows| E[Retrieve Windows Release]
    C -->|Linux| F[Retrieve Distribution Version]
    C -->|Other| G[Retrieve Generic System Version]
    D --> H[Collect Remaining System Attributes]
    E --> H
    F --> H
    G --> H
    H --> I[Format System Information]
    I --> J[Display Terminal Report]
    J --> K[End]
```

### Python Standard Library Modules

| Module | Purpose |
|---|---|
| `platform` | Retrieve system and operating system information |
| `os` | Retrieve logical CPU count |
| `datetime` | Generate collection timestamp |

### Execution

From the repository root:

```bash
python projects/01-system-information-collector/system_info.py
```

### Sample Output

```text
==================================================
SYSTEM INFORMATION COLLECTOR
==================================================
Hostname       : XXXXX
Operating OS   : macOS
OS Version     : 26.5
System Release : 25.5.0
Architecture   : arm64
CPU Count      : 8
Python Version : 3.14.3
Collected At   : 2026-12-29 23:11:56
==================================================
```

### Platform Compatibility

| Operating System | Implementation | Validation |
|---|---|---|
| macOS | Implemented | Tested successfully |
| Windows | Implemented | Pending |
| Linux | Implemented | Pending |
| Other operating systems | Fallback implemented | Pending |

## 2. Application Health Status Checker

### Purpose

Evaluate application health based on simulated CPU utilization metrics and predefined thresholds.

This exercise was developed independently to reinforce Python fundamentals and conditional programming.

### Input Metrics

| Metric | Sample Value |
|---|---|
| Application | Payment API |
| Environment | Production |
| CPU Utilization | 78.56789% |
| Response Time | 245.6789 ms |
| Active Users | 1250 |

### Health Status Thresholds

| CPU Utilization | Health Status |
|---|---|
| Below 70% | Healthy |
| 70% to below 90% | Warning |
| 90% and above | Critical |

### Workflow

```mermaid
flowchart TD
    A[Start] --> B[Read Simulated Metrics]
    B --> C{CPU >= 90%?}
    C -->|Yes| D[Critical]
    C -->|No| E{CPU >= 70%?}
    E -->|Yes| F[Warning]
    E -->|No| G[Healthy]
    D --> H[Generate Health Report]
    F --> H
    G --> H
    H --> I[Display Results]
    I --> J[End]
```

### Execution

```bash
python projects/01-system-information-collector/health_check.py
```

### Sample Output

```text
==================================================
APPLICATION HEALTH STATUS CHECKER
==================================================
Application         : Payment API
Environment         : Production
CPU Utilization     : 78.57%
Response Time       : 245.68 ms
Active Users        : 1250
Health Status       : Warning
==================================================
```

### Functional and Boundary Value Testing

| Test Case | CPU Utilization | Expected Status |
|---|---:|---|
| TC-01 | 45.50% | Healthy |
| TC-02 | 69.99% | Healthy |
| TC-03 | 70.00% | Warning |
| TC-04 | 70.01% | Warning |
| TC-05 | 78.57% | Warning |
| TC-06 | 89.99% | Warning |
| TC-07 | 90.00% | Critical |
| TC-08 | 90.01% | Critical |
| TC-09 | 95.25% | Critical |

The corrected conditional logic satisfies all nine test cases through code review. Local regression testing is required to confirm execution results.

### Defects Identified and Resolved

| Defect | Root Cause | Resolution |
|---|---|---|
| Incorrect status at 70% | Incorrect comparison operator | Included 70% in the Warning threshold |
| Incorrect status at 90% | Incorrect comparison operator | Included 90% in the Critical threshold |

## 3. Python Concepts Applied

| Concept | Practical Implementation |
|---|---|
| Modules and imports | System information collection |
| Variables and data types | Store infrastructure and application metrics |
| Function calls | Retrieve system attributes |
| Return values | Store collected information |
| Tuple indexing | Extract macOS product version |
| Conditional statements | OS detection and health evaluation |
| Comparison operators | Evaluate CPU thresholds |
| Logical operators | Combine conditional expressions |
| F-strings | Format terminal reports |
| String repetition | Generate report separators |
| Defensive programming | Provide fallback behavior |
| Boundary value testing | Validate threshold conditions |

## 4. Engineering Best Practices

- Use Python standard library modules where possible.
- Follow meaningful variable naming conventions.
- Maintain consistent output formatting.
- Avoid unnecessary external dependencies.
- Provide fallback behavior for unexpected conditions.
- Validate business logic against requirements.
- Test exact boundary values.
- Clearly distinguish implemented functionality from tested functionality.

## 5. Real-World Use Cases

The concepts implemented in this project provide a foundation for:

- Infrastructure inventory automation
- Server health monitoring
- Cloud instance discovery
- Infrastructure troubleshooting
- Operational reporting
- SRE automation
- Observability integrations

## 6. Current Limitations

- System information is collected from the local machine only.
- Windows and Linux compatibility requires validation.
- Linux distribution information may not be available on every system.
- Application metrics are simulated rather than collected in real time.
- Application health is determined solely by CPU utilization.
- Invalid metric values are not currently validated.
- Reports are displayed in the terminal only.

## 7. Future Enhancements

- Collect real-time CPU and memory utilization.
- Retrieve disk utilization and network information.
- Implement exception handling.
- Validate input metrics.
- Export reports to JSON and CSV.
- Introduce reusable functions.
- Implement automated unit testing.
- Extend inventory collection to AWS EC2 instances.
- Integrate with observability platforms.

## 8. Key Learnings

- Understood and modified AI-generated Python code.
- Implemented platform-specific conditional logic.
- Developed an application health checker independently.
- Identified and corrected boundary condition defects.
- Applied Python fundamentals to infrastructure automation and SRE scenarios.

## Learning Methodology

```mermaid
flowchart LR
    A[Define Requirements] --> B[Generate]
    B --> C[Execute]
    C --> D[Understand]
    D --> E[Modify]
    E --> F[Test]
    F --> G[Document]
```

## References

- [Python Official Documentation](https://docs.python.org/3/)
- [Python Platform Module](https://docs.python.org/3/library/platform.html)
- [Python OS Module](https://docs.python.org/3/library/os.html)
- [Python Datetime Module](https://docs.python.org/3/library/datetime.html)
- [PEP 8 — Python Style Guide](https://peps.python.org/pep-0008/)

---

Part of the **Python for Cloud Engineers** learning journey.
