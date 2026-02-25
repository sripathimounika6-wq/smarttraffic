import random
import time
import requests
from datetime import datetime

FOG_URL = "http://localhost:5000/traffic"
LOCATION_ID = "Junction-1"
INTERVAL = 5

while True:
    data = {
        "sensor_type": "avg_speed",
        "location_id": LOCATION_ID,
        "value": random.randint(10, 80),
        "timestamp": datetime.utcnow().isoformat()
    }

    requests.post(FOG_URL, json=data)
    print("Speed Sensor:", data)
    time.sleep(INTERVAL)