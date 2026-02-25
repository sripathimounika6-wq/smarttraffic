import requests

response = requests.post(
    "http://localhost:5000/traffic",
    json={
        "sensor_type": "vehicle_count",
        "location_id": "Junction-1",
        "value": 120,
        "timestamp": "2026-03-10T12:00:00"
    }
)

print(response.status_code)