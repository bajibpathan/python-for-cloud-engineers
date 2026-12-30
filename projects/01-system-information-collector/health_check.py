## Varables
application_name = "Payment API"
environment = "Production"
cpu_utilization = 70.56789
response_time = 245.6789
active_users = 1250

# Verify the health status based on CPU Utilization
if cpu_utilization >=90:
    health_status = "Critical"
elif cpu_utilization >= 70:
    health_status = "Warning"
else:
    health_status = "Healthy"

# Results
print("="*50)
print("APPLICATION HEALTH STATUS CHECKER")
print("="*50)
print(f"{'Application':<20}: {application_name}")
print(f"{'Environment':<20}: {environment}")
print(f"{'CPU Utilization':<20}: {cpu_utilization:.2f}%")
print(f"{'Response Time':<20}: {response_time:.2f} ms")
print(f"{'Active Users':<20}: {active_users}")
print(f"{'Health Status':<20}: {health_status}")
print("="*50)