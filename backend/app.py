from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import sqlite3
import os
from detector.url_features import extract_features
from detector.rules_engine import evaluate_rules
from detector.email_parser import extract_email_artifacts
from detector.reputation import check_domain_reputation

app = Flask(__name__)
CORS(app)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, "..", "frontend")

@app.route("/")
def index():
    return send_from_directory(FRONTEND_DIR, "index.html")

@app.route("/<path:path>")
def serve_static(path):
    return send_from_directory(FRONTEND_DIR, path)

DB_PATH = "database/telemetry.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
    CREATE TABLE IF NOT EXISTS telemetry (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        password TEXT,
        user_agent TEXT,
        timestamp TEXT
    )
    """)
    conn.commit()
    conn.close()

@app.route("/capture", methods=["POST"])
def capture():
    data = request.json

    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute(
        "INSERT INTO telemetry (username, password, user_agent, timestamp) VALUES (?,?,?,?)",
        (data["username"], data["password"], data["user_agent"], data["timestamp"])
    )
    conn.commit()
    conn.close()

    return jsonify({"status": "logged"}), 200

@app.route("/analyze_url", methods=["POST"])
def analyze_url():
    data = request.json
    url = data["url"]

    features = extract_features(url)
    risk = evaluate_rules(features)
    reputation = check_domain_reputation(url)

    return jsonify({
        "url": url,
        "risk_score": risk,
        "reputation": reputation,
        "features": features
    })

@app.route("/analyze_email", methods=["POST"])
def analyze_email():
    data = request.json
    raw_email = data["email"]

    artifacts = extract_email_artifacts(raw_email)
    return jsonify({"artifacts": artifacts})

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
