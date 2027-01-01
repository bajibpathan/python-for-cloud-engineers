
# AWS EC2 Resource Optimization Advisor

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![AWS](https://img.shields.io/badge/AWS-EC2-orange?logo=amazonwebservices)
![Architecture](https://img.shields.io/badge/Architecture-Modular-blue)
![Domain](https://img.shields.io/badge/Domain-Cloud%20Engineering%20%7C%20FinOps-orange)
![Tests](https://img.shields.io/badge/Regression%20Tests-17%2F17%20Passed-brightgreen)
![Status](https://img.shields.io/badge/Status-Completed-success)

## 1. Project Overview

The AWS EC2 Resource Optimization Advisor is a modular Python application that analyzes simulated EC2 infrastructure inventory, identifies resource optimization opportunities and estimates potential infrastructure cost savings.

The application evaluates CPU utilization, classifies instances into optimization categories, calculates monthly compute costs and generates a consolidated infrastructure optimization report.

This project was independently developed as part of Day 3 of the 30-Day AI-Assisted Python for Cloud Engineers learning program.

It demonstrates practical Python programming, modular application design, defensive programming and foundational Cloud Engineering and FinOps concepts.

---

## 2. Project Objectives

- Independently design and develop a modular Python application.
- Analyze simulated AWS EC2 infrastructure inventory.
- Identify underutilized and highly utilized instances.
- Generate CPU-based resource optimization recommendations.
- Calculate estimated monthly compute costs.
- Estimate potential monthly and annual savings.
- Calculate projected infrastructure costs.
- Identify the instance with the highest savings potential.
- Handle empty inventories and zero-cost scenarios.
- Preserve original infrastructure inventory data.
- Perform structured functional and regression testing.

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

The application follows a modular architecture that separates inventory collection, business logic, financial calculations and presentation.

```mermaid
flowchart TD
    A[main.py<br/>Application Orchestration]
    B[inventory.py<br/>Simulated EC2 Inventory]
    C[optimizer.py<br/>Optimization and Cost Analysis]
    D[report.py<br/>Report Generation]
    E[Console Optimization Report]

    A -->|Load inventory| B
    B -->|EC2 inventory| A
    A -->|Analyze inventory| C
    C -->|Results and metrics| A
    A -->|Generate report| D
    D --> E
```

### Module Responsibilities

| Module | Responsibility |
|---|---|
| main.py | Coordinates application execution |
| inventory.py | Provides simulated EC2 inventory |
| optimizer.py | Evaluates optimization opportunities and calculates costs and savings |
| report.py | Formats and displays optimization results |

This architecture allows individual components to be modified, reused and tested independently.

---

## 5. Application Workflow

```mermaid
flowchart TD
    A([Start]) --> B[Load EC2 inventory]
    B --> C[Initialize results and metrics]
    C --> D{More instances?}

    D -->|Yes| E[Read instance details]
    E --> F[Initialize per-instance savings]
    F --> G{Instance stopped?}

    G -->|Yes| H[Classify as Stopped]
    H --> I[Set monthly cost to zero]

    G -->|No| J[Calculate monthly compute cost]
    J --> K{Evaluate CPU utilization}

    K -->|Below 20 percent| L[Downsize Candidate]
    K -->|20 to below 80 percent| M[Optimized]
    K -->|80 percent or above| N[Scale Up Candidate]

    L --> O[Calculate potential savings]
    O --> P[Update highest savings opportunity]

    M --> Q[No potential savings]
    N --> Q

    I --> R[Store processed instance]
    P --> R
    Q --> R

    R --> D

    D -->|No| S[Calculate consolidated financial metrics]
    S --> T{Total compute cost greater than zero?}

    T -->|Yes| U[Calculate savings percentage]
    T -->|No| V[Preserve savings percentage as None]

    U --> W[Generate optimization report]
    V --> W

    W --> X([End])
```

---

## 6. Project Structure

```text
ec2-optimization-advisor/
├── README.md
├── main.py
├── inventory.py
├── optimizer.py
└── report.py
```

---

## 7. Functional Requirements

| ID | Requirement |
|---|---|
| FR01 | Load simulated EC2 infrastructure inventory |
| FR02 | Evaluate CPU-based optimization recommendations |
| FR03 | Identify running and stopped instances |
| FR04 | Calculate monthly compute costs |
| FR05 | Estimate potential monthly savings |
| FR06 | Estimate potential annual savings |
| FR07 | Calculate projected monthly compute costs |
| FR08 | Calculate potential savings percentage |
| FR09 | Identify the highest savings instance |
| FR10 | Calculate maximum potential monthly savings |
| FR11 | Generate a formatted optimization report |
| FR12 | Handle empty and all-stopped inventories |
| FR13 | Handle zero-cost instances |
| FR14 | Preserve original inventory data |
| FR15 | Prevent unintended application execution during module imports |

---

## 8. Simulated EC2 Inventory

The application represents EC2 infrastructure using a list of dictionaries.

### Inventory Attributes

| Attribute | Data Type | Description |
|---|---|---|
| hostname | String | Instance identifier |
| instance_type | String | EC2 instance type |
| cpu | Float | CPU utilization percentage |
| hourly_cost | Float | Simulated hourly compute cost in USD |
| state | String | Running or stopped state |

### Sample Inventory

| Hostname | Instance Type | CPU (%) | Hourly Cost (USD) | State |
|---|---|---:|---:|---|
| web-01 | t3.micro | 8.50 | 0.0104 | running |
| web-02 | t3.small | 45.00 | 0.0208 | running |
| app-01 | m5.large | 92.50 | 0.0960 | running |
| db-01 | r5.xlarge | 15.00 | 0.2520 | running |
| cache-01 | t3.medium | 0.00 | 0.0416 | stopped |
| api-01 | m5.xlarge | 65.00 | 0.1920 | running |
| batch-01 | m5.large | 5.00 | 0.0960 | running |
| worker-01 | t3.small | 85.00 | 0.0208 | running |

The hourly rates are illustrative values used for educational purposes and do not represent verified current AWS pricing.

---

## 9. Configuration Constants

Application configuration is centralized in `optimizer.py`.

```python
OPTIMIZED_THRESHOLD = 20
SCALE_UP_THRESHOLD = 80
MONTHLY_HOURS = 730
MONTHS_PER_YEAR = 12
SAVINGS_RATE = 0.30
```

| Constant | Value | Purpose |
|---|---:|---|
| OPTIMIZED_THRESHOLD | 20 | Minimum CPU utilization for optimized classification |
| SCALE_UP_THRESHOLD | 80 | Minimum CPU utilization for scale-up classification |
| MONTHLY_HOURS | 730 | Estimated monthly operating hours |
| MONTHS_PER_YEAR | 12 | Annual savings calculation |
| SAVINGS_RATE | 0.30 | Hypothetical downsizing savings rate |

Centralizing configuration values improves maintainability and avoids hardcoded calculation values.

---

## 10. Optimization Classification

The application classifies instances according to CPU utilization and instance state.

| Condition | Recommendation |
|---|---|
| Instance state is stopped | Stopped |
| CPU utilization below 20% | Downsize Candidate |
| CPU utilization from 20% to below 80% | Optimized |
| CPU utilization at or above 80% | Scale Up Candidate |

The stopped state takes precedence over CPU-based recommendations.

### Optimization Evaluation Function

```python
def evaluate_optimization(cpu_usage):
    """Return the optimization recommendation."""

    if cpu_usage >= SCALE_UP_THRESHOLD:
        return "Scale Up Candidate"
    elif cpu_usage >= OPTIMIZED_THRESHOLD:
        return "Optimized"
    else:
        return "Downsize Candidate"
```

Stopped instances are handled separately within `analyze_inventory()`.

These classifications are simplified educational rules and do not represent actual AWS Compute Optimizer recommendations.

---

## 11. Financial Calculations

### 11.1 Monthly Compute Cost

Monthly compute cost is calculated using the hourly rate and estimated monthly operating hours.

```python
def calculate_monthly_cost(
    hourly_cost,
    monthly_hours=MONTHLY_HOURS
):
    """Return the calculated monthly compute cost."""

    return hourly_cost * monthly_hours
```

Formula:

```text
Monthly Compute Cost = Hourly Cost × Monthly Hours
```

Stopped instances have zero simulated compute cost.

### 11.2 Potential Monthly Savings

A hypothetical savings rate of 30% is applied only to downsize candidates.

```python
def calculate_potential_savings(
    monthly_cost,
    savings_rate=SAVINGS_RATE
):
    """Return the potential monthly savings."""

    return monthly_cost * savings_rate
```

Formula:

```text
Potential Monthly Savings = Monthly Compute Cost × Savings Rate
```

Optimized, stopped and scale-up candidates do not generate potential savings in this model.

### 11.3 Potential Annual Savings

```text
Annual Savings = Total Monthly Savings × 12
```

### 11.4 Projected Monthly Compute Cost

```text
Projected Monthly Cost = Total Monthly Cost - Total Monthly Savings
```

### 11.5 Potential Savings Percentage

```text
Savings Percentage = (Total Monthly Savings / Total Monthly Cost) × 100
```

The percentage is calculated only when the total monthly compute cost is greater than zero.

### Calculation Considerations

- Calculations retain floating-point precision during processing.
- Values are rounded to two decimal places for display.
- All financial values are expressed in USD.
- Potential savings are hypothetical estimates.
- Additional costs associated with scale-up recommendations are excluded.
- Storage, networking and other AWS service charges are excluded.

---

## 12. Core Application Functions

| Module | Function | Responsibility |
|---|---|---|
| inventory.py | load_inventory() | Return simulated EC2 inventory |
| optimizer.py | evaluate_optimization() | Classify CPU utilization |
| optimizer.py | calculate_monthly_cost() | Calculate monthly compute cost |
| optimizer.py | calculate_potential_savings() | Estimate potential monthly savings |
| optimizer.py | analyze_inventory() | Process inventory and calculate summary metrics |
| report.py | format_currency() | Format currency values |
| report.py | format_percentage() | Format percentage values |
| report.py | format_hostname() | Format available or unavailable hostnames |
| report.py | generate_report() | Display optimization results |
| main.py | main() | Coordinate application execution |

### Structured Return Values

The inventory analysis function returns two separate objects.

```python
results, metrics = optimizer.analyze_inventory(servers)
```

- `results`: List of processed EC2 instance records.
- `metrics`: Dictionary containing consolidated optimization and financial metrics.

The original inventory remains unchanged.

---

## 13. Application Orchestration

The application entry point coordinates the execution of all modules.

```python
import inventory
import optimizer
import report


def main():
    """Analyze and provide the EC2 optimization report."""

    servers = inventory.load_inventory()

    results, metrics = optimizer.analyze_inventory(servers)

    report.generate_report(results, metrics)


if __name__ == "__main__":
    main()
```

The Python main guard prevents unintended application execution when the module is imported.

---

## 14. Infrastructure Optimization Metrics

| Metric | Description |
|---|---|
| Total instances | Number of EC2 inventory records |
| Running instances | Number of running instances |
| Stopped instances | Number of stopped instances |
| Downsize candidates | Instances with low CPU utilization |
| Optimized instances | Instances within the configured CPU range |
| Scale-up candidates | Instances with high CPU utilization |
| Total monthly compute cost | Estimated monthly running compute cost |
| Potential monthly savings | Estimated monthly downsizing savings |
| Potential annual savings | Estimated annual downsizing savings |
| Projected monthly cost | Compute cost after estimated savings |
| Savings percentage | Estimated savings relative to current compute cost |
| Highest savings instance | Instance with the highest positive savings |
| Maximum monthly savings | Highest individual potential monthly savings |

---

## 15. Prerequisites

- Python 3.10 or later.
- Git.
- A terminal or command prompt.

The application was developed and tested using Python 3.14.3 on macOS.

Other Python versions and operating systems have not been independently validated.

---

## 16. How to Execute

### Clone the Repository

```bash
git clone https://github.com/bajibpathan/python-for-cloud-engineers.git
```

### Navigate to the Project

```bash
cd python-for-cloud-engineers/projects/03-modular-infrastructure-health-checker/ec2-optimization-advisor
```

### Execute the Application

```bash
python3 main.py
```

No third-party dependencies or AWS credentials are required.

---

## 17. Expected Application Output

### Instance Optimization Report

| Hostname | Recommendation | Monthly Cost | Potential Savings |
|---|---|---:|---:|
| web-01 | Downsize Candidate | $7.59 | $2.28 |
| web-02 | Optimized | $15.18 | $0.00 |
| app-01 | Scale Up Candidate | $70.08 | $0.00 |
| db-01 | Downsize Candidate | $183.96 | $55.19 |
| cache-01 | Stopped | $0.00 | $0.00 |
| api-01 | Optimized | $140.16 | $0.00 |
| batch-01 | Downsize Candidate | $70.08 | $21.02 |
| worker-01 | Scale Up Candidate | $15.18 | $0.00 |

### Infrastructure Optimization Summary

```text
===============================================================
              INFRASTRUCTURE OPTIMIZATION SUMMARY
===============================================================

Total Instances                         : 8
Running Instances                       : 7
Stopped Instances                       : 1
Downsize Candidates                     : 3
Optimized Instances                     : 2
Scale Up Candidates                     : 2

Total Monthly Compute Cost              : $502.24
Potential Monthly Savings               : $78.49
Potential Annual Savings                : $941.88
Projected Monthly Cost                  : $423.75
Potential Savings Percentage            : 15.63%
Highest Savings Instance                : db-01
Maximum Monthly Savings                 : $55.19

===============================================================
```

The output above represents the expected application results. Exact column alignment may vary.

Summary calculations use unrounded values, so totals may differ slightly from the sum of individually rounded display values.

---

## 18. Optimization Analysis

### Estimated Financial Impact

| Financial Metric | Estimated Value |
|---|---:|
| Current monthly compute cost | $502.24 |
| Projected monthly compute cost | $423.75 |
| Potential monthly savings | $78.49 |
| Potential annual savings | $941.88 |
| Potential savings percentage | 15.63% |

### Optimization Opportunities

Three running instances were identified as potential downsizing candidates.

| Instance | CPU (%) | Monthly Cost | Potential Monthly Savings |
|---|---:|---:|---:|
| db-01 | 15.00 | $183.96 | $55.19 |
| batch-01 | 5.00 | $70.08 | $21.02 |
| web-01 | 8.50 | $7.59 | $2.28 |

The simulated database instance represents the highest potential savings opportunity.

Two instances were identified as scale-up candidates:

- app-01 — 92.50% CPU utilization.
- worker-01 — 85.00% CPU utilization.

These instances would require further performance and capacity analysis before any scaling decisions could be made.

### Engineering Interpretation

Infrastructure optimization is not limited to reducing costs. It must also consider application performance, reliability, workload requirements and available capacity.

The estimated savings in this project are not guaranteed or net savings because the model excludes additional scale-up costs and other infrastructure expenses.

---

## 19. Defensive Programming

### 19.1 Division-by-Zero Protection

Savings percentage is calculated only when total monthly compute cost is positive.

```python
if total_monthly_cost > 0:
    metrics["savings_percentage"] = (
        total_monthly_savings / total_monthly_cost
    ) * 100
```

This prevents runtime exceptions when processing:

- Empty inventories.
- All-stopped inventories.
- Running instances with zero hourly cost.

### 19.2 Maximum Savings Tracking

```python
if savings > 0:
    if (
        metrics["maximum_monthly_savings"] is None
        or savings > metrics["maximum_monthly_savings"]
    ):
        metrics["maximum_monthly_savings"] = savings
        metrics["highest_savings_server"] = hostname
```

This implementation:

- Ignores zero savings.
- Safely handles initial None values.
- Preserves previously calculated maximum savings.
- Selects the first matching instance when savings are equal.

### 19.3 Per-Iteration Variable Initialization

```python
for server in servers:
    savings = 0.0

    # Process the current instance
```

Initializing savings inside the loop prevents values from being carried forward from previously processed instances.

### 19.4 Handling Unavailable Financial Values

```python
def format_currency(cost):
    """Return a formatted cost value or Not Available."""

    if cost is None:
        return "Not Available"

    return f"${cost:.2f}"
```

### 19.5 Zero vs Unavailable Values

| Scenario | Expected Display |
|---|---|
| Positive compute cost without savings | 0.00% |
| Zero total compute cost | Not Available |
| No potential monthly savings | $0.00 |
| No positive maximum savings opportunity | Not Available |
| No highest savings instance | Not Available |

This distinction prevents misleading financial reports.

---

## 20. Testing and Validation

The application was validated through functional, boundary value, edge-case, integration and regression testing.

### Regression Test Results

| Test ID | Test Scenario | Expected Result | Status |
|---|---|---|---|
| TC01 | Normal EC2 inventory | Correct optimization and financial metrics | Passed |
| TC02 | CPU utilization at 0% | Downsize Candidate | Passed |
| TC03 | CPU utilization at 19.99% | Downsize Candidate | Passed |
| TC04 | CPU utilization at 20% | Optimized | Passed |
| TC05 | CPU utilization at 79.99% | Optimized | Passed |
| TC06 | CPU utilization at 80% | Scale Up Candidate | Passed |
| TC07 | CPU utilization at 100% | Scale Up Candidate | Passed |
| TC08 | Stopped instance with high CPU | Stopped with zero cost and savings | Passed |
| TC09 | All instances stopped | Zero costs and unavailable savings metrics | Passed |
| TC10 | Empty inventory | Zero counts and no runtime exception | Passed |
| TC11 | Equal highest positive savings | First matching instance selected | Passed |
| TC12 | Positive compute cost without savings | Savings percentage 0.00% | Passed |
| TC13 | Running instance with zero hourly cost | No division-by-zero exception | Passed |
| TC14 | Downsize candidate followed by stopped instance | No savings carried forward | Passed |
| TC15 | Original inventory preservation | Input data remains unchanged | Passed |
| TC16 | Module import behavior | No unintended application execution | Passed |
| TC17 | Repeated function execution | Consistent results without accumulation | Passed |

### Test Execution Summary

| Metric | Result |
|---|---:|
| Total test cases | 17 |
| Passed | 17 |
| Failed | 0 |
| Pass percentage | 100% |

All regression tests were manually executed and validated in the local Python development environment.

Automated unit testing frameworks have not yet been introduced.

### Module Import Validation

```bash
python -c "import inventory"
python -c "import optimizer"
python -c "import report"
python -c "import main"
```

Expected behavior: no unintended output or runtime errors.

---

## 21. Defects Identified and Resolved

Several defects were identified during independent development, code review and refactoring.

| Defect ID | Description | Resolution | Status |
|---|---|---|---|
| DAY03-OPT-DEF-001 | Savings percentage unavailable when positive costs existed without savings | Validate total monthly cost instead of total savings | Resolved |
| DAY03-OPT-DEF-002 | Maximum savings incorrectly represented as zero when no opportunity existed | Initialize unavailable maximum savings to None | Resolved |
| DAY03-OPT-DEF-003 | Inconsistent scale-up recommendation spelling | Standardize recommendation strings | Resolved |
| DAY03-OPT-DEF-004 | Currency formatter could not handle None | Introduce defensive currency formatting | Resolved |
| DAY03-OPT-DEF-005 | Unavailable hostname displayed as None | Reuse hostname formatting function | Resolved |
| DAY03-OPT-DEF-006 | Savings carried forward between loop iterations | Initialize savings inside the loop | Resolved |
| DAY03-OPT-DEF-007 | Division-by-zero risk introduced during refactoring | Restore denominator validation | Resolved |

### Key Debugging Lessons

- Per-iteration variables must be initialized inside loops.
- Cumulative variables must be initialized before loops.
- Numeric values cannot be directly compared with None.
- Maximum tracking should preserve previously calculated values.
- Consistent string values are essential for conditional comparisons.
- Zero and unavailable values have different meanings.
- Regression testing is essential after refactoring.

---

## 22. Code Refactoring Improvements

The following improvements were implemented during development:

- Introduced reusable calculation functions.
- Centralized configuration constants.
- Separated inventory, business logic and presentation.
- Simplified cumulative financial calculations.
- Removed redundant savings assignments.
- Improved maximum savings tracking.
- Implemented reusable formatting functions.
- Improved variable naming and documentation.
- Corrected report column alignment.
- Removed obsolete commented-out code.
- Preserved original inventory data.
- Implemented defensive programming techniques.

---

## 23. Python Concepts Demonstrated

| Concept | Practical Implementation |
|---|---|
| Functions | Reusable optimization and cost calculations |
| Parameters | Passing CPU, hourly rates and inventory |
| Default arguments | Monthly operating hours and savings rate |
| Return values | Returning calculated costs and recommendations |
| Tuple unpacking | Receiving results and summary metrics |
| Local variables | Independent function execution |
| Constants | Centralized configuration |
| Lists | EC2 inventory and processed results |
| Dictionaries | Instance records and consolidated metrics |
| Loops | Processing EC2 infrastructure inventory |
| Conditional statements | Optimization classification |
| Modules | Separation of application responsibilities |
| Imports | Reusing functionality across modules |
| Main guard | Controlling application execution |
| Short-circuit evaluation | Safe maximum savings tracking |
| Defensive programming | Handling missing values and zero costs |
| F-strings | Financial and infrastructure report formatting |
| Data integrity | Preserving original inventory records |

---

## 24. Cloud Engineering and FinOps Use Cases

The architecture and programming concepts demonstrated in this project can be extended to:

- AWS EC2 resource inventory analysis.
- Infrastructure cost estimation.
- Resource utilization reporting.
- Cloud cost optimization.
- Infrastructure rightsizing assessments.
- Capacity planning.
- CloudWatch metrics analysis.
- AWS Compute Optimizer reporting.
- FinOps dashboards.
- Scheduled infrastructure optimization reports.
- Multi-account cloud cost analysis.

The modular architecture provides a foundation for replacing simulated inventory with actual AWS API data.

---

## 25. Known Limitations

- Uses simulated EC2 infrastructure inventory.
- Does not connect to an actual AWS account.
- Does not retrieve real-time CloudWatch metrics.
- Uses illustrative hourly compute rates.
- Uses a fixed estimate of 730 monthly operating hours.
- Uses a hypothetical 30% downsizing savings rate.
- Optimization recommendations are based only on CPU utilization.
- Does not analyze historical workload trends.
- Does not evaluate memory, network or storage utilization.
- Does not recommend specific replacement instance types.
- Does not include EBS, networking or other AWS charges.
- Does not account for additional scale-up costs.
- Does not consider Savings Plans or Reserved Instances.
- Assumes valid input data and supported instance states.
- Does not implement structured logging.
- Regression testing is currently manual.

The application is an educational simulation and should not be used as a standalone production rightsizing or financial decision-making tool.

---

## 26. Future Enhancements

- [ ] Integrate AWS Boto3.
- [ ] Retrieve EC2 instance inventory dynamically.
- [ ] Retrieve historical CloudWatch utilization metrics.
- [ ] Integrate AWS Compute Optimizer recommendations.
- [ ] Retrieve actual AWS pricing information.
- [ ] Analyze memory, network and storage utilization.
- [ ] Recommend suitable replacement instance types.
- [ ] Estimate additional scale-up costs.
- [ ] Calculate net infrastructure savings.
- [ ] Support multiple AWS regions and accounts.
- [ ] Introduce Decimal for financial calculations.
- [ ] Implement input validation and exception handling.
- [ ] Add structured logging.
- [ ] Export reports in JSON and CSV formats.
- [ ] Add automated unit testing using pytest.
- [ ] Implement GitHub Actions for continuous integration.
- [ ] Support scheduled execution using AWS Lambda and EventBridge.
- [ ] Integrate AWS Cost Explorer for cost analysis.

---

## 27. Learning Outcomes

Through this independent coding challenge, I gained practical experience in:

- Translating functional requirements into Python applications.
- Independently designing modular application architecture.
- Implementing reusable functions and configuration constants.
- Separating business logic from presentation.
- Processing simulated AWS infrastructure inventory.
- Performing infrastructure cost and savings calculations.
- Implementing defensive programming techniques.
- Identifying and resolving logical defects.
- Refactoring applications while preserving functionality.
- Performing structured regression testing.
- Applying Python programming to Cloud Engineering and FinOps scenarios.

---

## 28. Independent Development Approach

The project was completed using the following learning methodology.

```mermaid
flowchart LR
    A[Understand Requirements]
    B[Design Modules]
    C[Implement Independently]
    D[Review Code]
    E[Debug and Refactor]
    F[Regression Testing]
    G[Documentation]

    A --> B --> C --> D --> E --> F --> G
    F -->|Defects identified| E
```

The initial application was implemented independently.

AI assistance was used for requirement clarification, targeted programming guidance, code review, debugging, refactoring recommendations and regression test planning.

This approach helped strengthen independent problem-solving skills while reinforcing professional software engineering practices.

---

## 29. References

### Python

- [Python Functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
- [Python Modules](https://docs.python.org/3/tutorial/modules.html)
- [Python Main Environment](https://docs.python.org/3/library/__main__.html)
- [Python PEP 8 Style Guide](https://peps.python.org/pep-0008/)
- [Python Decimal Arithmetic](https://docs.python.org/3/library/decimal.html)

### AWS and FinOps

- [Amazon EC2 Documentation](https://docs.aws.amazon.com/ec2/)
- [Amazon EC2 Pricing](https://aws.amazon.com/ec2/pricing/)
- [Amazon CloudWatch Documentation](https://docs.aws.amazon.com/cloudwatch/)
- [AWS Compute Optimizer](https://aws.amazon.com/compute-optimizer/)
- [AWS Cost Explorer](https://aws.amazon.com/aws-cost-management/aws-cost-explorer/)
- [AWS Boto3 Documentation](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html)
- [AWS Well-Architected Cost Optimization Pillar](https://docs.aws.amazon.com/wellarchitected/latest/cost-optimization-pillar/welcome.html)
- [FinOps Foundation](https://www.finops.org/)

---

## 30. Related Projects and Learning Notes

- [Modular Infrastructure Health Checker](../README.md)
- [Day 03 — Python Functions and Modular Programming](../../../notes/day-03-python-functions-and-modular-programming.md)
- [Python for Cloud Engineers — Main Repository](../../../README.md)

---

## 31. Author

**Baji Pathan**

Cloud Engineering | Enterprise Observability | Infrastructure Automation

- [GitHub](https://github.com/bajibpathan)
- [LinkedIn](https://www.linkedin.com/in/baji-pathan-041529a6/)

---

**Learning Program:** 30-Day AI-Assisted Python for Cloud Engineers

**Day:** 03

**Project:** AWS EC2 Resource Optimization Advisor

**Development Approach:** Independent Coding Challenge

**Status:** Completed
