# Import required standard library modules
import platform
import os
from datetime import datetime

# Collect system information
hostname = platform.node()
os_name = platform.system()
if os_name == "Darwin":
    os_name = "macOS"
    os_version = platform.mac_ver()[0]
elif os_name == "Windows":
    os_version = platform.release()
elif os_name == "Linux":
    os_version = platform.freedesktop_os_release().get("VERSION_ID", "Unknown")
else:
    os_version = platform.version()
system_release = platform.release()
architecture = platform.machine()
cpu_count = os.cpu_count()
python_version = platform.python_version()
collection_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# Display system information
print("=" * 50)
print("SYSTEM INFORMATION COLLECTOR")
print("=" * 50)

print(f"{'Hostname':<15}: {hostname}")
print(f"{'Operating OS':<15}: {os_name}")
print(f"{'OS Version':<15}: {os_version}")
print(f"{'System Release':<15}: {system_release}")
print(f"{'Architecture':<15}: {architecture}")
print(f"{'CPU Count':<15}: {cpu_count}")
print(f"{'Python Version':<15}: {python_version}")
print(f"{'Collected At':<15}: {collection_time}")

print("=" * 50)