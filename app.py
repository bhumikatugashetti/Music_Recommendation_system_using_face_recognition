from flask import Flask, render_template, request, jsonify
import base64
import cv2
import numpy as np
import os
import webbrowser
from deepface import DeepFace
from emotion_music_map import search_youtube
from emotion_detector import EmotionDetector

# Initialize EmotionDetector globally to load model once
emotion_detector = EmotionDetector()

app = Flask(__name__)

# Folder for registered faces
app.config['UPLOAD_FOLDER'] = "faces"
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs("static", exist_ok=True)

# Recognition threshold (lower = stricter)
VERIFY_THRESHOLD = 0.35

def b64_to_cv2(img_b64):
    """Convert base64 image to OpenCV format"""
    img_data = img_b64.split(",")[1] if "," in img_b64 else img_b64
    decoded = base64.b64decode(img_data)
    np_arr = np.frombuffer(decoded, np.uint8)
    img = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)
    return img

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/capture", methods=["POST"])
def capture():
    """Save captured frame from browser to static folder"""
    data = request.json.get("image")
    if not data:
        return "no image", 400
    img = b64_to_cv2(data)
    cv2.imwrite("static/capture.png", img)
    return "saved"

@app.route("/api/recognize", methods=["POST"])
def api_recognize():
    """Recognize face from captured frame"""
    data = request.json.get("image")
    if not data:
        return jsonify({"error": "no image"}), 400

    img = b64_to_cv2(data)
    best_name = "Unknown"
    best_score = None

    for fname in os.listdir(app.config['UPLOAD_FOLDER']):
        path = os.path.join(app.config['UPLOAD_FOLDER'], fname)
        try:
            # DeepFace.verify returns distance metric
            res = DeepFace.verify(img1_path=img, img2_path=path, enforce_detection=False)
            dist = float(res.get("distance", 1.0))
            if best_score is None or dist < best_score:
                best_score = dist
                if dist <= VERIFY_THRESHOLD:
                    best_name = os.path.splitext(fname)[0]
                else:
                    best_name = "Unknown"
        except:
            continue

    return jsonify({"name": best_name, "distance": best_score if best_score is not None else None})

@app.route("/api/emotion", methods=["POST"])
def api_emotion():
    """Detect emotion and search YouTube for song"""
    data = request.json.get("image")
    if not data:
        return jsonify({"error": "no image"}), 400

    img = b64_to_cv2(data)
    # Use the dedicated EmotionDetector class
    try:
        # Initialize detector if not already done (or do it globally)
        # Doing it here might be slow if it reloads model every time, 
        # but app.py reloads on change anyway. 
        # Better: use a global instance if possible, but for now let's instantiate.
        # Actually, let's use a global instance to avoid reloading model.
        # See global initialization below.
        emotion = emotion_detector.detect_emotion(img)
    except Exception as e:
        print(f"Emotion detection error: {e}")
        emotion = "neutral"

    # Search YouTube for music
    video_info = search_youtube(emotion)

    return jsonify({
        "emotion": emotion,
        "song": video_info['title'],
        "video_url": video_info['url'],
        "video_id": video_info['id'],
        "query": video_info['query']
    })

if __name__ == "__main__":
    print("Flask server running on http://127.0.0.1:5000")
    app.run(debug=True)
