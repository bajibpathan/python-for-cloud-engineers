WARNING_THRESHOLD = 70
CRITICAL_THRESHOLD = 90


def evaluate_health(cpu_utilization, state="running"):
    if state == "stopped":
        return "Stopped"
    if cpu_utilization >= CRITICAL_THRESHOLD:
        return "Critical"
    elif cpu_utilization >= WARNING_THRESHOLD:
        return "Warning"
    else:
        return "Healthy"

def calculate_cpu_statistics(cpu_values):
    if not cpu_values:
        return 0, None, None, None
    total_servers = len(cpu_values)
    average = sum(cpu_values) / total_servers
    minimum = min(cpu_values)
    maximum = max(cpu_values)
    return total_servers, average, maximum, minimum


if __name__ == "__main__":
    print(evaluate_health(75))
