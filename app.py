from flask import Flask, request, jsonify
from flask_cors import CORS
from scanner import scan_brand
import json
import os

app = Flask(__name__)
CORS(app)

USER_FILE = "users.json"

# Create file if not exists
if not os.path.exists(USER_FILE):
    with open(USER_FILE, "w") as f:
        json.dump({}, f)

# Load users
def load_users():
    with open(USER_FILE, "r") as f:
        return json.load(f)

# Save users
def save_users(users):
    with open(USER_FILE, "w") as f:
        json.dump(users, f)



   
@app.route("/register", methods=["POST"])
def register():
    data = request.json
    username = data.get("username", "").strip()
    password = data.get("password", "").strip()

    if not username or not password:
        return jsonify({"status": "empty"}), 400

    users = load_users()

    if username in users:
        return jsonify({"status": "exists"}), 400

    users[username] = password
    save_users(users)

    return jsonify({"status": "registered"})


# LOGIN
@app.route("/login", methods=["POST"])
def login():
    data = request.json
    username = data.get("username")
    password = data.get("password")

    users = load_users()

    if users.get(username) == password:
        return jsonify({"status": "success"})
    else:
        return jsonify({"status": "fail"}), 401


#  SCAN
@app.route("/scan", methods=["POST"])
def scan():
    data = request.json
    result = scan_brand(data)
    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)