from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)

# Store latest sensor readings
latest_data = {
    "vehicle_count": None,
    "avg_speed": None,
    "air_quality": None,
    "noise_level": None
}

# Home route (for browser testing)
@app.route("/")
def home():
    return "Fog Node is running successfully!"

# Traffic route (receives sensor data)
@app.route("/traffic", methods=["POST"])
def receive_data():
    data = request.json

    sensor_type = data.get("sensor_type")
    value = data.get("value")

    if sensor_type in latest_data:
        latest_data[sensor_type] = value

    # Congestion logic
    congestion = False
    if latest_data["vehicle_count"] is not None and latest_data["avg_speed"] is not None:
        if latest_data["vehicle_count"] > 100 and latest_data["avg_speed"] < 20:
            congestion = True

    processed_data = {
        "location_id": data.get("location_id"),
        "vehicle_count": latest_data["vehicle_count"],
        "avg_speed": latest_data["avg_speed"],
        "air_quality": latest_data["air_quality"],
        "noise_level": latest_data["noise_level"],
        "congestion": congestion,
        "timestamp": datetime.utcnow().isoformat()
    }

    print("Fog Processed:", processed_data)

    return jsonify({"status": "Data received successfully"}), 200


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)