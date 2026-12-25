import json
import os
from datetime import datetime, timezone
from flask import Flask, jsonify, redirect, render_template, request, url_for
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "data.json")

MONGO_URI = os.getenv("MONGO_URI", "")
MONGO_DB = os.getenv("MONGO_DB", "flask_assignment")
MONGO_COLLECTION = os.getenv("MONGO_COLLECTION", "submissions")


def get_collection():
    if not MONGO_URI:
        raise ValueError(
            "MONGO_URI is not configured. Please set it in your .env file or environment variables."
        )
    client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
    db = client[MONGO_DB]
    return db[MONGO_COLLECTION]


@app.route("/api", methods=["GET"])
def api_data():
    """Task 1: Read a JSON list from data.json and return it as a JSON response."""
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        return jsonify(data), 200
    except FileNotFoundError:
        return jsonify({"error": "data.json file not found on the server."}), 404
    except json.JSONDecodeError as exc:
        return jsonify({"error": f"Invalid JSON in data.json: {exc}"}), 500


@app.route("/", methods=["GET", "POST"])
def index():
    """Task 2: Render form and handle submission to MongoDB Atlas."""
    error = None
    form_data = {"name": "", "email": "", "message": ""}

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()
        form_data = {"name": name, "email": email, "message": message}

        if not name or not email or not message:
            error = "All fields (Name, Email, and Message) are required."
            return render_template("index.html", error=error, form_data=form_data), 400

        try:
            collection = get_collection()
            document = {
                "name": name,
                "email": email,
                "message": message,
                "submitted_at": datetime.now(timezone.utc).isoformat(),
            }
            collection.insert_one(document)
            return redirect(url_for("success"))
        except Exception as exc:
            error = f"Database error: {exc}"
            return render_template("index.html", error=error, form_data=form_data), 500

    return render_template("index.html", error=error, form_data=form_data)


@app.route("/success", methods=["GET"])
def success():
    """Displayed after a successful form submission."""
    return render_template("success.html")


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
