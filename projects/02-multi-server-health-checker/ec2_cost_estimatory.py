# ==========================================================
# Project: Python for Cloud Engineers
# Day 02: AWS EC2 Cost Estimator
# Author: Baji Pathan
#
# Description:
# Estimates monthly and annual EC2 compute costs using
# a simulated infrastructure inventory.
#
# Features:
# - Instance state evaluation
# - Compute cost calculation and classification
# - Maximum cost and hostname identification
# - Infrastructure cost summary
# - Empty inventory and zero-cost handling
#
# Note:
# Hourly rates are illustrative. Storage, networking,
# taxes and other AWS service charges are excluded.
# ==========================================================

# Define simulated EC2 instance inventory
ec2_instances = [
    {
        "hostname": "web-01",
        "instance_type": "t3.micro",
        "hourly_cost": 0.0104,
        "state": "running",
    },
    {
        "hostname": "web-02",
        "instance_type": "t3.small",
        "hourly_cost": 0.0208,
        "state": "running",
    },
    {
        "hostname": "app-01",
        "instance_type": "m5.large",
        "hourly_cost": 0.096,
        "state": "running",
    },
    {
        "hostname": "db-01",
        "instance_type": "r5.xlarge",
        "hourly_cost": 0.252,
        "state": "running",
    },
    {
        "hostname": "cache-01",
        "instance_type": "t3.medium",
        "hourly_cost": 0.0416,
        "state": "stopped",
    },
    {
        "hostname": "api-01",
        "instance_type": "m5.xlarge",
        "hourly_cost": 0.192,
        "state": "running",
    },
]

# Cost estimation configuration
MONTHLY_HOURS = 730
MONTHS_PER_YEAR = 12
MEDIUM_COST_THRESHOLD = 25
HIGH_COST_THRESHOLD = 100
REPORT_WIDTH = 90


# Initialize instance counters
total_instances = len(ec2_instances)
running_count = 0
stopped_count = 0
low_cost_count = 0
medium_cost_count = 0
high_cost_count = 0

# Initialize cost tracking variables
total_monthly_cost = 0.0
maximum_monthly_cost = 0.0
most_expensive_instance = None


# Process instance inventory and enrich cost data
# Calculate instance counts and classify compute costs
for instance in ec2_instances:
    if instance["state"] == "running":
        monthly_cost = instance["hourly_cost"] * MONTHLY_HOURS
        instance["monthly_cost"] = monthly_cost

        total_monthly_cost += monthly_cost
        running_count += 1

        if monthly_cost < MEDIUM_COST_THRESHOLD:
            instance["cost_category"] = "Low"
            low_cost_count += 1
        elif monthly_cost < HIGH_COST_THRESHOLD:
            instance["cost_category"] = "Medium"
            medium_cost_count += 1
        else:
            instance["cost_category"] = "High"
            high_cost_count += 1

        if most_expensive_instance is None or monthly_cost > maximum_monthly_cost:
            maximum_monthly_cost = monthly_cost
            most_expensive_instance = instance["hostname"]
    else:
        instance["monthly_cost"] = 0.0
        instance["cost_category"] = "Stopped"
        stopped_count += 1


# Calculate total and annual compute costs
estimated_annual_cost = total_monthly_cost * MONTHS_PER_YEAR

total_monthly_cost_display = f"${total_monthly_cost:.2f}"
estimated_annual_cost_display = f"${estimated_annual_cost:.2f}"

# Calculate metrics that require running instances
if running_count > 0:
    average_monthly_cost = total_monthly_cost / running_count

    average_monthly_cost_display = f"${average_monthly_cost:.2f}"
    maximum_monthly_cost_display = f"${maximum_monthly_cost:.2f}"
    most_expensive_instance_display = most_expensive_instance

else:
    average_monthly_cost_display = "Not Available"
    maximum_monthly_cost_display = "Not Available"
    most_expensive_instance_display = "Not Available"


# Display EC2 cost estimation report
print("=" * REPORT_WIDTH)
print("AWS EC2 COST ESTIMATION REPORT".center(REPORT_WIDTH))
print("=" * REPORT_WIDTH)
print(
    f"{'Hostname':<15} "
    f"{'Instance Type':<20} "
    f"{'State':<15} "
    f"{'Monthly Cost (USD)':<20} "
    f"{'Category'}"
)
print("-" * REPORT_WIDTH)

for instance in ec2_instances:
    print(
        f"{instance['hostname']:<15} "
        f"{instance['instance_type']:<20} "
        f"{instance['state']:<15} "
        f"${instance['monthly_cost']:<19.2f} "
        f"{instance['cost_category']}"
    )
print("-" * REPORT_WIDTH)
print("INFRASTRUCTURE COST SUMMARY")
print("-" * REPORT_WIDTH)
print(f"{'Total Instances':<30}: {total_instances}")
print(f"{'Running Instances':<30}: {running_count}")
print(f"{'Stopped Instances':<30}: {stopped_count}")
print(f"{'Low Cost Instances':<30}: {low_cost_count}")
print(f"{'Medium Cost Instances':<30}: {medium_cost_count}")
print(f"{'High Cost Instances':<30}: {high_cost_count}")
print(f"{'Total Monthly Cost':<30}: {total_monthly_cost_display}")
print(f"{'Average Monthly Cost':<30}: {average_monthly_cost_display}")
print(f"{'Maximum Monthly Cost':<30}: {maximum_monthly_cost_display}")
print(f"{'Most Expensive Instance':<30}: {most_expensive_instance_display}")
print(f"{'Estimated Annual Cost':<30}: {estimated_annual_cost_display}")
print("=" * REPORT_WIDTH)
