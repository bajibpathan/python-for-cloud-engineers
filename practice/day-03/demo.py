import cost_utils

monthly_cost = cost_utils.calculate_monthly_cost(0.096)
annual_cost = cost_utils.calculate_annual_cost(monthly_cost)

print(f"Monthly Cost: ${monthly_cost:.2f}")
print(f"Annual Cost: ${annual_cost:.2f}")   