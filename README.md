# Python for Cloud Engineers

![Python](https://img.shields.io/badge/Python-3.14-blue?logo=python&logoColor=white)
![AWS](https://img.shields.io/badge/Cloud-AWS-FF9900?logo=amazonwebservices&logoColor=white)
![Automation](https://img.shields.io/badge/Focus-Infrastructure%20Automation-orange)
![SRE](https://img.shields.io/badge/Focus-SRE-green)
![Learning](https://img.shields.io/badge/Learning-Hands--On-blueviolet)
![Status](https://img.shields.io/badge/Status-In%20Progress-yellow)
![Progress](https://img.shields.io/badge/Progress-2%2F30%20Days-blue)
![Last Commit](https://img.shields.io/github/last-commit/bajibpathan/python-for-cloud-engineers)
![Repo Size](https://img.shields.io/github/repo-size/bajibpathan/python-for-cloud-engineers)

## About

This repository documents my hands-on Python learning journey, focusing on practical applications in Cloud Engineering, Infrastructure Automation, Observability and Site Reliability Engineering (SRE).

With a professional background in Performance Engineering and Enterprise Observability, my objective is to strengthen my Python programming skills and apply them to real-world cloud infrastructure and operational challenges.

Rather than focusing solely on theoretical concepts, this journey emphasizes building practical projects, understanding implementations, troubleshooting issues and developing automation solutions independently.

## Learning Objectives

- Develop a strong foundation in Python programming.
- Automate repetitive infrastructure and operational tasks.
- Build system monitoring and health-checking utilities.
- Analyze application logs and performance metrics.
- Interact with AWS services programmatically using Boto3.
- Develop reusable and maintainable automation solutions.
- Apply software engineering and testing best practices.
- Leverage AI-assisted development while strengthening independent problem-solving skills.
- Explore AI-powered infrastructure and operational automation.

## Learning Roadmap

| Phase | Focus Area | Target Project | Status |
|---|---|---|---|
| Week 1 | Python Fundamentals | Server Health Checker | In Progress |
| Week 2 | Python Automation | Application Log Analyzer | Planned |
| Week 3 | Cloud and SRE Automation | AWS Resource Inventory Reporter | Planned |
| Week 4 | AI-Powered Automation | Incident Analyzer | Planned |

The roadmap follows a progressive, project-based learning approach. Each phase builds upon the concepts and practical skills developed in previous phases.

## Learning Progress

| Metric | Achievement |
|---|---:|
| Learning Duration | 30 Days |
| Learning Days Completed | 2/30 |
| Overall Progress | 6.7% |
| Project Modules Completed | 2 |
| Python Applications Developed | 4 |
| Independent Coding Challenges Completed | 2 |
| Day 02 Regression Tests Passed | 20/20 |
| Concept Notes Completed | 2 |

## Current Learning Sprint

### Week 1 — Python Fundamentals

| Day | Topic | Status |
|---|---|---|
| Day 01 | Python Fundamentals | Completed |
| Day 02 | Python Collections and Loops | Completed |
| Day 03 | Upcoming | Pending |

### Day 01 — Python Fundamentals

**Status:** Completed

**Topics covered:**

- Python development environment
- Virtual environments
- Modules and imports
- Variables and data types
- Function calls and return values
- Tuple indexing
- Conditional statements
- Comparison and logical operators
- Strings and f-string formatting
- Defensive programming
- Functional and boundary value testing

**Hands-on implementations:**

- System Information Collector
- Application Health Status Checker

**Documentation:** [Day 01 Learning Notes](notes/day-01-python-fundamentals.md)

### Day 02 — Python Collections and Loops

**Status:** Completed

**Topics covered:**

- Lists, tuples and dictionaries
- Nested data structures
- Dictionary manipulation
- For and while loops
- Break and continue statements
- Counters and accumulators
- Conditional classification
- Configuration constants
- Maximum value tracking
- Infrastructure metric aggregation
- Defensive programming
- Code refactoring
- Regression testing

**Hands-on implementations:**

- Multi-Server Health Checker
- AWS EC2 Cost Estimator

**Engineering achievements:**

- Developed two infrastructure automation utilities.
- Independently implemented an EC2 compute cost estimator.
- Identified and resolved functional defects.
- Improved code readability and maintainability through refactoring.
- Successfully executed 20 regression test cases across both applications.

**Documentation:** [Day 02 Learning Notes](notes/day-02-python-collections-and-loops.md)

## Projects

| ID | Project | Description | Status |
|---|---|---|---|
| 01 | [System Information Collector](projects/01-system-information-collector/) | Cross-platform system information collection and simulated application health evaluation | Completed |
| 02 | [Multi-Server Health Checker & EC2 Cost Estimator](projects/02-multi-server-health-checker/) | Simulated infrastructure health evaluation, resource inventory processing and EC2 compute cost estimation | Completed |

Additional projects will be published as I progress through the learning journey.

## Python Applications

| Application | Purpose | Source Code |
|---|---|---|
| System Information Collector | Collect operating system and hardware information | [View Code](projects/01-system-information-collector/system_info.py) |
| Application Health Status Checker | Classify application health using simulated CPU utilization | [View Code](projects/01-system-information-collector/health_check.py) |
| Multi-Server Health Checker | Evaluate server health and aggregate CPU metrics | [View Code](projects/02-multi-server-health-checker/server_health.py) |
| AWS EC2 Cost Estimator | Estimate monthly and annual EC2 compute costs | [View Code](projects/02-multi-server-health-checker/ec2_cost_estimator.py) |

## Learning Notes

| Day | Topic | Notes |
|---|---|---|
| 01 | Python Fundamentals | [View Notes](notes/day-01-python-fundamentals.md) |
| 02 | Python Collections and Loops | [View Notes](notes/day-02-python-collections-and-loops.md) |

## Learning Methodology

This journey follows an AI-assisted, hands-on development approach.

```mermaid
flowchart TD
    A[Define Requirements] --> B[Generate Code with AI]
    B --> C[Execute and Observe]
    C --> D[Understand the Implementation]
    D --> E[Modify Independently]
    E --> F[Test and Troubleshoot]
    F --> G[Independent Coding Challenge]
    G --> H[Code Review and Refactoring]
    H --> I[Regression Testing]
    I --> J[Document and Publish]
    J --> K[Apply Learning to the Next Project]
```

AI is used as a learning assistant rather than a replacement for programming knowledge.

The primary objective is to develop the ability to understand, modify, troubleshoot and independently implement Python solutions.

## Technology Stack

### Current Tools

- Python
- Python Standard Library
- Visual Studio Code
- Python Virtual Environments
- Git and GitHub
- Markdown
- Mermaid

### Planned Technologies

- Boto3
- AWS
- REST APIs
- JSON and CSV
- Python Logging
- Pytest
- GitHub Actions
- Amazon Bedrock

## Repository Structure

```text
python-for-cloud-engineers/
├── README.md
├── .gitignore
├── notes/
│   ├── day-01-python-fundamentals.md
│   └── day-02-python-collections-and-loops.md
└── projects/
    ├── 01-system-information-collector/
    │   ├── README.md
    │   ├── system_info.py
    │   └── health_check.py
    └── 02-multi-server-health-checker/
        ├── README.md
        ├── server_health.py
        └── ec2_cost_estimator.py
```

The repository structure will evolve as additional concepts and projects are implemented.

## Getting Started

### Prerequisites

- Python 3.10 or later (intended compatibility)
- Git
- Visual Studio Code or another Python-compatible editor

The applications have been developed and tested using Python 3.14.3 on macOS. Compatibility with other Python versions and operating systems has not been fully validated.

### Clone the Repository

```bash
git clone https://github.com/bajibpathan/python-for-cloud-engineers.git

cd python-for-cloud-engineers
```

### Create a Virtual Environment

```bash
python3 -m venv .venv
```

### Activate the Virtual Environment

macOS and Linux:

```bash
source .venv/bin/activate
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Verify Python

```bash
python --version
```

### Execute Project 01

**System Information Collector**

```bash
python projects/01-system-information-collector/system_info.py
```

**Application Health Status Checker**

```bash
python projects/01-system-information-collector/health_check.py
```

### Execute Project 02

**Multi-Server Health Checker**

```bash
python projects/02-multi-server-health-checker/server_health.py
```

**AWS EC2 Cost Estimator**

```bash
python projects/02-multi-server-health-checker/ec2_cost_estimator.py
```

The current applications require no third-party Python packages or AWS credentials.

Refer to individual project documentation for specific execution instructions, implementation details, test results and limitations.

## Engineering Best Practices

Throughout this learning journey, I aim to apply the following practices:

- Meaningful variable and function naming
- Readable and maintainable code
- Modular and reusable implementations
- Configuration constants
- Defensive programming
- Exception handling
- Secure credential management
- Functional and boundary value testing
- Regression testing
- Code review and refactoring
- Automated testing
- Version control
- Clear technical documentation

These practices will be introduced progressively throughout the projects.

## References

### Python

- [Python Official Documentation](https://docs.python.org/3/)
- [Python Official Tutorial](https://docs.python.org/3/tutorial/)
- [Python Standard Library](https://docs.python.org/3/library/)
- [Python Data Structures](https://docs.python.org/3/tutorial/datastructures.html)
- [Python Control Flow](https://docs.python.org/3/tutorial/controlflow.html)
- [PEP 8 — Python Style Guide](https://peps.python.org/pep-0008/)

### AWS

- [Boto3 Documentation](https://boto3.amazonaws.com/v1/documentation/api/latest/index.html)
- [AWS Documentation](https://docs.aws.amazon.com/)
- [Amazon EC2 Pricing](https://aws.amazon.com/ec2/pricing/)
- [Amazon CloudWatch Documentation](https://docs.aws.amazon.com/cloudwatch/)

## Author

**Baji Pathan**

Performance Engineering | Enterprise Observability | Cloud Engineering | Infrastructure Automation | SRE

[GitHub Profile](https://github.com/bajibpathan) |
[LinkedIn](https://www.linkedin.com/in/baji-pathan-041529a6/)

---

**Learn. Build. Understand. Automate. Repeat.**