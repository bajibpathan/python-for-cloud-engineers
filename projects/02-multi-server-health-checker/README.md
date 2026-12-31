# Multi-Server Health Checker & EC2 Cost Estimator

## Overview

This project is part of the 30-Day Python for Cloud Engineers
learning journey.

The project demonstrates how Python collections, loops,
conditional statements and aggregation techniques can be
used to process infrastructure inventories, evaluate server
health and estimate cloud infrastructure costs.

Two Python applications were developed:

1. Multi-Server Health Checker
2. AWS EC2 Cost Estimator — Independent Coding Challenge

Both applications use simulated infrastructure data and
require no external dependencies or AWS credentials.

---

## Learning Objectives

- Work with lists, tuples and dictionaries.
- Process nested infrastructure data.
- Implement loops and conditional statements.
- Calculate and aggregate infrastructure metrics.
- Track maximum values and associated resources.
- Generate formatted infrastructure reports.
- Implement defensive programming techniques.
- Improve code quality through refactoring.
- Validate functionality through regression testing.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3 | Application development |
| VS Code | Development environment |
| Git | Version control |
| GitHub | Source code and documentation |
| Mermaid | Workflow visualization |
| Markdown | Technical documentation |

Development and testing environment:

- Operating System: macOS
- Python Version: 3.14.3
- External Dependencies: None

---

## Project Structure

```text
02-multi-server-health-checker/
├── server_health.py
├── ec2_cost_estimator.py
└── README.md
```

---

## High-Level Architecture

```mermaid
flowchart TD
    A[Simulated Infrastructure Inventory]
    A --> B[Multi-Server Health Checker]
    A --> C[AWS EC2 Cost Estimator]

    B --> D[Instance State Evaluation]
    C --> E[Instance State Evaluation]

    D --> F[CPU Health Classification]
    E --> G[Compute Cost Calculation]

    F --> H[Health Metrics Aggregation]
    G --> I[Cost Classification and Aggregation]

    H --> J[Infrastructure Health Report]
    I --> K[Infrastructure Cost Report]
```

The applications operate independently using their own
simulated infrastructure inventories.

No actual AWS resources are created, modified or queried.

---

# Application 1 — Multi-Server Health Checker

## Objective

Develop a Python application that evaluates the health
of multiple servers using CPU utilization and instance
state.

The application generates an infrastructure health
report containing individual server health status
and aggregated CPU metrics.

## Features

- Process multiple server records.
- Evaluate running and stopped server states.
- Classify servers based on CPU utilization.
- Count healthy, warning and critical servers.
- Calculate average CPU utilization.
- Identify maximum CPU utilization.
- Exclude stopped servers from CPU aggregation.
- Handle empty infrastructure inventories.
- Prevent division-by-zero exceptions.
- Generate a formatted terminal report.

## Input Data

Each server is represented as a Python dictionary
containing the following attributes.

| Attribute | Description | Example |
|---|---|---|
| hostname | Server identifier | web-01 |
| cpu_utilization | CPU utilization percentage | 72.50 |
| state | Server operational state | running |

Multiple server dictionaries are stored in a Python list.

## Health Classification Rules

| Condition | Health Status |
|---|---|
| CPU below 70% | Healthy |
| CPU from 70% to below 90% | Warning |
| CPU 90% or above | Critical |
| Instance stopped | Stopped |

Stopped instances are excluded from average and maximum
CPU calculations.

The CPU thresholds are illustrative and do not represent
universal production monitoring standards.

## Application Workflow

```mermaid
flowchart TD
    A([Start]) --> B[Load Server Inventory]
    B --> C[Initialize Counters and Metrics]
    C --> D{More Servers?}

    D -->|Yes| E[Read Server Attributes]
    E --> F{Server Running?}

    F -->|No| G[Classify as Stopped]
    G --> H[Update Stopped Counter]

    F -->|Yes| I[Update Running Counter and CPU Total]
    I --> J{CPU >= 90?}

    J -->|Yes| K[Classify as Critical]
    J -->|No| L{CPU >= 70?}

    L -->|Yes| M[Classify as Warning]
    L -->|No| N[Classify as Healthy]

    K --> O[Update Health Counter and Maximum CPU]
    M --> O
    N --> O

    H --> P[Display Server Details]
    O --> P
    P --> D

    D -->|No| Q{Running Count > 0?}
    Q -->|Yes| R[Calculate Average CPU and Format Maximum]
    Q -->|No| S[Set CPU Metrics to Not Available]

    R --> T[Display Infrastructure Summary]
    S --> T
    T --> U([End])
```

## Sample Infrastructure Inventory

| Hostname | CPU Utilization | State | Health Status |
|---|---:|---|---|
| web-01 | 72.50% | running | Warning |
| web-02 | 75.25% | running | Warning |
| app-01 | 92.80% | running | Critical |
| db-01 | 65.00% | running | Healthy |
| cache-01 | 25.50% | running | Healthy |
| api-01 | 88.50% | running | Warning |

## Expected Infrastructure Summary

| Metric | Value |
|---|---|
| Total Servers | 6 |
| Running Servers | 6 |
| Stopped Servers | 0 |
| Healthy Servers | 2 |
| Warning Servers | 3 |
| Critical Servers | 1 |
| Maximum CPU Utilization | 92.80% |

Average CPU utilization is calculated dynamically from
the running server inventory.

## Execution

From the project directory:

```bash
python3 server_health.py
```

## Regression Testing

| Test ID | Scenario | Expected Result | Status |
|---|---|---|---|
| TC-01 | CPU 0% | Healthy | Passed |
| TC-02 | CPU 69.99% | Healthy | Passed |
| TC-03 | CPU 70% | Warning | Passed |
| TC-04 | CPU 89.99% | Warning | Passed |
| TC-05 | CPU 90% | Critical | Passed |
| TC-06 | CPU 100% | Critical | Passed |
| TC-07 | Stopped server with CPU 0% | Stopped | Passed |
| TC-08 | Stopped server with CPU 95% | Excluded from CPU aggregation | Passed |
| TC-09 | All servers stopped | CPU metrics unavailable | Passed |
| TC-10 | Empty inventory | Zero counts and no exceptions | Passed |

### Test Execution Summary

| Metric | Result |
|---|---|
| Total Test Cases | 10 |
| Passed | 10 |
| Failed | 0 |
| Pass Percentage | 100% |

---

# Application 2 — AWS EC2 Cost Estimator

## Objective

Independently develop a Python application that estimates
monthly and annual EC2 compute costs using simulated
infrastructure inventory and hourly pricing.

This application reinforces the Python concepts learned
during the Multi-Server Health Checker exercise.

## Features

- Process simulated EC2 instance inventories.
- Evaluate instance operational states.
- Calculate monthly compute costs.
- Classify instances based on monthly cost.
- Calculate total infrastructure compute costs.
- Calculate average monthly cost.
- Identify maximum monthly cost.
- Identify the most expensive running instance.
- Estimate annual infrastructure compute costs.
- Handle empty inventories.
- Handle zero-cost running instances.
- Prevent division-by-zero exceptions.
- Generate a formatted infrastructure cost report.

## Input Data

| Attribute | Description | Example |
|---|---|---|
| hostname | Instance identifier | web-01 |
| instance_type | EC2 instance type | t3.micro |
| hourly_cost | Illustrative hourly compute rate | 0.0104 |
| state | Instance operational state | running |

The application enriches each instance dictionary with
two additional attributes:

| Attribute | Description |
|---|---|
| monthly_cost | Calculated monthly compute cost |
| cost_category | Assigned cost classification |

## Configuration Constants

| Constant | Value | Purpose |
|---|---:|---|
| MONTHLY_HOURS | 730 | Estimated monthly runtime |
| MONTHS_PER_YEAR | 12 | Annual cost estimation |
| MEDIUM_COST_THRESHOLD | 25 | Medium-cost lower threshold |
| HIGH_COST_THRESHOLD | 100 | High-cost lower threshold |
| REPORT_WIDTH | 90 | Terminal report width |

## Cost Calculation Rules

### Monthly Compute Cost

```text
Monthly Cost = Hourly Cost × Monthly Hours
```

### Total Monthly Compute Cost

```text
Total Monthly Cost = Sum of Running Instance Costs
```

### Average Monthly Compute Cost

```text
Average Monthly Cost = Total Monthly Cost / Running Count
```

### Estimated Annual Compute Cost

```text
Estimated Annual Cost = Total Monthly Cost × 12
```

Stopped instances have zero compute cost in this
simulation.

Average and maximum cost metrics are unavailable
when no instances are running.

## Cost Classification Rules

| Monthly Compute Cost | Category |
|---|---|
| Below $25 | Low |
| $25 to below $100 | Medium |
| $100 and above | High |
| Instance stopped | Stopped |

These classifications are illustrative business rules
defined for this learning exercise.

## Application Workflow

```mermaid
flowchart TD
    A([Start]) --> B[Load EC2 Instance Inventory]
    B --> C[Initialize Configuration and Counters]
    C --> D{More Instances?}

    D -->|Yes| E[Read Instance Attributes]
    E --> F{Instance Running?}

    F -->|No| G[Set Monthly Cost to Zero]
    G --> H[Classify as Stopped]
    H --> I[Update Stopped Counter]
    I --> D

    F -->|Yes| J[Calculate Monthly Compute Cost]
    J --> K[Update Running Count and Total Cost]

    K --> L{Monthly Cost Below 25?}
    L -->|Yes| M[Classify as Low]
    L -->|No| N{Monthly Cost Below 100?}

    N -->|Yes| O[Classify as Medium]
    N -->|No| P[Classify as High]

    M --> Q[Update Cost Category Counter]
    O --> Q
    P --> Q

    Q --> R{First Running Instance or Higher Cost?}
    R -->|Yes| S[Update Maximum Cost and Hostname]
    R -->|No| D
    S --> D

    D -->|No| T[Calculate Total and Annual Costs]
    T --> U{Running Count > 0?}

    U -->|Yes| V[Calculate Average and Format Maximum]
    U -->|No| W[Set Running-Only Metrics to Not Available]

    V --> X[Generate Infrastructure Cost Report]
    W --> X
    X --> Y([End])
```

## Sample Infrastructure Inventory

| Hostname | Instance Type | Hourly Cost | State |
|---|---|---:|---|
| web-01 | t3.micro | $0.0104 | running |
| web-02 | t3.small | $0.0208 | running |
| app-01 | m5.large | $0.0960 | running |
| db-01 | r5.xlarge | $0.2520 | running |
| cache-01 | t3.medium | $0.0416 | stopped |
| api-01 | m5.xlarge | $0.1920 | running |

## Sample Output

```text
==========================================================================================
                              AWS EC2 COST ESTIMATION REPORT
==========================================================================================
Hostname        Instance Type        State           Monthly Cost (USD)   Category
------------------------------------------------------------------------------------------
web-01          t3.micro             running         $7.59                Low
web-02          t3.small             running         $15.18               Low
app-01          m5.large             running         $70.08               Medium
db-01           r5.xlarge            running         $183.96              High
cache-01        t3.medium            stopped         $0.00                Stopped
api-01          m5.xlarge            running         $140.16              High
------------------------------------------------------------------------------------------
INFRASTRUCTURE COST SUMMARY
------------------------------------------------------------------------------------------
Total Instances               : 6
Running Instances             : 5
Stopped Instances             : 1
Low Cost Instances            : 2
Medium Cost Instances         : 1
High Cost Instances           : 2
Total Monthly Cost            : $416.98
Average Monthly Cost          : $83.40
Maximum Monthly Cost          : $183.96
Most Expensive Instance       : db-01
Estimated Annual Cost         : $5003.71
==========================================================================================
```

Individual displayed costs are rounded to two decimal
places. Aggregated costs are calculated using unrounded
values before display formatting.

## Execution

From the project directory:

```bash
python3 ec2_cost_estimator.py
```

## Regression Testing

| Test ID | Scenario | Expected Result | Status |
|---|---|---|---|
| TC-01 | Original inventory | Correct costs and counters | Passed |
| TC-02 | Monthly cost $24.99 | Low | Passed |
| TC-03 | Monthly cost $25.00 | Medium | Passed |
| TC-04 | Monthly cost $99.99 | Medium | Passed |
| TC-05 | Monthly cost $100.00 | High | Passed |
| TC-06 | Stopped instance with nonzero hourly rate | Zero compute cost | Passed |
| TC-07 | All instances stopped | Zero totals and unavailable running-only metrics | Passed |
| TC-08 | Empty inventory | Zero counts and no exceptions | Passed |
| TC-09 | Equal maximum costs | First matching running instance retained | Passed |
| TC-10 | Stopped instance followed by zero-cost running instance | Running instance hostname selected | Passed |

### Test Execution Summary

| Metric | Result |
|---|---|
| Total Test Cases | 10 |
| Passed | 10 |
| Failed | 0 |
| Pass Percentage | 100% |

---

# Engineering Practices

## Defects Identified and Resolved

| Defect ID | Application | Issue | Resolution | Status |
|---|---|---|---|---|
| DEF-01 | Health Checker | Maximum CPU displayed as zero when no servers were running | Display unavailable metrics appropriately | Resolved |
| DEF-02 | Cost Estimator | Division by zero for empty or stopped inventories | Validate running count before division | Resolved |
| DEF-03 | Cost Estimator | Incorrect total and annual cost display | Separate total costs from running-only metrics | Resolved |
| DEF-04 | Cost Estimator | Zero-cost running instance not identified | Initialize hostname with None and capture first running instance | Resolved |
| DEF-05 | Cost Estimator | Stopped instance considered during maximum cost tracking | Move maximum cost logic inside running-instance condition | Resolved |
| DEF-06 | Cost Estimator | Incorrect hostname display after refactoring | Use the formatted hostname display variable | Resolved |

## Code Refactoring

The following improvements were implemented during
the EC2 Cost Estimator development:

- Introduced configuration constants.
- Simplified variable names.
- Removed redundant variable initialization.
- Reduced repetitive dictionary access.
- Simplified conditional expressions.
- Consolidated maximum cost and hostname tracking.
- Separated calculations from presentation.
- Improved comments and code organization.
- Standardized terminal report formatting.

Regression testing was performed after code changes
to verify that existing functionality remained intact.

## Defensive Programming

The applications handle the following scenarios:

- Empty infrastructure inventories.
- All instances stopped.
- Zero-cost running instances.
- Division-by-zero conditions.
- Unavailable aggregate metrics.
- Equal maximum cost values.

Both applications assume valid input data.

---

## Python Concepts Applied

| Concept | Practical Implementation |
|---|---|
| Lists | Infrastructure inventories |
| Dictionaries | Server and instance attributes |
| Nested collections | Multiple infrastructure records |
| Dictionary mutation | Cost data enrichment |
| For loops | Inventory processing |
| Conditional statements | Health and cost classification |
| Logical operators | Maximum cost tracking |
| Counters | Infrastructure resource counts |
| Accumulators | CPU and cost aggregation |
| Constants | Configurable thresholds |
| None | Uninitialized resource tracking |
| F-strings | Formatted infrastructure reports |
| Defensive programming | Handling empty inventories |
| Refactoring | Improving code maintainability |
| Regression testing | Validating existing functionality |

---

## Real-World Cloud Engineering Applications

The concepts demonstrated in this project provide
a foundation for developing:

- AWS resource inventory automation.
- Infrastructure health monitoring.
- CloudWatch metric analysis.
- Cloud cost reporting.
- FinOps automation.
- Infrastructure compliance reporting.
- SRE operational dashboards.
- Resource optimization tools.

---

## Limitations

- Both applications use simulated infrastructure data.
- No live AWS API integration is implemented.
- Only running and stopped instance states are modeled.
- Input values are assumed to be valid.
- CPU utilization is the only health metric evaluated.
- Hourly EC2 pricing is illustrative.
- Monthly runtime is assumed to be 730 hours.
- Storage, networking, taxes and other AWS charges
  are excluded.
- Financial calculations use Python floating-point values.
- Reports are generated through the terminal.
- Testing is manual rather than automated.

---

## Future Enhancements

- Implement reusable Python functions.
- Introduce input validation and exception handling.
- Load infrastructure inventory from JSON files.
- Export reports to CSV and JSON.
- Implement structured logging.
- Introduce automated unit testing.
- Integrate AWS SDK for Python (Boto3).
- Retrieve actual EC2 instance inventory.
- Retrieve CPU metrics from Amazon CloudWatch.
- Integrate AWS Pricing API.
- Use Decimal arithmetic for financial calculations.
- Generate automated infrastructure reports.

---

## Lessons Learned

- Lists of dictionaries are useful for representing
  cloud infrastructure inventories.
- Python indentation determines execution flow.
- Boundary conditions must be tested carefully.
- Zero values and unavailable metrics are different.
- Stopped resources must be excluded from metrics
  that apply only to running resources.
- Maximum values and associated resource names
  can be tracked during a single iteration.
- Calculations should retain precision until display.
- Refactoring can introduce functional regressions.
- Regression testing is essential after code changes.
- AI-assisted development requires understanding,
  validation and independent problem-solving.

---

## Overall Project Validation

| Application | Tests Executed | Passed | Failed |
|---|---:|---:|---:|
| Multi-Server Health Checker | 10 | 10 | 0 |
| AWS EC2 Cost Estimator | 10 | 10 | 0 |
| Total | 20 | 20 | 0 |

Overall Test Pass Percentage: 100%

---

## Learning Methodology

```mermaid
flowchart LR
    A[Learn] --> B[Build]
    B --> C[Understand]
    C --> D[Modify]
    D --> E[Debug]
    E --> F[Refactor]
    F --> G[Test]
    G --> H[Document]
```

The Multi-Server Health Checker was developed using
an AI-assisted learning approach.

The AWS EC2 Cost Estimator was developed independently,
followed by AI-assisted code review, defect resolution
and refactoring guidance.

---

## References

- [Python Data Structures](https://docs.python.org/3/tutorial/datastructures.html)
- [Python Control Flow](https://docs.python.org/3/tutorial/controlflow.html)
- [Python Built-in Types](https://docs.python.org/3/library/stdtypes.html)
- [Python Input and Output](https://docs.python.org/3/tutorial/inputoutput.html)
- [PEP 8 — Python Style Guide](https://peps.python.org/pep-0008/)
- [Amazon EC2 Pricing](https://aws.amazon.com/ec2/pricing/)
- [AWS SDK for Python — Boto3](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html)
- [Amazon CloudWatch Documentation](https://docs.aws.amazon.com/cloudwatch/)
- [AWS FinOps Guidance](https://aws.amazon.com/cloud-financial-management/)

---

## Related Learning Notes

[Day 02 — Python Collections and Loops](../../notes/day-02-python-collections-and-loops.md)

---

## Author

**Baji Pathan**

Cloud Engineering | Enterprise Observability |
Infrastructure Automation | Performance Engineering

- [GitHub](https://github.com/bajibpathan)
- [LinkedIn](https://www.linkedin.com/in/baji-pathan-041529a6/)

---

[Back to Main Repository](../../README.md)