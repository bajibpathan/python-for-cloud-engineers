def load_inventory():
    """Return a simulated infrastructure inventory."""

    servers = [
        {
            "hostname": "web-01",
            "environment": "Production",
            "cpu": 45.50,
            "state": "running"
        },
        {
            "hostname": "web-02",
            "environment": "Production",
            "cpu": 75.25,
            "state": "running"
        },
        {
            "hostname": "app-01",
            "environment": "Production",
            "cpu": 92.80,
            "state": "running"
        },
        {
            "hostname": "db-01",
            "environment": "Production",
            "cpu": 65.00,
            "state": "running"
        },
        {
            "hostname": "cache-01",
            "environment": "Development",
            "cpu": 25.50,
            "state": "running"
        },
        {
            "hostname": "api-01",
            "environment": "Production",
            "cpu": 88.50,
            "state": "running"
        },
        {
            "hostname": "batch-01",
            "environment": "Development",
            "cpu": 95.00,
            "state": "running"
        },
        {
            "hostname": "backup-01",
            "environment": "Production",
            "cpu": 0.00,
            "state": "stopped"
        }
    ]

    return servers