
# Day 03 — Python Functions and Modular Programming

## 1. Learning Objectives

- Understand Python functions and their benefits.
- Understand parameters, arguments and return values.
- Work with positional, keyword and default arguments.
- Return multiple values from functions.
- Understand local and global variable scope.
- Organize Python applications into reusable modules.
- Understand the Python main guard.
- Implement separation of concerns.
- Apply defensive programming techniques.
- Develop, debug, refactor and test modular applications.

---

## 2. Python Functions

A function is a reusable block of code designed to perform a specific task.

Functions help improve:

- Code reusability
- Readability
- Maintainability
- Testability
- Modularity
- Separation of responsibilities

### Function Syntax

```python
def function_name():
    """Describe the purpose of the function."""
    # Function implementation
```

### Example

```python
def display_report_header():
    """Display the report header."""
    print("=" * 50)
    print("AWS INFRASTRUCTURE REPORT")
    print("=" * 50)


display_report_header()
```

The `def` keyword defines a function. The function executes when it is called.

---

## 3. Parameters and Arguments

A parameter is a variable defined in a function declaration.

An argument is the actual value supplied when calling the function.

```python
def display_instance_details(hostname, instance_type):
    print(f"Hostname: {hostname}")
    print(f"Instance Type: {instance_type}")


display_instance_details("web-01", "t3.micro")
```

In this example:

- Parameters: `hostname`, `instance_type`
- Arguments: `"web-01"`, `"t3.micro"`

---

## 4. Types of Arguments

### Positional Arguments

Arguments are assigned to parameters according to their position.

```python
display_instance_details("web-01", "t3.micro")
```

### Keyword Arguments

Arguments are explicitly assigned using parameter names.

```python
display_instance_details(
    instance_type="t3.micro",
    hostname="web-01"
)
```

Keyword arguments improve readability and reduce dependency on argument order.

### Default Arguments

Default values are used when an argument is not explicitly provided.

```python
def calculate_monthly_cost(hourly_cost, monthly_hours=730):
    return hourly_cost * monthly_hours


print(calculate_monthly_cost(0.10))
print(calculate_monthly_cost(0.10, 500))
```

Output:

```text
73.0
50.0
```

Required parameters must appear before parameters with default values.

---

## 5. Return Values

The `return` statement sends a value back to the calling code.

```python
def calculate_annual_cost(monthly_cost):
    return monthly_cost * 12


annual_cost = calculate_annual_cost(100)

print(annual_cost)
```

Output:

```text
1200
```

### Difference Between print() and return

| print() | return |
|---|---|
| Displays information | Sends a value to the caller |
| Primarily used for output | Used for data processing |
| Does not return the displayed value | Allows further calculations |
| Returns None | Returns the specified value |

A function without an explicit return value returns `None`.

### Engineering Best Practice

Business logic functions should generally return calculated values instead of printing them.

Formatting and displaying results should be handled separately.

---

## 6. Returning Multiple Values

Python functions can return multiple values using a tuple.

```python
def calculate_ec2_cost(hourly_cost, monthly_hours=730):
    monthly_cost = hourly_cost * monthly_hours
    annual_cost = monthly_cost * 12

    return monthly_cost, annual_cost


monthly, annual = calculate_ec2_cost(0.10)
```

This is called tuple unpacking.

### Returning Structured Results

Functions can also return dictionaries and lists.

```python
def calculate_metrics():
    results = []

    metrics = {
        "total_servers": 0,
        "running_servers": 0
    }

    return results, metrics


results, metrics = calculate_metrics()
```

This approach is useful when processing infrastructure inventories and AWS API responses.

---

## 7. Argument Unpacking

The `*` operator can unpack a sequence into positional arguments.

```python
def display_statistics(count, average, maximum, minimum):
    print(count, average, maximum, minimum)


statistics = (4, 70, 95, 45)

display_statistics(*statistics)
```

The number of unpacked values must match the function's expected arguments.

Attempting to unpack `None` raises a `TypeError`.

---

## 8. Early Return

An early return allows a function to exit before executing unnecessary logic.

```python
def evaluate_health(cpu_utilization, state="running"):
    if state == "stopped":
        return "Stopped"

    if cpu_utilization >= 90:
        return "Critical"
    elif cpu_utilization >= 70:
        return "Warning"
    else:
        return "Healthy"
```

The stopped state takes precedence over CPU-based health classification.

Early returns can simplify conditional logic and improve readability.

---

## 9. Variable Scope

Variable scope determines where a variable can be accessed.

### Local Variables

Variables created inside a function are generally accessible only within that function.

```python
def calculate_cost():
    monthly_cost = 100
    return monthly_cost
```

### Global Variables

Variables defined at the module level can be accessed within that module.

```python
MONTHLY_HOURS = 730


def calculate_monthly_cost(hourly_cost):
    return hourly_cost * MONTHLY_HOURS
```

### Variable Shadowing

A local variable with the same name as a global variable can hide the global variable within the function.

### Engineering Best Practices

- Prefer local variables.
- Pass required data through function parameters.
- Return calculated results.
- Avoid unnecessary modification of global variables.
- Use module-level constants for configuration values.

---

## 10. Python Constants

Constants represent configuration values that should not normally change during execution.

Python uses uppercase naming conventions for constants.

```python
WARNING_THRESHOLD = 70
CRITICAL_THRESHOLD = 90

OPTIMIZED_THRESHOLD = 20
SCALE_UP_THRESHOLD = 80

MONTHLY_HOURS = 730
MONTHS_PER_YEAR = 12
SAVINGS_RATE = 0.30
```

Python does not enforce constant immutability. Uppercase naming communicates the intended usage.

### Benefits

- Avoids magic numbers.
- Centralizes configuration.
- Improves readability.
- Simplifies maintenance.
- Reduces inconsistent configuration values.

---

## 11. Python Modules

A Python module is a Python file containing reusable functions, variables or other definitions.

Instead of placing all application logic in one file, responsibilities can be distributed across multiple modules.

### Example

`cost_utils.py`

```python
MONTHLY_HOURS = 730


def calculate_monthly_cost(hourly_cost):
    return hourly_cost * MONTHLY_HOURS
```

`main.py`

```python
import cost_utils

monthly_cost = cost_utils.calculate_monthly_cost(0.10)

print(monthly_cost)
```

### Import Styles

```python
import cost_utils
```

```python
from cost_utils import calculate_monthly_cost
```

```python
import cost_utils as costs
```

Explicit imports are preferred over wildcard imports because they make dependencies easier to understand.

---

## 12. Python Main Guard

The main guard controls whether application entry-point logic executes.

```python
def main():
    print("Application started")


if __name__ == "__main__":
    main()
```

### Direct Execution

```bash
python main.py
```

Python assigns `__main__` to the module's `__name__` variable.

The `main()` function executes.

### Module Import

```bash
python -c "import main"
```

Python assigns the module name to `__name__`.

The guarded `main()` function does not execute.

### Benefits

- Prevents unintended application execution during imports.
- Supports reusable modules.
- Makes unit testing easier.
- Separates application entry points from reusable logic.

---

## 13. Modular Application Architecture

Both Day 3 applications follow a modular architecture.

```mermaid
flowchart TD
    A[main.py - Application Entry Point]
    B[inventory.py - Data Collection]
    C[Business Logic Module]
    D[report.py - Presentation]
    E[Console Report]

    A -->|Load inventory| B
    B -->|Inventory data| A
    A -->|Analyze inventory| C
    C -->|Results and metrics| A
    A -->|Generate report| D
    D --> E
```

### Module Responsibilities

| Module | Responsibility |
|---|---|
| main.py | Application orchestration |
| inventory.py | Infrastructure inventory |
| health.py | Health evaluation and statistics |
| optimizer.py | Resource optimization and cost analysis |
| report.py | Output formatting and presentation |

Each application has its own inventory, business logic and reporting modules.

---

## 14. Separation of Concerns

Separation of concerns is a software design principle in which each component has a clearly defined responsibility.

For example:

- Inventory modules collect or provide data.
- Business logic modules process data.
- Reporting modules format and display results.
- Main modules coordinate application execution.

### Benefits

- Individual components can be tested independently.
- Changes to reporting do not require changes to business logic.
- Simulated inventory can later be replaced with AWS API data.
- Functions can be reused in other applications.
- Troubleshooting becomes easier.

---

## 15. Defensive Programming

Defensive programming involves anticipating edge cases and preventing unexpected application failures.

### Division-by-Zero Protection

```python
if total_monthly_cost > 0:
    savings_percentage = (
        total_monthly_savings / total_monthly_cost
    ) * 100
```

This prevents division-by-zero errors when processing empty inventories or zero-cost instances.

### Handling Empty Collections

```python
def calculate_cpu_statistics(cpu_values):
    if not cpu_values:
        return 0, None, None, None

    return (
        len(cpu_values),
        sum(cpu_values) / len(cpu_values),
        max(cpu_values),
        min(cpu_values)
    )
```

### Handling Missing Values

```python
def format_currency(cost):
    if cost is None:
        return "Not Available"

    return f"${cost:.2f}"
```

---

## 16. Understanding None vs Zero

`None` represents the absence of a value.

Zero represents a valid numeric value.

| Scenario | Expected Value |
|---|---|
| Running server with 0% CPU | 0.00% |
| No running servers | Not Available |
| Positive compute cost with no savings | 0.00% savings |
| Zero total compute cost | Savings percentage Not Available |
| No positive savings opportunity | Maximum savings Not Available |
| No monthly savings | $0.00 total savings |

### Important Learning

Avoid treating zero and None as interchangeable.

A valid zero measurement should not be incorrectly reported as unavailable.

---

## 17. Tracking Maximum and Minimum Values

Maximum and minimum values can be tracked while processing an inventory.

### Maximum Savings Tracking

```python
maximum_monthly_savings = None
highest_savings_server = None

for server in servers:
    savings = server["savings"]

    if savings > 0:
        if (
            maximum_monthly_savings is None
            or savings > maximum_monthly_savings
        ):
            maximum_monthly_savings = savings
            highest_savings_server = server["hostname"]
```

### Key Principles

- Initialize tracking variables before the loop.
- Update only when a better candidate is found.
- Preserve previously calculated maximum values.
- Do not compare numeric values directly with None.
- Use strict comparison to preserve the first matching candidate when values are equal.
- Ignore zero savings when tracking positive savings opportunities.

Python's short-circuit evaluation prevents the numeric comparison when the first condition is already true.

---

## 18. Per-Iteration vs Cumulative Variables

Variables must be initialized according to their purpose.

### Cumulative Variables

Initialized outside the loop.

```python
total_monthly_cost = 0.0
total_monthly_savings = 0.0
```

These variables accumulate values across multiple iterations.

### Per-Iteration Variables

Initialized inside the loop.

```python
for server in servers:
    savings = 0.0

    # Process the current server
```

### Practical Defect Encountered

During refactoring, the savings variable was initialized outside the loop.

This caused savings from a running instance to be carried forward to a stopped instance.

Moving initialization inside the loop resolved the defect.

---

## 19. Data Integrity and Input Preservation

Business logic should avoid unnecessary modification of the original inventory.

Instead, create new result records.

```python
results = []

for server in servers:
    results.append({
        "hostname": server["hostname"],
        "cpu": server["cpu"],
        "recommendation": evaluate_optimization(server["cpu"])
    })
```

### Benefits

- Preserves the original input.
- Supports repeated application execution.
- Reduces unintended side effects.
- Improves testability.
- Separates raw data from processed results.

---

## 20. Financial Calculation Best Practices

The EC2 Resource Optimization Advisor uses the following calculations.

### Monthly Compute Cost

```python
monthly_cost = hourly_cost * MONTHLY_HOURS
```

### Potential Monthly Savings

```python
monthly_savings = monthly_cost * SAVINGS_RATE
```

### Potential Annual Savings

```python
annual_savings = total_monthly_savings * MONTHS_PER_YEAR
```

### Projected Monthly Cost

```python
projected_monthly_cost = (
    total_monthly_cost - total_monthly_savings
)
```

### Savings Percentage

```python
if total_monthly_cost > 0:
    savings_percentage = (
        total_monthly_savings / total_monthly_cost
    ) * 100
```

### Engineering Considerations

- Preserve calculation precision during processing.
- Round values only when displaying results.
- Clearly identify the currency.
- Handle zero-cost scenarios.
- Distinguish estimated savings from actual savings.
- Consider decimal arithmetic for production financial applications.

The project uses simulated USD compute rates, 730 monthly hours and a hypothetical 30% downsizing savings rate.

---

## 21. Debugging Lessons

Several practical defects were identified and resolved during today's exercises.

| Defect | Resolution |
|---|---|
| Function unexpectedly returned None | Inspected the return value and redefined the function |
| Trailing comma created a tuple | Removed the unintended comma |
| Incorrect threshold boundary | Corrected conditional comparisons |
| Missing hostname displayed as None | Implemented reusable hostname formatting |
| Incorrect savings percentage | Used total monthly cost as the denominator condition |
| Maximum savings reset incorrectly | Preserved maximum values between iterations |
| Numeric comparison with None | Added a None check before comparison |
| Savings carried forward between instances | Initialized savings inside the loop |
| Recommendation string mismatch | Corrected inconsistent string values |
| Division-by-zero exception risk | Added denominator validation |
| Currency formatting of None | Added defensive formatting |

### Trailing Comma Example

Incorrect:

```python
cpu_usage = server["cpu"],
```

The trailing comma creates a single-element tuple.

Correct:

```python
cpu_usage = server["cpu"]
```

### Debugging with type()

```python
print(type(cpu_usage))
print(cpu_usage)
```

Inspecting data types helps identify unexpected runtime behavior.

---

## 22. Code Refactoring

Refactoring improves the internal structure of code without intentionally changing its external behavior.

Refactoring performed during Day 3 included:

- Extracting reusable functions.
- Introducing configuration constants.
- Separating business logic from presentation.
- Removing redundant assignments.
- Improving variable and function names.
- Simplifying conditional calculations.
- Removing obsolete commented code.
- Improving report formatting.
- Consolidating maximum and minimum tracking logic.

### Key Learning

Refactoring can introduce regression defects even when the original application was functioning correctly.

Regression testing is therefore essential after code changes.

---

## 23. Testing and Validation

Testing performed during Day 3 included:

- Functional testing
- Boundary value testing
- Edge-case testing
- Regression testing
- Module integration testing
- Import behavior testing
- Input preservation testing
- Repeated execution testing

### Example Boundary Values

| CPU Utilization | Optimization Recommendation |
|---|---|
| 0% | Downsize Candidate |
| 19.99% | Downsize Candidate |
| 20% | Optimized |
| 79.99% | Optimized |
| 80% | Scale Up Candidate |
| 100% | Scale Up Candidate |

Stopped instances override CPU-based recommendations.

### Module Import Validation

```bash
python -c "import inventory"
python -c "import optimizer"
python -c "import report"
python -c "import main"
```

Expected behavior: no unintended output or errors.

---

## 24. Practical Projects Completed

### Project 1 — Modular Infrastructure Health Checker

A modular Python application that analyzes simulated infrastructure health.

Features:

- CPU-based health classification
- Running and stopped instance tracking
- Average, maximum and minimum CPU utilization
- Highest and lowest CPU server identification
- Infrastructure health percentage
- Defensive handling of empty inventories
- Reusable reporting functions

### Project 2 — AWS EC2 Resource Optimization Advisor

An independently developed modular application that identifies simulated EC2 resource optimization opportunities.

Features:

- CPU-based optimization recommendations
- Monthly compute cost estimation
- Potential monthly and annual savings
- Projected monthly compute cost
- Savings percentage calculation
- Highest savings instance identification
- Zero-cost and empty inventory handling
- Input data preservation

---

## 25. Cloud Engineering and SRE Use Cases

The concepts learned today can be applied to:

| Use Case | Application |
|---|---|
| AWS resource inventory | Collect and process EC2 metadata |
| Cloud cost optimization | Estimate potential infrastructure savings |
| Infrastructure monitoring | Evaluate server health |
| CloudWatch automation | Process monitoring metrics |
| Incident management | Analyze infrastructure conditions |
| Compliance automation | Evaluate configuration requirements |
| Capacity planning | Identify potential scaling requirements |
| FinOps reporting | Generate infrastructure cost reports |
| AWS SDK integration | Separate API collection from processing |

---

## 26. Production Considerations

The applications developed today are educational simulations.

They do not connect to actual AWS accounts or retrieve live infrastructure metrics.

Production implementations would require:

- AWS SDK integration using Boto3.
- Appropriate IAM permissions.
- CloudWatch historical metrics.
- Memory, network and storage utilization analysis.
- Actual AWS pricing information.
- AWS Compute Optimizer recommendations.
- Input validation and exception handling.
- Structured logging.
- Automated unit and integration testing.
- Financial calculation precision.

CPU utilization alone is insufficient for production rightsizing decisions.

The simulated health percentage is not an availability metric or an SLO measurement.

Potential savings exclude storage, networking and additional scale-up costs.

---

## 27. Learning Outcomes

By the end of Day 3, I was able to:

- Design reusable Python functions.
- Use parameters, default arguments and return values.
- Return and unpack multiple values.
- Understand local and global variable scope.
- Organize applications into multiple modules.
- Implement application entry points using the main guard.
- Separate data collection, business logic and reporting.
- Implement defensive programming techniques.
- Identify and resolve logical defects.
- Refactor applications while preserving functionality.
- Independently develop a modular Cloud Engineering application.
- Perform functional and regression testing.

---

## 28. Day 3 Completion Summary

| Activity | Result |
|---|---|
| Python functions and modular programming | Completed |
| Practical function exercises | Completed |
| Modular programming exercises | Completed |
| Modular Infrastructure Health Checker | Completed |
| AWS EC2 Resource Optimization Advisor | Completed |
| Infrastructure Health Checker regression tests | 17/17 passed |
| EC2 Optimization Advisor regression tests | 17/17 passed |
| Total project regression tests | 34/34 passed |
| Independent coding challenge | Completed |

Regression tests were manually executed and validated in the local Python development environment.

---

## 29. Project References

- [Modular Infrastructure Health Checker](../projects/03-modular-infrastructure-health-checker/)
- [AWS EC2 Resource Optimization Advisor](../projects/03-modular-infrastructure-health-checker/ec2-optimization-advisor/)

---

## 30. Official References

- [Python — Defining Functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)
- [Python — More on Defining Functions](https://docs.python.org/3/tutorial/controlflow.html#more-on-defining-functions)
- [Python — Modules](https://docs.python.org/3/tutorial/modules.html)
- [Python — Data Structures](https://docs.python.org/3/tutorial/datastructures.html)
- [Python — Main Environment](https://docs.python.org/3/library/__main__.html)
- [Python — PEP 8 Style Guide](https://peps.python.org/pep-0008/)
- [Python — Decimal Arithmetic](https://docs.python.org/3/library/decimal.html)
- [AWS — Amazon EC2 Pricing](https://aws.amazon.com/ec2/pricing/)
- [AWS — Compute Optimizer](https://aws.amazon.com/compute-optimizer/)
- [AWS — Boto3 Documentation](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html)

---

**Learning Program:** 30-Day AI-Assisted Python for Cloud Engineers

**Day:** 03

**Topic:** Python Functions and Modular Programming

**Author:** Baji Pathan
