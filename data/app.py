from flask import Flask, render_template, request, jsonify
from urllib.parse import urlparse, parse_qs
from datetime import datetime

app = Flask(__name__)

# -----------------------------
# HOME
# -----------------------------
@app.route("/")
def index():
    return render_template("index.html")

# -----------------------------
# RISK LOGIC
# -----------------------------
def calculate_risk(amount):

    now = datetime.now()
    hour = now.hour
    time = now.strftime("%I:%M %p")

    if amount <= 40000:
        risk = "LOW"
    elif amount <= 80000:
        risk = "MEDIUM"
    else:
        risk = "HIGH"

    if 19 <= hour <= 23:
        if risk == "LOW":
            risk = "MEDIUM"

    if 0 <= hour < 7:
        risk = "HIGH"

    return risk, time

# -----------------------------
# SCAN QR
# -----------------------------
@app.route("/scan", methods=["POST"])
def scan():
    data = request.get_json()
    qr_data = data.get("qr_data", "")

    if qr_data.startswith("http://") or qr_data.startswith("https://"):
        return jsonify({
            "status": "not_payment",
            "message": "⚠️ Not a payment QR",
            "link": qr_data,
            "raw_qr": qr_data
        })

    if "upi://" not in qr_data:
        return jsonify({
            "status": "fraud",
            "message": "🚨 Fake QR Code!",
            "raw_qr": qr_data
        })

    parsed = urlparse(qr_data)
    params = parse_qs(parsed.query)

    return jsonify({
        "status": "valid",
        "upi_id": params.get("pa", ["unknown"])[0],
        "name": params.get("pn", ["unknown"])[0],
        "raw_qr": qr_data
    })

# -----------------------------
# PAYMENT
# -----------------------------
@app.route("/pay", methods=["POST"])
def pay():
    data = request.get_json()

    qr_data = data.get("qr_data", "")
    amount = float(data.get("amount", 0))

    parsed = urlparse(qr_data)
    params = parse_qs(parsed.query)

    risk, time = calculate_risk(amount)

    return jsonify({
        "upi_id": params.get("pa", ["unknown"])[0],
        "name": params.get("pn", ["unknown"])[0],
        "risk": risk,
        "time": time,
        "raw_qr": qr_data
    })

# -----------------------------
# RUN
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)