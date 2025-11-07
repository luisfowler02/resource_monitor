import psutil
import GPUtil
# GPUtil is only for NVIDIA. Find solution for both AMD and Nvidia

def get_cpu_usage():
    return psutil.cpu_percent(interval=1)

def get_memory_usage():
    memory = psutil.virtual_memory()
    return memory.percent 

def get_disk_usage():
    disk = psutil.disk_usage('/')
    return disk.percent

def get_battery_usage():
    battery = psutil.sensors_battery()
    return battery.percent

