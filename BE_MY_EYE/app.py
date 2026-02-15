"""
Be My Eye - Web application
Frontend and backend on same IP and port
"""

import os
from flask import Flask, jsonify, request, render_template
from vision import describe_image   # your AI function

# ------------------------------------------------------------------
# Config
# ------------------------------------------------------------------
HOST = "127.0.0.1"
PORT = 5000

APP_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(APP_DIR, "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app = Flask(__name__, template_folder="templates")


# ------------------------------------------------------------------
# Frontend Route
# ------------------------------------------------------------------
@app.route("/")
def home():
    return render_template("index.html")


# ------------------------------------------------------------------
# Scan API (called by fetch('/scan'))
# ------------------------------------------------------------------
@app.route("/scan", methods=["POST"])
def scan():
    try:
        if "image" not in request.files:
            return jsonify({"ok": False, "error": "No image received."})

        image = request.files["image"]

        if image.filename == "":
            return jsonify({"ok": False, "error": "Invalid image file."})

        image_path = os.path.join(UPLOAD_FOLDER, "captured.jpg")
        image.save(image_path)

        # ---- AI Description ----
        description = describe_image(image_path)

        return jsonify({
            "ok": True,
            "description": description
        })

    except Exception as e:
        return jsonify({
            "ok": False,
            "error": str(e)
        })


if __name__ == "__main__":
    app.run(host=HOST, port=PORT, debug=True)
