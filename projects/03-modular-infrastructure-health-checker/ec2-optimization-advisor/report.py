REPORT_WIDTH = 95

def format_currency(cost):
    """Return a formatted cost value or Not Available."""
    if cost is None:
        return "Not Available"
    
    return f"${cost:.2f}"


def format_percentage(value):
    """Return a formatted percentage value or Not Available."""

    if value is None:
        return "Not Available"

    return f"{value:.2f}%"


def format_hostname(hostname):
    """Return a hostname or Not Available."""

    if hostname is None:
        return "Not Available"

    return hostname


def generate_report(results, metrics):
    """Display the EC2 optimization report."""

    print("=" * REPORT_WIDTH)
    print(
        "AWS EC2 RESOURCE OPTIMIZATION ADVISOR".center(
            REPORT_WIDTH
        )
    )
    print("=" * REPORT_WIDTH)

    print(
        f"{'Hostname':<15}"
        f"{'Type':<15}"
        f"{'CPU (%)':<10}"
        f"{'State':<11}"
        f"{'Recommendation':<20}"
        f"{'Cost':<12}"
        f"{'Savings':<12}"
    )

    print("-" * REPORT_WIDTH)

    for server in results:
        print(
            f"{server['hostname']:<15}"
            f"{server['instance_type']:<15}"
            f"{server['cpu']:<10.2f}"
            f"{server['state']:<11}"
            f"{server['recommendation']:<20}"
            f"{format_currency(server['cost']):<12}"
            f"{format_currency(server['savings']):<12}"
        )

    print("-" * REPORT_WIDTH)
    print("INFRASTRUCTURE OPTIMIZATION SUMMARY")
    print("-" * REPORT_WIDTH)

    print(f"{'Total Instances':<40}: {metrics['total_servers']}")
    print(f"{'Running Instances':<40}: {metrics['running_servers']}")
    print(f"{'Stopped Instances':<40}: {metrics['stopped_servers']}")
    print(f"{'Downsize Candidates':<40}: {metrics['downsize_servers']}")
    print(f"{'Optimized Instances':<40}: {metrics['optimized_servers']}")
    print(f"{'Scale Up Candidates ':<40}: {metrics['scaleup_servers']}")

    print()


    print(
        f"{'Total Monthly Compute Cost ':<40}: "
        f"{format_currency(metrics['total_monthly_cost'])}"
    )

    print(
        f"{'Potential Monthly Savings':<40}: "
        f"{format_currency(metrics['total_monthly_savings'])}"
    )

    print(
        f"{'Potential Annual Savings':<40}: "
        f"{format_currency(metrics['total_annual_savings'])}"
    )

    print(
        f"{'Projected Monthly Cost':<40}: "
        f"{format_currency(metrics['projected_monthly_cost'])}"
    )

    print(
        f"{'Potential Savings Percentage':<40}: "
        f"{format_percentage(metrics['savings_percentage'])}"
    )

    print(f"{'Highest Savings Instance ':<40}: {format_hostname(metrics['highest_savings_server'])}")
    
    print(
        f"{'Maximum Monthly Savings':<40}: "
        f"{format_currency(metrics['maximum_monthly_savings'])}"
    )


    print("=" * REPORT_WIDTH)