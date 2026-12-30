
# Day 01 — Python Fundamentals

## Learning Objectives

- Set up a Python development environment.
- Understand fundamental Python concepts.
- Use Python standard library modules.
- Generate, understand and modify AI-generated code.
- Develop and test Python programs independently.

## 1. Python Development Environment

| Component | Details |
|---|---|
| Operating System | macOS |
| Python Version | 3.14.3 |
| IDE | Visual Studio Code |
| Virtual Environment | venv |

### Virtual Environment

A virtual environment isolates project-specific Python packages and dependencies.

```bash
# Create a virtual environment
python3 -m venv .venv

# Activate the environment on macOS/Linux
source .venv/bin/activate

# Verify the Python interpreter
which python

# Deactivate the environment
deactivate
```

## 2. Modules and Imports

Modules provide reusable Python functionality.

```python
import platform
import os
from datetime import datetime
```

| Module | Purpose |
|---|---|
| platform | Retrieve system and operating system information |
| os | Interact with the underlying operating system |
| datetime | Work with dates and times |

These modules are part of the Python standard library and do not require additional package installation.

## 3. Variables and Data Types

Variables are names that refer to values. Python is dynamically typed.

```python
hostname = "web-server-01"
cpu_count = 8
cpu_utilization = 78.56
is_healthy = True
```

| Data Type | Example |
|---|---|
| str | "web-server-01" |
| int | 8 |
| float | 78.56 |
| bool | True |
| tuple | ("26.5", "arm64") |
| NoneType | None |

Use `type()` to identify the data type of a value.

### Best Practices

- Use meaningful variable names.
- Follow snake_case naming conventions.
- Store version numbers as strings.

## 4. Function Calls and Return Values

Functions provide reusable functionality.

```python
cpu_count = os.cpu_count()
print(cpu_count)
```

- Functions can accept arguments and return values.
- Returned values can be assigned to variables.
- The print() function displays information and returns None.

## 5. Tuple Indexing

Tuple indexing retrieves an element from a tuple.

```python
os_version = platform.mac_ver()[0]
```

Python indexing starts at zero.

## 6. Conditional Statements

Conditional statements allow programs to make decisions.

```python
if cpu_utilization >= 90:
    health_status = "Critical"
elif cpu_utilization >= 70:
    health_status = "Warning"
else:
    health_status = "Healthy"
```

### Comparison Operators

| Operator | Description |
|---|---|
| > | Greater than |
| >= | Greater than or equal to |
| < | Less than |
| <= | Less than or equal to |
| == | Equal to |
| != | Not equal to |

### Key Takeaways

- Use = for assignment.
- Use == for equality comparison.
- Use four spaces for indentation.
- Use else to provide fallback behavior when appropriate.
- Conditions are evaluated sequentially.

## 7. Strings and F-strings

F-strings provide a readable way to format output.

```python
print(f"Hostname: {hostname}")
print(f"CPU Utilization: {cpu_utilization:.2f}%")
print(f"{'Hostname':<15}: {hostname}")
print("=" * 50)
```

| Syntax | Purpose |
|---|---|
| .2f | Display two decimal places |
| <15 | Left-align within 15 characters |
| >15 | Right-align within 15 characters |
| ^15 | Center-align within 15 characters |
| * | Repeat a string |

## 8. System Information Collection

| Function | Purpose |
|---|---|
| platform.node() | Hostname |
| platform.system() | Operating system name |
| platform.version() | Detailed system version |
| platform.release() | System release |
| platform.mac_ver()[0] | macOS product version |
| platform.machine() | Machine architecture |
| os.cpu_count() | Logical CPU count |
| platform.python_version() | Python version |
| datetime.now() | Current local date and time |

## 9. Testing and Defensive Programming

A program executing successfully does not necessarily mean its logic is correct.

### Boundary Value Testing

| CPU Utilization | Expected Status |
|---|---|
| 69.99% | Healthy |
| 70.00% | Warning |
| 70.01% | Warning |
| 89.99% | Warning |
| 90.00% | Critical |
| 90.01% | Critical |

### Engineering Best Practices

- Validate results against requirements.
- Test boundary conditions.
- Provide fallback behavior.
- Avoid unnecessary dependencies.
- Refactor code to improve readability.
- Test platform-specific functionality on supported operating systems.

## 10. Hands-on Activities

- System Information Collector
- Application Health Status Checker

## 11. AI-Assisted Learning Methodology

1. Define requirements.
2. Generate code using AI.
3. Execute the code.
4. Understand the implementation.
5. Modify the code independently.
6. Test and troubleshoot.
7. Document the solution.

## 12. Key Learnings

- Understood and modified AI-generated Python code.
- Developed a Python program independently.
- Identified and corrected boundary condition defects.
- Applied Python fundamentals to Cloud Engineering and SRE use cases.

## References

- [Python Official Tutorial](https://docs.python.org/3/tutorial/)
- [Python Virtual Environments](https://docs.python.org/3/library/venv.html)
- [Python Platform Module](https://docs.python.org/3/library/platform.html)
- [Python OS Module](https://docs.python.org/3/library/os.html)
- [Python Datetime Module](https://docs.python.org/3/library/datetime.html)
- [Python PEP 8 Style Guide](https://peps.python.org/pep-0008/)
