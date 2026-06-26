from flask import Flask, render_template, request, jsonify
import requests
import time
from datetime import datetime
import json
import os

app = Flask(__name__)

# File to save history permanently
HISTORY_FILE = "tracker_history.json"

def load_history():
    """Load history from file if it exists."""
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r") as f:
            return json.load(f)
    return []

def save_history(history):
    """Save history to file."""
    with open(HISTORY_FILE, "w") as f:
        json.dump(history, f, indent=2)

def check_url(url):
    """Check if a URL is up or down and measure response time."""
    # Add https:// if missing
    if not url.startswith("http://") and not url.startswith("https://"):
        url = "https://" + url

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        start = time.time()
        response = requests.get(url, timeout=5)
        end = time.time()

        response_time = round((end - start) * 1000, 2)

        if response.status_code < 400:
            status = "UP"
        else:
            status = "DOWN"

    except requests.exceptions.ConnectionError:
        status = "DOWN"
        response_time = None
    except requests.exceptions.Timeout:
        status = "TIMEOUT"
        response_time = None
    except requests.exceptions.InvalidURL:
        status = "INVALID URL"
        response_time = None
    except Exception:
        status = "ERROR"
        response_time = None

    return {
        "url": url,
        "status": status,
        "response_time": response_time,
        "timestamp": timestamp
    }

@app.route("/")
def index():
    """Serve the main page."""
    history = load_history()
    return render_template("index.html", history=history)

@app.route("/check", methods=["POST"])
def check():
    """Check all URLs submitted by the user."""
    data = request.get_json()
    urls = data.get("urls", [])

    if not urls:
        return jsonify({"error": "No URLs provided"}), 400

    results = []
    history = load_history()

    for url in urls:
        url = url.strip()
        if not url:
            continue
        result = check_url(url)
        results.append(result)
        # Save each result to history
        history.insert(0, result)  # newest first

    # Keep only last 50 entries
    history = history[:50]
    save_history(history)

    return jsonify({"results": results, "history": history})

if __name__ == "__main__":
    app.run(debug=True)