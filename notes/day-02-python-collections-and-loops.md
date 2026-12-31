# Day 02 — Python Collections and Loops

## Learning Objectives

- Understand Python lists, tuples and dictionaries.
- Work with nested data structures.
- Understand for and while loops.
- Use break and continue statements.
- Process simulated infrastructure inventory.
- Calculate and aggregate infrastructure metrics.
- Implement defensive programming techniques.
- Understand refactoring and regression testing.

---

## 1. Lists

A list is an ordered, mutable collection of elements that
allows duplicate values.

### Example

```python
ec2_instances = ["web-01", "web-02", "app-01", "db-01"]

print(ec2_instances[0])
print(ec2_instances[-1])
print(len(ec2_instances))
```

### Common List Operations

| Operation | Description |
|---|---|
| append() | Add an element to the end |
| insert() | Insert an element at a specific index |
| remove() | Remove an element by value |
| pop() | Remove and return an element |
| sort() | Sort the list in place |
| count() | Count occurrences of a value |
| len() | Return the number of elements |
| in | Check whether an element exists |

### Cloud Engineering Use Cases

- Store EC2 instance IDs.
- Maintain server inventories.
- Store application log entries.
- Process AWS resource collections.
- Maintain a list of unhealthy servers.

---

## 2. Tuples

A tuple is an ordered, immutable collection of elements
that allows duplicate values.

Once a tuple is created, its elements cannot be reassigned,
added or removed.

```python
environments = ("Development", "Testing", "Production")

print(environments[0])
print(len(environments))
```

### Cloud Engineering Use Cases

- Define supported environments.
- Store fixed configuration values.
- Maintain predefined deployment options.
- Define supported AWS Regions.

---

## 3. Dictionaries

A dictionary is a mutable collection of key-value pairs.

Each key must be unique. Values can contain different
data types, including other collections.

```python
ec2_instance = {
    "instance_id": "i-0123456789abcdef0",
    "instance_type": "t3.micro",
    "region": "ca-central-1",
    "state": "running",
    "cpu_utilization": 45.50,
}
```

### Accessing Dictionary Values

```python
print(ec2_instance["instance_id"])

print(
    ec2_instance.get("memory_utilization", "Not Available")
)
```

The get() method allows a default value to be returned
when a key does not exist, avoiding a KeyError.

### Common Dictionary Operations

| Operation | Description |
|---|---|
| dictionary[key] | Access a value |
| get() | Retrieve a value with an optional default |
| keys() | Return dictionary keys |
| values() | Return dictionary values |
| items() | Return key-value pairs |
| update() | Add or update key-value pairs |
| pop() | Remove a key and return its value |
| in | Check whether a key exists |

### Adding and Updating Values

```python
ec2_instance["environment"] = "Production"
ec2_instance["instance_type"] = "t3.small"
ec2_instance["cpu_utilization"] = 82.75
```

### Cloud Engineering Use Cases

- Represent AWS resource metadata.
- Process JSON API responses.
- Manage infrastructure configuration.
- Store application performance metrics.
- Process AWS SDK (Boto3) responses.

---

## 4. Lists of Dictionaries

A list of dictionaries combines multiple structured
records into a single collection.

```python
servers = [
    {
        "hostname": "web-01",
        "cpu_utilization": 45.50,
        "state": "running",
    },
    {
        "hostname": "app-01",
        "cpu_utilization": 92.80,
        "state": "running",
    },
]

print(servers[0]["hostname"])
```

This data structure is particularly useful for
representing infrastructure inventories.

### Cloud Engineering Use Cases

- EC2 instance inventories.
- CloudWatch metric records.
- Security findings.
- Application health reports.
- Infrastructure cost reports.

---

## 5. For Loops

A for loop iterates over the elements of an iterable,
such as a list, tuple or dictionary.

```python
for server in servers:
    print(server["hostname"])
```

### Iterating Over Dictionary Key-Value Pairs

```python
for key, value in ec2_instance.items():
    print(f"{key}: {value}")
```

### Using range()

```python
for attempt in range(1, 4):
    print(f"Attempt: {attempt}")
```

The stopping value of range() is excluded.

### Cloud Engineering Use Cases

- Evaluate multiple server health metrics.
- Process AWS resource inventories.
- Generate infrastructure reports.
- Analyze application logs.
- Perform repetitive automation tasks.

---

## 6. While Loops

A while loop executes repeatedly as long as its
condition evaluates to True.

```python
attempt = 1

while attempt <= 3:
    print(f"Attempt: {attempt}")
    attempt += 1
```

The loop condition must eventually become False
to prevent an infinite loop.

### Cloud Engineering Use Cases

- Poll infrastructure deployment status.
- Implement retry mechanisms.
- Monitor resource availability.
- Wait for application readiness.

---

## 7. Loop Control Statements

### break

Terminates the current loop immediately.

```python
for server in servers:
    if server["cpu_utilization"] >= 90:
        print(server["hostname"])
        break
```

### continue

Skips the remaining statements in the current
iteration and proceeds to the next iteration.

```python
for server in servers:
    if server["state"] == "stopped":
        continue

    print(server["hostname"])
```

---

## 8. Counters and Accumulators

Counters track the number of matching records.

Accumulators calculate the sum of numeric values.

```python
running_count = 0
total_cpu = 0.0

for server in servers:
    if server["state"] == "running":
        running_count += 1
        total_cpu += server["cpu_utilization"]
```

### Cloud Engineering Use Cases

- Count running and stopped instances.
- Count healthy and unhealthy servers.
- Calculate total infrastructure costs.
- Aggregate application performance metrics.

---

## 9. Conditional Classification

Conditions can classify infrastructure resources
based on predefined thresholds.

```python
WARNING_THRESHOLD = 70
CRITICAL_THRESHOLD = 90

cpu_utilization = 78.50

if cpu_utilization >= CRITICAL_THRESHOLD:
    health_status = "Critical"
elif cpu_utilization >= WARNING_THRESHOLD:
    health_status = "Warning"
else:
    health_status = "Healthy"
```

### Health Classification

| CPU Utilization | Health Status |
|---|---|
| Below 70% | Healthy |
| 70% to below 90% | Warning |
| 90% and above | Critical |

Stopped instances are classified separately.

These thresholds are illustrative and are not
universal production monitoring standards.

---

## 10. Tracking Maximum Values

Maximum values and their associated resource names
can be tracked during a single iteration.

```python
maximum_cost = 0.0
most_expensive_instance = None

for instance in ec2_instances:
    if instance["state"] == "running":
        monthly_cost = instance["hourly_cost"] * 730

        if (
            most_expensive_instance is None
            or monthly_cost > maximum_cost
        ):
            maximum_cost = monthly_cost
            most_expensive_instance = instance["hostname"]
```

### Key Learning Points

- Initialize the resource name with None.
- Capture the first eligible resource.
- Handle valid zero-cost resources.
- Exclude stopped instances from the calculation.
- Retain the first matching resource when values are equal.
- Avoid unnecessary additional loops.

---

## 11. Constants

Constants represent configuration values that are
not intended to change during program execution.

Python uses uppercase names by convention.

```python
MONTHLY_HOURS = 730
MONTHS_PER_YEAR = 12
MEDIUM_COST_THRESHOLD = 25
HIGH_COST_THRESHOLD = 100
REPORT_WIDTH = 90
```

Python does not enforce constant immutability.

### Benefits

- Avoid hardcoded values throughout the program.
- Improve code readability.
- Centralize configuration.
- Simplify future modifications.

---

## 12. Defensive Programming

Defensive programming anticipates potential errors
and handles exceptional input scenarios appropriately.

### Preventing Division by Zero

```python
if running_count > 0:
    average_cpu = total_cpu / running_count
    average_cpu_display = f"{average_cpu:.2f}%"
else:
    average_cpu_display = "Not Available"
```

### Zero vs. Not Available

A zero value and an unavailable metric have
different meanings.

| Scenario | Expected Value |
|---|---|
| No running instances — total compute cost | $0.00 |
| No running instances — average cost | Not Available |
| No running instances — maximum cost | Not Available |
| Running instance with zero cost | $0.00 |

This distinction is important when developing
monitoring dashboards and infrastructure reports.

---

## 13. Formatted Output

F-strings provide a readable way to format
variables and expressions.

```python
hostname = "web-01"
cpu_utilization = 78.56789

print(f"{hostname:<15} {cpu_utilization:.2f}%")
```

### Common Formatting Options

| Format | Description |
|---|---|
| :<15 | Left-align within 15 characters |
| :>15 | Right-align within 15 characters |
| :.2f | Display two decimal places |
| :,.2f | Display thousands separators and two decimals |

Adjacent f-strings inside parentheses are
automatically concatenated.

```python
print(
    f"{'Hostname':<15} "
    f"{'CPU (%)':<15} "
    f"{'State'}"
)
```

---

## 14. Refactoring

Refactoring improves the internal structure of
existing code without changing its expected behavior.

### Refactoring Techniques Practiced

- Introduced configuration constants.
- Simplified variable names.
- Removed redundant variable initialization.
- Reduced repetitive dictionary access.
- Simplified conditional expressions.
- Reduced unnecessary iterations.
- Separated metric calculations from display formatting.
- Improved comments and report formatting.

### Benefits

- Improved readability.
- Reduced code duplication.
- Improved maintainability.
- Simplified troubleshooting.

---

## 15. Regression Testing

Regression testing verifies that existing
functionality continues to work after code changes.

### Testing Scenarios Practiced

- Normal infrastructure inventory.
- Threshold boundary values.
- Stopped instances.
- Empty infrastructure inventory.
- All instances stopped.
- Zero-cost running instances.
- Equal maximum cost values.

### Key Learning

Even code quality improvements can introduce
functional regressions.

Always execute regression tests after refactoring.

---

## 16. Hands-on Projects

### Project 1 — Multi-Server Health Checker

Developed a Python program that evaluates simulated
server health using CPU utilization and instance state.

#### Features

- Process multiple server records.
- Classify server health.
- Count running and stopped servers.
- Calculate average CPU utilization.
- Identify maximum CPU utilization.
- Handle empty inventories.
- Generate a formatted infrastructure health report.

#### Validation

- Regression test cases: 10
- Passed: 10
- Failed: 0

### Project 2 — AWS EC2 Cost Estimator

Independently developed a Python program that estimates
monthly and annual EC2 compute costs.

#### Features

- Process simulated EC2 inventory.
- Calculate monthly compute costs.
- Classify instances by cost.
- Calculate total and average monthly costs.
- Identify the most expensive running instance.
- Estimate annual compute costs.
- Handle empty inventories and zero-cost instances.
- Generate a formatted infrastructure cost report.

#### Validation

- Regression test cases: 10
- Passed: 10
- Failed: 0

### Project Files

- [Multi-Server Health Checker](../projects/02-multi-server-health-checker/server_health.py)
- [AWS EC2 Cost Estimator](../projects/02-multi-server-health-checker/ec2_cost_estimator.py)
- [Project Documentation](../projects/02-multi-server-health-checker/README.md)

---

## 17. Lessons Learned

- Python collections are fundamental to infrastructure
  automation.
- Lists of dictionaries are useful for representing
  cloud resource inventories.
- Indentation determines Python execution flow.
- Boundary conditions must be tested carefully.
- Stopped resources must be excluded from metrics
  that apply only to running resources.
- Zero is not the same as an unavailable metric.
- Calculations should retain precision until display.
- Maximum values and resource names can be tracked
  during a single iteration.
- Refactoring requires regression testing.
- AI-generated code should always be reviewed,
  understood, modified and tested.

---

## 18. Production Considerations

The projects developed today use simulated data
and assume valid input values.

Future production-oriented enhancements may include:

- Input validation.
- Exception handling.
- Reusable functions.
- Structured logging.
- Automated unit testing.
- External configuration files.
- AWS SDK (Boto3) integration.
- CloudWatch metrics integration.
- AWS Pricing API integration.
- Decimal arithmetic for financial calculations.

The EC2 cost estimator uses illustrative hourly
rates and excludes storage, networking, taxes
and other AWS service charges.

---

## 19. References

- [Python Data Structures](https://docs.python.org/3/tutorial/datastructures.html)
- [Python Control Flow](https://docs.python.org/3/tutorial/controlflow.html)
- [Python Built-in Types](https://docs.python.org/3/library/stdtypes.html)
- [Python Input and Output](https://docs.python.org/3/tutorial/inputoutput.html)
- [PEP 8 — Python Style Guide](https://peps.python.org/pep-0008/)
- [AWS SDK for Python — Boto3](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html)
- [Amazon EC2 Pricing](https://aws.amazon.com/ec2/pricing/)

---

## Day 02 Summary

| Category | Status |
|---|---|
| Python lists | Completed |
| Python tuples | Completed |
| Python dictionaries | Completed |
| Nested collections | Completed |
| For and while loops | Completed |
| Loop control statements | Completed |
| Multi-Server Health Checker | Completed |
| Independent coding challenge | Completed |
| Code refactoring | Completed |
| Regression testing | Completed |

**Learning approach:** Learn → Build → Understand →
Modify → Debug → Refactor → Test → Document