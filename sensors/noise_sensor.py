import random
import time
import requests
from datetime import datetime

FOG_URL = "http://localhost:5000/traffic"
LOCATION_ID = "Junction-1"
INTERVAL = 5   # seconds

def generate_noise_level():
    """
    Simulates noise level in decibels (dB)
    40-60  -> Normal traffic
    60-80  -> Busy traffic
    80-100 -> Heavy traffic
    """
    return random.randint(40, 100)

while True:
    data = {
        "sensor_type": "noise_level",
        "location_id": LOCATION_ID,
        "value": generate_noise_level(),
        "timestamp": datetime.utcnow().isoformat()
    }

    try:
        response = requests.post(FOG_URL, json=data)
        print("Noise Sensor Sent:", data)
        print("Status Code:", response.status_code)
    except Exception as e:
        print("Error:", e)

    time.sleep(INTERVAL)