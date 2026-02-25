import random
import time
import requests
from datetime import datetime

FOG_URL = "http://localhost:5000/traffic"
LOCATION_ID = "Junction-1"
INTERVAL = 5

while True:
    data = {
        "sensor_type": "vehicle_count",
        "location_id": LOCATION_ID,
        "value": random.randint(20, 150),
        "timestamp": datetime.utcnow().isoformat()
    }

    requests.post(FOG_URL, json=data)
    print("Vehicle Sensor:", data)
    time.sleep(INTERVAL)