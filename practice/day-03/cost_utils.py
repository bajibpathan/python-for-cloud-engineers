MONTHLY_HOURS = 730

def calculate_monthly_cost(hourly_cost, hours=MONTHLY_HOURS):
    return hourly_cost * hours

def calculate_annual_cost(monthly_cost):
    return monthly_cost * 12

if __name__ == "__main__":
    print(f"Module name: {__name__}")
