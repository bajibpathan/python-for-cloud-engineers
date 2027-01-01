OPTIMIZED_THRESHOLD = 20
SCALE_UP_THRESHOLD = 80
MONTHLY_HOURS = 730
MONTHS_PER_YEAR = 12
SAVINGS_RATE = 0.30

def evaluate_optimization(cpu_usage):
    """Return the optimization recommendation"""
    
    if cpu_usage >= SCALE_UP_THRESHOLD:
        return "Scale Up Candidate"
    elif cpu_usage >= OPTIMIZED_THRESHOLD:
        return "Optimized"
    else:
        return "Downsize Candidate"


def calculate_monthly_cost(hourly_cost, monthly_hours=MONTHLY_HOURS):
    """Returns calculated monthly compute cost"""

    return hourly_cost * monthly_hours


def calculate_potential_savings(monthly_cost, savings_rate=SAVINGS_RATE):
    """Returns the potential saving cost"""

    return monthly_cost * savings_rate


def analyze_inventory(servers):
    """Analyze the inventory, calculate the results and summary metrics"""
    
    results = []
    total_monthly_cost = 0.0
    total_monthly_savings = 0.0
    

    metrics = {
            "total_servers": len(servers),
            "running_servers": 0,
            "stopped_servers": 0,
            "downsize_servers": 0,
            "optimized_servers": 0,
            "scaleup_servers": 0,
            "total_monthly_cost": 0.0,
            "total_monthly_savings": 0.0,
            "total_annual_savings": 0.0,
            "projected_monthly_cost": 0.0,
            "savings_percentage": None,
            "highest_savings_server": None,
            "maximum_monthly_savings": None
        }

    for server in servers:
        savings = 0.0
        hostname = server["hostname"]
        instance_type = server["instance_type"]
        cpu_usage = server["cpu"]
        hourly_cost = server["hourly_cost"]
        state = server["state"]


        if state == "stopped":
            recommendation = "Stopped"
            monthly_cost = 0.0
            metrics["stopped_servers"] += 1
        else:
            metrics["running_servers"] += 1
            
            recommendation = evaluate_optimization(cpu_usage)
            monthly_cost = calculate_monthly_cost(hourly_cost)

            if recommendation == "Downsize Candidate":
                metrics["downsize_servers"] += 1
                savings = calculate_potential_savings(monthly_cost)
                total_monthly_savings += savings
            elif recommendation == "Optimized":
                metrics["optimized_servers"] +=1
            elif recommendation == "Scale Up Candidate":
                metrics["scaleup_servers"] += 1
            
            total_monthly_cost += monthly_cost
            

        results.append({
            "hostname": hostname,
            "instance_type": instance_type,
            "cpu": cpu_usage,
            "state": state,
            "recommendation": recommendation,
            "cost": monthly_cost,
            "savings": savings
        })

        if savings > 0:
            if (
                metrics["maximum_monthly_savings"] is None
                or savings > metrics["maximum_monthly_savings"]
            ):
                metrics["maximum_monthly_savings"] = savings
                metrics["highest_savings_server"] = hostname


    metrics["total_monthly_cost"] = total_monthly_cost
    metrics["total_monthly_savings"]= total_monthly_savings
    metrics["total_annual_savings"]=total_monthly_savings * MONTHS_PER_YEAR
    metrics["projected_monthly_cost"] = ( 
        total_monthly_cost - total_monthly_savings
    )
    if total_monthly_cost > 0:
        metrics["savings_percentage"] = (
                    (total_monthly_savings /  total_monthly_cost) * 100
                )

    return results, metrics



