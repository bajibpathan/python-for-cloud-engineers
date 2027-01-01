import inventory
import optimizer
import report


def main():
    """Analyze and provide the EC2 optimization report."""

    servers = inventory.load_inventory()
    
    results, metrics = optimizer.analyze_inventory(servers)

    report.generate_report(results, metrics)



if __name__ == "__main__":
    main()