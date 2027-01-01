def load_inventory():
    """Return a simulated EC2 inventory."""

    servers = [
        {
            "hostname": "web-01",
            "instance_type": "t3.micro",
            "cpu": 8.50,
            "hourly_cost": 0.0104,
            "state": "running"
        },
        {
            "hostname": "web-02",
            "instance_type": "t3.small",
            "cpu": 45.00,
            "hourly_cost": 0.0208,
            "state": "running"
        },
        {
            "hostname": "app-01",
            "instance_type": "m5.large",
            "cpu": 92.50,
            "hourly_cost": 0.0960,
            "state": "running"
        },
        {
            "hostname": "db-01",
            "instance_type": "r5.xlarge",
            "cpu": 15.00,
            "hourly_cost": 0.2520,
            "state": "running"
        },
        {
            "hostname": "cache-01",
            "instance_type": "t3.medium",
            "cpu": 0.00,
            "hourly_cost": 0.0416,
            "state": "stopped"
        },
        {
            "hostname": "api-01",
            "instance_type": "m5.xlarge",
            "cpu": 65.00,
            "hourly_cost": 0.1920,
            "state": "running"
        },
        {
            "hostname": "batch-01",
            "instance_type": "m5.large",
            "cpu": 5.00,
            "hourly_cost": 0.0960,
            "state": "running"
        }, 
        {
            "hostname": "worker-01",
            "instance_type": "t3.small",
            "cpu": 85.00,
            "hourly_cost": 0.0208,
            "state": "running"
        }, 
    ]

    return servers