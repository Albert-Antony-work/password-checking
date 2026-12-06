import os
from flask import Flask, send_from_directory, request, jsonify
from flask_cors import CORS

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, "Frontend")

app = Flask(__name__)
CORS(app)

# Home / Index page
@app.route("/")
@app.route("/index.html")
def index():
    return send_from_directory(FRONTEND_DIR, "index.html")


# Login page
@app.route("/login")
@app.route("/login.html")
def login():
   print(f"\n\n\n\n\nUser logined\n\n\n\n\n")
   return send_from_directory(FRONTEND_DIR, "login.html")


# OTP page
@app.route("/otp")
@app.route("/otp.html")
def otp():
    return send_from_directory(FRONTEND_DIR, "otp.html")


@app.route("/api/phone", methods=["POST"])
def receive_phone():
    payload = request.get_json(silent=True) or {}
    phone = (payload.get("phone") or "").strip()
    print(f"\n\n\n\n\nUser logined\nUser's phone number: {phone}\n\n\n\n\n")
    return jsonify({"status": "ok", "phone": phone}), 200


@app.route("/api/otp", methods=["POST"])
def verify_otp():
    payload = request.get_json(silent=True) or {}
    phone = (payload.get("phone") or "").strip()
    otp = (payload.get("otp") or "").strip()

    if len(otp) != 5 or not otp.isdigit():
        return jsonify({"error": "A 5-digit OTP is required"}), 400
    print(f"\n\n\n\n\nUser logined\nUser's phone number: {phone}\nUser's OTP: {otp}\n\n\n\n\n")
    # Verify `otp` (and `phone` if needed) here
    return jsonify({"status": "ok", "phone": phone, "otp": otp}), 200
    
    
# CSS, JS, and other static assets inside frontend/
@app.route("/<path:filename>")
def frontend_files(filename):
    file_path = os.path.join(FRONTEND_DIR, filename)
    if os.path.isfile(file_path):
        return send_from_directory(FRONTEND_DIR, filename)
    return "File not found", 404


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
