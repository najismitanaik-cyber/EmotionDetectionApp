# pylint: disable=import-error
# python -m pylint server.py"""Flask server for Emotion Detection API."""
"""Flask server for Emotion Detection API."""

from flask import Flask, request, jsonify
from emotion_detection import emotion_detector

app = Flask(__name__)

@app.route("/emotion", methods=["GET"])
def detect_emotion():
    """API endpoint to detect emotion from input text."""
    text = request.args.get("text")

    if not text or text.strip() == "":
        return jsonify({"error": "Invalid input"}), 400

    result = emotion_detector(text)
    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)

