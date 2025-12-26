import psutil
import shutil
import time
from datetime import datetime
LOG_FILE = "../logs/system_health.log"
def log(message):
	with open(LOG_FILE, "a") as f:
		f.write(f"{datetime.now()} - {message}\n")
def cpu_usage():
	cpu = psutil.cpu_percent(interval=1)
	log(f"CPU Usage:{cpu}%")
	return cpu
def memory_usage():
	mem = psutil.virtual_memory()
	log(f"Memory Usage: {mem.percent}%")
	return mem.percent
def disk_usage():
	total,used,free = shutil.disk_usage("/")
	percent = (used /total)*100
	log(f"Disk Usage : {percent:.2f}%")
	return percent
def system_uptime():
	uptime = time.time() - psutil.boot_time()
	hours = uptime // 3600
	log(f"Running Processes : {hours}")
	return hours
def running_processes():
	count = len(psutil.pids())
	log(f"Running Processes : {count}")
	return count
def display():
	print("\n===== SYSTEM HEALTH MONITOR =====")
	print(f"CPU Usage       :{cpu_usage()}%")
	print(f"Disk Usage       :{disk_usage():.2f}%") 
	print(f"System Uptime       :{system_uptime()}hours") 
	print(f"Memory Usage       :{memory_usage()}%") 
	print(f"Running Process       :{running_processes()}")
	print(f"=======================================\n")
if __name__ == "__main__":
	display()


