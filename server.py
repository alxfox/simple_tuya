import os
import subprocess
import sys
from flask import Flask, abort, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "http://192.168.2.9"}})

SECRET = os.getenv("SECRET_TOKEN")

@app.route("/<device>/on", methods=["POST"])
def device_on(device):
    token = request.headers.get("X-Auth-Token")
    if token != SECRET:
        abort(401)

    # Call the generalized script with device name
    subprocess.Popen([sys.executable, "/app/scripts/on.py", device])
    return "OK\n"

@app.route("/<device>/off", methods=["POST"])
def device_off(device):
    token = request.headers.get("X-Auth-Token")
    if token != SECRET:
        abort(401)

    # Call the generalized script with device name
    subprocess.Popen([sys.executable, "/app/scripts/off.py", device])
    return "OK\n"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
