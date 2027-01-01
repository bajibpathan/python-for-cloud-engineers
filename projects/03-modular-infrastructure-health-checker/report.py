REPORT_WIDTH = 70


def format_cpu(cpu_value):
    """Return a formatted CPU value or Not Available."""

    if cpu_value is None:
        return "Not Available"

    return f"{cpu_value:.2f}%"


def format_hostname(hostname):
    """Return a hostname or Not Available."""

    if hostname is None:
        return "Not Available"

    return hostname


def generate_report(results, metrics):
    """Display the infrastructure health report."""

    print("=" * REPORT_WIDTH)
    print(
        "MODULAR INFRASTRUCTURE HEALTH REPORT".center(
            REPORT_WIDTH
        )
    )
    print("=" * REPORT_WIDTH)

    print(
        f"{'Hostname':<16}"
        f"{'Environment':<16}"
        f"{'CPU (%)':<11}"
        f"{'State':<12}"
        f"{'Health'}"
    )

    print("-" * REPORT_WIDTH)

    for server in results:
        print(
            f"{server['hostname']:<16}"
            f"{server['environment']:<16}"
            f"{server['cpu']:<11.2f}"
            f"{server['state']:<12}"
            f"{server['health_status']}"
        )

    print("-" * REPORT_WIDTH)
    print("INFRASTRUCTURE SUMMARY")
    print("-" * REPORT_WIDTH)

    print(f"{'Total Servers':<26}: {metrics['total_servers']}")
    print(f"{'Running Servers':<26}: {metrics['running_servers']}")
    print(f"{'Stopped Servers':<26}: {metrics['stopped_servers']}")
    print(f"{'Healthy Servers':<26}: {metrics['healthy_servers']}")
    print(f"{'Warning Servers':<26}: {metrics['warning_servers']}")
    print(f"{'Critical Servers':<26}: {metrics['critical_servers']}")

    print(
        f"{'Average CPU':<26}: "
        f"{format_cpu(metrics['average_cpu'])}"
    )

    print(
        f"{'Maximum CPU':<26}: "
        f"{format_cpu(metrics['maximum_cpu'])}"
    )

    print(
        f"{'Minimum CPU':<26}: "
        f"{format_cpu(metrics['minimum_cpu'])}"
    )

    print(
        f"{'Highest CPU Server':<26}: "
        f"{format_hostname(metrics['highest_cpu_server'])}"
    )

    print(
        f"{'Infrastructure Health':<26}: "
        f"{format_cpu(metrics['health_percentage'])}"
    )

    print(
        f"{'Lowest CPU Server':<26}: "
        f"{format_hostname(metrics['lowest_cpu_server'])}"
    )

    print("=" * REPORT_WIDTH)