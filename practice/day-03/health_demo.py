import health_utils

REPORT_WIDTH = 60

def main():
    cpu_values = []

    # Define infrastructure inventory
    servers = [
        {"hostname": "web-01", "cpu": 45.50, "state": "stopped"},
        {"hostname": "web-02", "cpu": 75.25, "state": "stopped"},
        {"hostname": "app-01", "cpu": 92.80, "state": "stopped"},
        {"hostname": "db-01", "cpu": 65.00, "state": "stopped"},
        {"hostname": "cache-01", "cpu": 0.00, "state": "stopped"}
    ]

    # Display report header
    print("=" * REPORT_WIDTH)
    print("INFRASTRUCTURE HEALTH REPORT".center(REPORT_WIDTH))
    print("=" * REPORT_WIDTH)

    print(f"{'Hostname':<16}{'CPU (%)':<11}{'Health Status'}")
    print("-" * REPORT_WIDTH)

    # Process infrastructure inventory
    for server in servers:
        health_status = health_utils.evaluate_health(server["cpu"], server["state"])
        if server["state"] == "running":
            cpu_values.append(server["cpu"])
        print(
            f"{server['hostname']:<16}"
            f"{server['cpu']:<11.2f}"
            f"{health_status}"
        )
    # Calculate CPU statistics
    total_servers, average_cpu, max_cpu, min_cpu = (
        health_utils.calculate_cpu_statistics(cpu_values)
    )
    print("-" * REPORT_WIDTH)
    
    # Display summary
    print(f"{'Total running servers':<25}: {total_servers}")

    if total_servers == 0:
        print(f"{'Average CPU':<25}: Not Available")
        print(f"{'Maximum CPU':<25}: Not Available")
        print(f"{'Minimum CPU':<25}: Not Available")
    else:
        print(f"{'Average CPU':<25}: {average_cpu:.2f}%")
        print(f"{'Maximum CPU':<25}: {max_cpu:.2f}%")
        print(f"{'Minimum CPU':<25}: {min_cpu:.2f}%")

    print("=" * REPORT_WIDTH)


if __name__ == "__main__":
    main()