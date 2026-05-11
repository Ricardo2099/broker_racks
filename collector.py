import paho.mqtt.client as mqtt
import json
import time
import random
from datetime import datetime

client = mqtt.Client()
client.connect("localhost", 1883, 60)

ZONA = "A"
RACK = "A1"
NODO = "nodo1"

while True:
    payload = {
        "timestamp": datetime.utcnow().isoformat(),
        "metadata": {
            "dc_zone": ZONA,
            "dc_rack": RACK,
            "node_id": NODO
        },
        "metrics": {
            "cpu_usage_pct": random.randint(50, 100),
            "ram_usage_mb": random.randint(500, 3000),
            "net_rx_bytes_sec": random.randint(1000, 10000),
            "net_tx_bytes_sec": random.randint(1000, 10000)
        }
    }

    topic = f"dc/telemetria/zona/{ZONA}/rack/{RACK}/nodo/{NODO}"
    
    client.publish(topic, json.dumps(payload))
    print("Publicado:", topic)

    time.sleep(5)