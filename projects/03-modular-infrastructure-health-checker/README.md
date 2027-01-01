
# Modular Infrastructure Health Checker

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![Architecture](https://img.shields.io/badge/Architecture-Modular-blue)
![Domain](https://img.shields.io/badge/Domain-Cloud%20Engineering-orange)
![Tests](https://img.shields.io/badge/Regression%20Tests-17%2F17%20Passed-brightgreen)
![Status](https://img.shields.io/badge/Status-Completed-success)

## 1. Project Overview

The Modular Infrastructure Health Checker is a Python-based application that analyzes simulated infrastructure inventory, evaluates server health based on CPU utilization and generates a consolidated infrastructure health report.

This project extends the Multi-Server Health Checker developed on Day 2 by introducing reusable functions, modular programming, separation of concerns and defensive programming techniques.

The application demonstrates foundational infrastructure monitoring and automation concepts applicable to Cloud Engineering, Site Reliability Engineering (SRE) and Cloud Operations.

---

## 2. Project Objectives

- Develop a modular Python application.
- Separate inventory collection, business logic and reporting.
- Implement reusable functions with parameters and return values.
- Evaluate infrastructure health using configurable CPU thresholds.
- Calculate infrastructure-level health metrics.
- Identify servers with the highest and lowest CPU utilization.
- Handle empty inventories and stopped instances safely.
- Preserve original inventory data.
- Perform functional and regression testing.

---

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Python built-in functions | Data processing and calculations |
| VS Code | Development environment |
| Python Virtual Environment | Environment isolation |
| Git | Version control |
| GitHub | Source code management |
| Markdown | Project documentation |
| Mermaid | Architecture and workflow diagrams |

No third-party Python libraries or AWS credentials are required.

---

## 4. Application Architecture

The application follows a modular architecture with four primary components.

```mermaid
flowchart TD
    A[main.py<br/>Application Orchestration]
    B[inventory.py<br/>Simulated Infrastructure Inventory]
    C[health.py<br/>Health Evaluation and Metrics]
    D[report.py<br/>Report Generation]
    E[Console Health Report]

    A -->|Load inventory| B
    B -->|Server inventory| A
    A -->|Analyze servers| C
    C -->|Results and metrics| A
    A -->|Generate report| D
    D --> E
```

### Module Responsibilities

| Module | Responsibility |
|---|---|
| main.py | Coordinates application execution |
| inventory.py | Provides simulated infrastructure inventory |
| health.py | Evaluates server health and calculates metrics |
| report.py | Formats and displays infrastructure health information |

This architecture allows individual components to be modified, reused and tested independently.

---

## 5. Application Workflow

```mermaid
flowchart TD
    A([Start]) --> B[Load infrastructure inventory]
    B --> C[Initialize results and metrics]
    C --> D{More servers?}

    D -->|Yes| E[Read server details]
    E --> F{Server stopped?}

    F -->|Yes| G[Classify as Stopped]
    G --> H[Increment stopped count]
    H --> D

    F -->|No| I[Evaluate CPU utilization]
    I --> J[Classify server health]
    J --> K[Update running and health counts]
    K --> L[Track maximum and minimum CPU]
    L --> D

    D -->|No| M{Running servers available?}
    M -->|Yes| N[Calculate average CPU and health percentage]
    M -->|No| O[Preserve unavailable metrics as None]

    N --> P[Generate infrastructure health report]
    O --> P
    P --> Q([End])
```

---

## 6. Project Structure

```text
03-modular-infrastructure-health-checker/
├── README.md
├── main.py
├── inventory.py
├── health.py
├── report.py
└── ec2-optimization-advisor/
    ├── README.md
    ├── main.py
    ├── inventory.py
    ├── optimizer.py
    └── report.py
```

The `ec2-optimization-advisor` directory contains a separate application developed as an independent coding challenge.

---

## 7. Functional Requirements

| ID | Requirement |
|---|---|
| FR01 | Load simulated infrastructure inventory |
| FR02 | Evaluate server health using CPU thresholds |
| FR03 | Identify running and stopped servers |
| FR04 | Calculate healthy, warning and critical server counts |
| FR05 | Calculate average CPU utilization |
| FR06 | Calculate maximum and minimum CPU utilization |
| FR07 | Identify highest and lowest CPU servers |
| FR08 | Calculate infrastructure health percentage |
| FR09 | Generate a formatted console report |
| FR10 | Handle empty and all-stopped inventories |
| FR11 | Preserve original inventory data |
| FR12 | Prevent unintended execution during module imports |

---

## 8. Simulated Infrastructure Inventory

The application uses a list of dictionaries to represent infrastructure resources.

Each server contains the following attributes.

| Attribute | Data Type | Description |
|---|---|---|
| hostname | String | Server identifier |
| environment | String | Deployment environment |
| cpu | Float | CPU utilization percentage |
| state | String | Running or stopped state |

### Sample Inventory

| Hostname | Environment | CPU (%) | State |
|---|---|---:|---|
| web-01 | Production | 45.50 | running |
| web-02 | Production | 75.25 | running |
| app-01 | Production | 92.80 | running |
| db-01 | Production | 65.00 | running |
| cache-01 | Development | 25.50 | running |
| api-01 | Production | 88.50 | running |
| batch-01 | Development | 95.00 | running |
| backup-01 | Production | 0.00 | stopped |

---

## 9. Health Classification

Server health is determined using configurable CPU utilization thresholds.

```python
WARNING_THRESHOLD = 70
CRITICAL_THRESHOLD = 90
```

| Condition | Health Status |
|---|---|
| Server state is stopped | Stopped |
| CPU utilization below 70% | Healthy |
| CPU utilization from 70% to below 90% | Warning |
| CPU utilization at or above 90% | Critical |

The stopped state takes precedence over CPU-based classification.

Stopped servers are excluded from CPU statistics and infrastructure health percentage calculations.

---

## 10. Core Functionality

### 10.1 Inventory Collection

**Module:** `inventory.py`

**Function:** `load_inventory()`

Returns a fresh list of dictionaries containing simulated infrastructure inventory.

The inventory module can later be extended to retrieve infrastructure information from AWS APIs.

### 10.2 Health Evaluation

**Module:** `health.py`

**Function:** `evaluate_health()`

Evaluates individual server health using CPU utilization and server state.

```python
def evaluate_health(cpu_utilization, state="running"):
    """Return the health status of a server."""

    if state == "stopped":
        return "Stopped"

    if cpu_utilization >= CRITICAL_THRESHOLD:
        return "Critical"
    elif cpu_utilization >= WARNING_THRESHOLD:
        return "Warning"
    else:
        return "Healthy"
```

### 10.3 Infrastructure Metrics

**Module:** `health.py`

**Function:** `calculate_metrics()`

Processes the infrastructure inventory and returns:

- A list of enriched server records.
- A dictionary containing consolidated infrastructure metrics.

```python
results, metrics = health.calculate_metrics(servers)
```

The original inventory remains unchanged.

### 10.4 Report Generation

**Module:** `report.py`

Reusable reporting functions include:

| Function | Purpose |
|---|---|
| format_cpu() | Format numeric CPU and percentage values |
| format_hostname() | Format available or unavailable hostnames |
| generate_report() | Display server details and summary metrics |

Formatting logic is kept separate from business calculations.

### 10.5 Application Orchestration

**Module:** `main.py`

```python
import inventory
import health
import report


def main():
    """Coordinate the infrastructure health check."""

    servers = inventory.load_inventory()
    results, metrics = health.calculate_metrics(servers)
    report.generate_report(results, metrics)


if __name__ == "__main__":
    main()
```

The main guard prevents automatic report execution when the module is imported.

---

## 11. Infrastructure Metrics

The application calculates the following metrics.

| Metric | Description |
|---|---|
| Total servers | Number of inventory records |
| Running servers | Number of running instances |
| Stopped servers | Number of stopped instances |
| Healthy servers | Running servers classified as Healthy |
| Warning servers | Running servers classified as Warning |
| Critical servers | Running servers classified as Critical |
| Average CPU | Average CPU utilization of running servers |
| Maximum CPU | Highest CPU utilization |
| Minimum CPU | Lowest CPU utilization |
| Highest CPU server | Server with the highest CPU utilization |
| Lowest CPU server | Server with the lowest CPU utilization |
| Health percentage | Percentage of running servers classified as Healthy |

### Average CPU Utilization

```python
average_cpu = sum(cpu_values) / running_servers
```

### Infrastructure Health Percentage

```python
health_percentage = (
    healthy_servers / running_servers
) * 100
```

These calculations are performed only when running servers are available.

The infrastructure health percentage represents CPU-based health classification, not service availability or an SLO measurement.

---

## 12. Prerequisites

- Python 3.10 or later.
- Git.
- A terminal or command prompt.

The application was developed and tested using Python 3.14.3 on macOS.

Other Python versions and operating systems have not been independently validated.

---

## 13. How to Execute

### Clone the Repository

```bash
git clone https://github.com/bajibpathan/python-for-cloud-engineers.git
```

### Navigate to the Project

```bash
cd python-for-cloud-engineers/projects/03-modular-infrastructure-health-checker
```

### Execute the Application

```bash
python3 main.py
```

No additional dependency installation is required.

---

## 14. Expected Application Output

### Server Health Report

```text
======================================================================
                 MODULAR INFRASTRUCTURE HEALTH CHECKER
======================================================================

Hostname        Environment     CPU (%)    Health
----------------------------------------------------------------------
web-01          Production      45.50      Healthy
web-02          Production      75.25      Warning
app-01          Production      92.80      Critical
db-01           Production      65.00      Healthy
cache-01        Development     25.50      Healthy
api-01          Production      88.50      Warning
batch-01        Development     95.00      Critical
backup-01       Production       0.00      Stopped
----------------------------------------------------------------------

INFRASTRUCTURE HEALTH SUMMARY

Total Servers             : 8
Running Servers           : 7
Stopped Servers           : 1
Healthy Servers           : 3
Warning Servers           : 2
Critical Servers          : 2

Average CPU               : 69.65%
Maximum CPU               : 95.00%
Minimum CPU               : 25.50%
Highest CPU Server        : batch-01
Lowest CPU Server         : cache-01
Infrastructure Health     : 42.86%
======================================================================
```

The output above is representative of the expected report. Exact column alignment and labels may vary.

---

## 15. Defensive Programming

### Division-by-Zero Protection

CPU statistics and health percentage are calculated only when running servers are available.

```python
if metrics["running_servers"] > 0:
    metrics["average_cpu"] = (
        sum(cpu_values) / metrics["running_servers"]
    )

    metrics["health_percentage"] = (
        metrics["healthy_servers"]
        / metrics["running_servers"]
    ) * 100
```

### Handling Unavailable Metrics

```python
def format_cpu(cpu_value):
    """Return a formatted percentage or Not Available."""

    if cpu_value is None:
        return "Not Available"

    return f"{cpu_value:.2f}%"
```

This approach distinguishes unavailable metrics from valid zero values.

### Maximum CPU Tracking

```python
if (
    metrics["maximum_cpu"] is None
    or cpu > metrics["maximum_cpu"]
):
    metrics["maximum_cpu"] = cpu
    metrics["highest_cpu_server"] = hostname
```

### Minimum CPU Tracking

```python
if (
    metrics["minimum_cpu"] is None
    or cpu < metrics["minimum_cpu"]
):
    metrics["minimum_cpu"] = cpu
    metrics["lowest_cpu_server"] = hostname
```

Strict comparison preserves the first matching server when multiple servers have identical CPU utilization.

---

## 16. Testing and Validation

The application was validated using functional, boundary value, edge-case and regression testing.

### Regression Test Results

| Test ID | Test Scenario | Expected Result | Status |
|---|---|---|---|
| TC01 | Normal infrastructure inventory | Correct health report and metrics | Passed |
| TC02 | CPU utilization at 0% | Healthy | Passed |
| TC03 | CPU utilization at 69.99% | Healthy | Passed |
| TC04 | CPU utilization at 70% | Warning | Passed |
| TC05 | CPU utilization at 89.99% | Warning | Passed |
| TC06 | CPU utilization at 90% | Critical | Passed |
| TC07 | CPU utilization at 100% | Critical | Passed |
| TC08 | Stopped server with high CPU | Stopped and excluded from CPU statistics | Passed |
| TC09 | All servers stopped | Unavailable CPU statistics and health percentage | Passed |
| TC10 | Empty inventory | Zero counts and no runtime exception | Passed |
| TC11 | Identical maximum CPU values | First matching server selected | Passed |
| TC12 | Identical minimum CPU values | First matching server selected | Passed |
| TC13 | Running server with 0% CPU | Valid zero CPU statistics | Passed |
| TC14 | No healthy running servers | Health percentage 0.00% | Passed |
| TC15 | All running servers healthy | Health percentage 100.00% | Passed |
| TC16 | Module import behavior | No unintended application execution | Passed |
| TC17 | Original inventory preservation | Input inventory remains unchanged | Passed |

### Test Execution Summary

| Metric | Result |
|---|---:|
| Total test cases | 17 |
| Passed | 17 |
| Failed | 0 |
| Pass percentage | 100% |

All regression tests were manually executed and validated in the local development environment.

Automated test frameworks have not yet been introduced.

---

## 17. Defects Identified and Resolved

| Defect ID | Description | Resolution | Status |
|---|---|---|---|
| DAY03-HEALTH-DEF-001 | Unavailable lowest CPU hostname displayed as None | Introduced reusable hostname formatting | Resolved |

### Key Debugging Lessons

- Missing values should be formatted consistently.
- Business logic should return raw values rather than display strings.
- Zero is a valid numeric measurement.
- None represents unavailable information.
- Regression testing is essential after refactoring.

---

## 18. Code Refactoring Improvements

The following improvements were implemented during development:

- Separated inventory, business logic and reporting into modules.
- Introduced reusable health evaluation functions.
- Centralized CPU threshold configuration.
- Consolidated infrastructure statistics into a metrics dictionary.
- Removed redundant minimum CPU calculations.
- Introduced reusable hostname formatting.
- Consolidated post-processing conditions.
- Preserved original inventory records.
- Implemented the Python main guard.

---

## 19. Python Concepts Demonstrated

| Concept | Practical Implementation |
|---|---|
| Functions | Health evaluation and report generation |
| Parameters | Passing inventory and metrics between functions |
| Default arguments | Default running server state |
| Return values | Returning processed data |
| Tuple unpacking | Receiving results and metrics |
| Local variables | Independent function execution |
| Constants | CPU threshold configuration |
| Lists | Infrastructure inventory and results |
| Dictionaries | Server records and summary metrics |
| Loops | Processing infrastructure inventory |
| Conditional statements | Health classification |
| Continue statement | Excluding stopped servers from CPU statistics |
| Modules | Separation of application responsibilities |
| Imports | Reusing functionality across modules |
| Main guard | Controlling application execution |
| Short-circuit evaluation | Safe maximum and minimum comparisons |
| Defensive programming | Handling empty inventories and missing values |
| F-strings | Formatted infrastructure reports |

---

## 20. Cloud Engineering and SRE Use Cases

The architecture and programming concepts demonstrated in this project can be extended to:

- EC2 infrastructure inventory reporting.
- CloudWatch metrics processing.
- Infrastructure health dashboards.
- Server utilization analysis.
- Capacity planning.
- Incident investigation.
- Infrastructure compliance reporting.
- Cloud Operations automation.
- Scheduled infrastructure health checks.

The modular architecture allows the simulated inventory to be replaced with actual cloud resource data without redesigning the entire application.

---

## 21. Known Limitations

- Uses simulated infrastructure inventory.
- Does not connect to an actual AWS account.
- Does not retrieve real-time CloudWatch metrics.
- Health classification is based only on CPU utilization.
- Assumes valid input data and supported server states.
- Does not implement structured logging.
- Does not implement exception handling for malformed inventory.
- Does not provide automated alerts.
- Does not include historical trend analysis.
- Regression testing is currently manual.

The application is an educational simulation and should not be used as a standalone production infrastructure monitoring solution.

---

## 22. Future Enhancements

- [ ] Integrate AWS Boto3.
- [ ] Retrieve EC2 instance inventory dynamically.
- [ ] Retrieve CloudWatch CPU utilization metrics.
- [ ] Support multiple AWS regions.
- [ ] Implement memory and disk utilization analysis.
- [ ] Add JSON and CSV report exports.
- [ ] Introduce structured logging.
- [ ] Implement input validation and exception handling.
- [ ] Add automated unit testing using pytest.
- [ ] Implement GitHub Actions for continuous integration.
- [ ] Integrate SNS notifications for critical infrastructure conditions.
- [ ] Support scheduled execution using AWS Lambda and EventBridge.

---

## 23. Independent Coding Challenge

### AWS EC2 Resource Optimization Advisor

As part of Day 3, a separate modular application was independently developed to identify simulated EC2 resource optimization opportunities and estimate potential infrastructure cost savings.

The challenge demonstrates the application of Python functions, modular programming, financial calculations, defensive programming and regression testing.

**Project:** [AWS EC2 Resource Optimization Advisor](./ec2-optimization-advisor/)

---

## 24. Learning Outcomes

Through this project, I gained practical experience in:

- Designing modular Python applications.
- Implementing reusable functions.
- Separating data collection, business logic and presentation.
- Processing infrastructure inventories.
- Calculating infrastructure health metrics.
- Handling missing values and edge cases.
- Preserving input data.
- Debugging and refactoring applications.
- Performing structured regression testing.
- Applying Python programming concepts to Cloud Engineering and SRE scenarios.

---

## 25. References

- [Python Functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
- [Python Modules](https://docs.python.org/3/tutorial/modules.html)
- [Python Main Environment](https://docs.python.org/3/library/__main__.html)
- [Python PEP 8 Style Guide](https://peps.python.org/pep-0008/)
- [Amazon EC2 Documentation](https://docs.aws.amazon.com/ec2/)
- [Amazon CloudWatch Documentation](https://docs.aws.amazon.com/cloudwatch/)
- [AWS Boto3 Documentation](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html)

---

## 26. Learning Notes

[Day 03 — Python Functions and Modular Programming](../../notes/day-03-python-functions-and-modular-programming.md)

---

## 27. Author

**Baji Pathan**

Cloud Engineering | Enterprise Observability | Infrastructure Automation

- [GitHub](https://github.com/bajibpathan)
- [LinkedIn](https://www.linkedin.com/in/baji-pathan-041529a6/)

---

**Learning Program:** 30-Day AI-Assisted Python for Cloud Engineers

**Day:** 03

**Project:** Modular Infrastructure Health Checker

**Status:** Completed
