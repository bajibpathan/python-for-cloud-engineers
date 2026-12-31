# Multi-Server Health Checker
# Simulated infrastructure monitoring using Python

# Define the server inventory
servers = [
    {"hostname": "web-01", "cpu_utilization": 72.50, "state": "running"},
    {"hostname": "web-02", "cpu_utilization": 75.25, "state": "running"},
    {"hostname": "app-01", "cpu_utilization": 92.80, "state": "running"},
    {"hostname": "db-01", "cpu_utilization": 65.00, "state": "running"},
    {"hostname": "cache-01", "cpu_utilization": 25.50, "state": "running"},
    {"hostname": "api-01", "cpu_utilization": 88.50, "state": "running"}
]



# Define CPU thresholds
warning_threshold = 70
critical_threshold = 90

# Initialize counters
total_servers = len(servers)
running_count = 0
stopped_count = 0
healthy_count = 0
warning_count = 0
critical_count = 0
total_cpu = 0.0
maximum_cpu = 0.0

# Display report header
print("=" * 60)
print("MULTI-SERVER HEALTH CHECKER")
print("=" * 60)

print(f"{'Hostname':<16}{'CPU (%)':<11}{'State':<12}{'Health Status'}")
print("-" * 60)

# Process each server
for server in servers:

    hostname = server["hostname"]
    cpu_utilization = server["cpu_utilization"]
    state = server["state"]

    # Evaluate server state
    if state == "stopped":
        health_status = "Stopped"
        stopped_count += 1

    else:
        running_count += 1
        total_cpu += cpu_utilization

        # Evaluate CPU health
        if cpu_utilization >= critical_threshold:
            health_status = "Critical"
            critical_count += 1

        elif cpu_utilization >= warning_threshold:
            health_status = "Warning"
            warning_count += 1

        else:
            health_status = "Healthy"
            healthy_count += 1

        maximum_cpu = max(maximum_cpu, cpu_utilization)

    # Display individual server health
    print(f"{hostname:<16}{cpu_utilization:<11.2f}{state:<12}{health_status}")

# Calculate average CPU utilization and display average and maximum CPU utilization for running servers
if running_count > 0:
    average_cpu = total_cpu / running_count
    average_cpu_display = f"{average_cpu:.2f}%"
    maximum_cpu_display = f"{maximum_cpu:.2f}%"
else:
    average_cpu_display = "Not Available"
    maximum_cpu_display = "Not Available"


# Display infrastructure summary
print("-" * 60)
print("INFRASTRUCTURE HEALTH SUMMARY")
print("-" * 60)

print(f"{'Total Instances':<23}: {total_servers}")
print(f"{'Running Instances':<23}: {running_count}")
print(f"{'Stopped Instances':<23}: {stopped_count}")
print(f"{'Healthy Instances':<23}: {healthy_count}")
print(f"{'Warning Instances':<23}: {warning_count}")
print(f"{'Critical Instances':<23}: {critical_count}")
print(f"{'Average CPU (Running)':<23}: {average_cpu_display}")
print(f"{'Maximum CPU (Running)':<23}: {maximum_cpu_display}")

print("=" * 60)