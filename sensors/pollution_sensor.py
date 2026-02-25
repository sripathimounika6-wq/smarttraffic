import random
import time
import requests
from datetime import datetime

FOG_URL = "http://localhost:5000/traffic"
LOCATION_ID = "Junction-1"
INTERVAL = 5   # seconds

def generate_air_quality():
    """
    Simulates Air Quality Index (AQI)
    50-100  -> Moderate
    100-150 -> Unhealthy for sensitive groups
    150-250 -> Unhealthy
    """
    return random.randint(50, 250)

while True:
    data = {
        "sensor_type": "air_quality",
        "location_id": LOCATION_ID,
        "value": generate_air_quality(),
        "timestamp": datetime.utcnow().isoformat()
    }

    try:
        response = requests.post(FOG_URL, json=data)
        print("Pollution Sensor Sent:", data)
        print("Status Code:", response.status_code)
    except Exception as e:
        print("Error:", e)

    time.sleep(INTERVAL)