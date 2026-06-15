import psutil
import time
from datetime import datetime

def collect_metrics():
    """Collecte les métriques système en temps réel"""
    
    # CPU
    cpu_percent = psutil.cpu_percent(interval=1)
    
    # RAM
    ram = psutil.virtual_memory()
    ram_percent = ram.percent
    
    # Réseau
    net = psutil.net_io_counters()
    bytes_sent = net.bytes_sent
    bytes_recv = net.bytes_recv
    
    # Disque
    disk = psutil.disk_usage('/')
    disk_percent = disk.percent
    
    return {
        "timestamp": datetime.now().isoformat(),
        "cpu_percent": cpu_percent,
        "ram_percent": ram_percent,
        "disk_percent": disk_percent,
        "bytes_sent": bytes_sent,
        "bytes_recv": bytes_recv
    }

if __name__ == "__main__":
    print("📊 Collecte des métriques système...")
    while True:
        metrics = collect_metrics()
        print(metrics)
        time.sleep(2)