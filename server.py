from flask import Flask, request, jsonify

app = Flask(__name__)
latest_data = {}

@app.route("/send", methods=["POST"])
def receive_data():
    global latest_data
    latest_data = request.json
    return "OK"

@app.route("/get", methods=["GET"])
def send_data():
    return jsonify(latest_data)

app.run(port=5000)
