import inventory
import health
import report


def main():
    """Coordinate the infrastructure health check."""

    servers = inventory.load_inventory()
    
    results, metrics = health.calculate_metrics(servers)

    report.generate_report(results, metrics)


if __name__ == "__main__":
    main()