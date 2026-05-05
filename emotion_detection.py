"""Module for detecting emotions from text."""

def emotion_detector(text):
    """Return emotion scores and dominant emotion for input text."""

    if text.strip() == "":
        return {
            "anger": None,
            "disgust": None,
            "fear": None,
            "joy": None,
            "sadness": None,
            "dominant_emotion": None
        }

    text_lower = text.lower()

    if "happy" in text_lower:
        emotions = {"anger": 0.1, "disgust": 0.0, "fear": 0.1, "joy": 0.7, "sadness": 0.1}
    elif "sad" in text_lower:
        emotions = {"anger": 0.1, "disgust": 0.0, "fear": 0.1, "joy": 0.1, "sadness": 0.7}
    else:
        emotions = {"anger": 0.1, "disgust": 0.0, "fear": 0.1, "joy": 0.3, "sadness": 0.3}

    dominant = max(emotions, key=emotions.get)

    return {
        "anger": emotions["anger"],
        "disgust": emotions["disgust"],
        "fear": emotions["fear"],
        "joy": emotions["joy"],
        "sadness": emotions["sadness"],
        "dominant_emotion": dominant
    } 