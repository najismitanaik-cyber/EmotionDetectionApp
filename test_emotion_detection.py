from emotion_detection import emotion_detector

def test_joy():
    result = emotion_detector("I am happy")
    assert result["dominant_emotion"] == "joy"

def test_sadness():
    result = emotion_detector("I am sad")
    assert result["dominant_emotion"] == "sadness"

def test_empty():
    result = emotion_detector("")
    assert result["dominant_emotion"] is None