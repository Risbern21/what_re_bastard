import threading
import time

import serial
from flask import Flask, jsonify, render_template

app = Flask(__name__)

latest_data = {"speed": 0, "lat": 15.2252, "long": 73.5321,"temp":50,"odometer":50000}


def read_serial():
    # ser = serial.Serial(port="/dev/USB0", baudrate=9600, timeout=1)
    #
    # print("listening re fokya...")
    #
    # while True:
    #     if ser.in_waiting > 0:
    #         line = ser.readline().decode("UTF-8", errors="ignore").strip()
    #
    while True:
        time.sleep(2)
        # speed, lat, long = map(float, line.split(","))

        try:
            latest_data["speed"] = latest_data["speed"] + 10
            latest_data["lat"] = latest_data["lat"] + 0.01
            latest_data["long"] = latest_data["long"] + 0.01
            latest_data["temp"] = latest_data["temp"] + 0.01
            latest_data["odometer"] = latest_data["odometer"] + 1
        except Exception:
            print("exception occurred while reading data")


threading.Thread(target=read_serial, daemon=True).start()


@app.get("/")
def home():
    return render_template("index.html")


@app.route("/data")
def send_data():
    return jsonify(latest_data)


if __name__ == "__main__":
    app.run(debug=False)
