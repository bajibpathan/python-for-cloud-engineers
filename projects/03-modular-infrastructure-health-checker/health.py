WARNING_THRESHOLD = 70
CRITICAL_THRESHOLD = 90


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


def calculate_metrics(servers):
    """Calculate health results and infrastructure summary."""

    results = []
    cpu_values = []

    metrics = {
        "total_servers": len(servers),
        "running_servers": 0,
        "stopped_servers": 0,
        "healthy_servers": 0,
        "warning_servers": 0,
        "critical_servers": 0,
        "average_cpu": None,
        "maximum_cpu": None,
        "minimum_cpu": None,
        "lowest_cpu_server": None,
        "highest_cpu_server": None,
        "health_percentage": None,
    }

    for server in servers:
        hostname = server["hostname"]
        cpu = server["cpu"]
        state = server["state"]

        health_status = evaluate_health(cpu, state)

        # Create an enriched server record for reporting
        results.append({
            "hostname": hostname,
            "environment": server["environment"],
            "cpu": cpu,
            "state": state,
            "health_status": health_status
        })

        if state == "stopped":
            metrics["stopped_servers"] += 1
            continue

        metrics["running_servers"] += 1
        cpu_values.append(cpu)

        if health_status == "Healthy":
            metrics["healthy_servers"] += 1
        elif health_status == "Warning":
            metrics["warning_servers"] += 1
        elif health_status == "Critical":
            metrics["critical_servers"] += 1

        # Track the highest CPU server
        if (
            metrics["maximum_cpu"] is None
            or cpu > metrics["maximum_cpu"]
        ):
            metrics["maximum_cpu"] = cpu
            metrics["highest_cpu_server"] = hostname

        # Track the lowest CPU server
        if (
            metrics["minimum_cpu"] is None
            or cpu < metrics["minimum_cpu"]
        ):
            metrics["minimum_cpu"] = cpu
            metrics["lowest_cpu_server"] = hostname


    # Calculate statistics only when running servers exist
    if metrics["running_servers"] > 0:
        metrics["average_cpu"] = (
            sum(cpu_values) / metrics["running_servers"]
        )

        metrics["health_percentage"] = (
            metrics["healthy_servers"] / metrics["running_servers"]
        ) * 100


    return results, metrics