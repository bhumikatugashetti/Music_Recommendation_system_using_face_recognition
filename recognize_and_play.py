import os
import time
import pickle
import sqlite3
import webbrowser
import numpy as np
import face_recognition
import cv2
from youtubesearchpython import VideosSearch

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ENC_PATH = os.path.join(BASE_DIR, "encodings.pickle")
DB_PATH = os.path.join(BASE_DIR, "database.sqlite")

with open(ENC_PATH, "rb") as f:
    data = pickle.load(f)

known_encodings = data["encodings"]
known_names = data["names"]

def get_song(name):
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute("SELECT preferred_song_query FROM users WHERE name=?", (name,))
    row = cur.fetchone()
    return row[0] if row else None

def youtube_search(query):
    result = VideosSearch(query, limit=1).result()
    vid = result["result"][0]
    return f"https://www.youtube.com/watch?v={vid['id']}"

cap = cv2.VideoCapture(0)
last_played = {}
cooldown = 10

print("Press Q to quit")

while True:
    ret, frame = cap.read()
    small = cv2.resize(frame, (0,0), fx=0.25, fy=0.25)
    rgb = small[:, :, ::-1]

    locations = face_recognition.face_locations(rgb)
    encodings = face_recognition.face_encodings(rgb, locations)

    for enc, loc in zip(encodings, locations):
        matches = face_recognition.compare_faces(known_encodings, enc)
        name = "Unknown"

        distances = face_recognition.face_distance(known_encodings, enc)
        if len(distances) > 0:
            idx = np.argmin(distances)
            if matches[idx]:
                name = known_names[idx]

        top, right, bottom, left = [v*4 for v in loc]
        cv2.rectangle(frame, (left,top), (right,bottom), (0,255,0), 2)
        cv2.putText(frame, name, (left, top-5), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0),2)

        if name != "Unknown":
            now = time.time()
            if now - last_played.get(name, 0) > cooldown:
                song = get_song(name)
                url = youtube_search(song)
                print(f"Playing: {song}")
                webbrowser.open(url)
                last_played[name] = now

    cv2.imshow("Recognition", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

