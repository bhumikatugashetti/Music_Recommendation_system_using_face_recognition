# register_user.py
import os
import cv2
import sqlite3
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FACES_DIR = os.path.join(BASE_DIR, "faces")
DB_PATH = os.path.join(BASE_DIR, "database.sqlite")

os.makedirs(FACES_DIR, exist_ok=True)

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE,
            preferred_song_query TEXT
        )
    ''')
    conn.commit()
    conn.close()

def register(name, song_query, num_images=10):
    person_dir = os.path.join(FACES_DIR, name)
    os.makedirs(person_dir, exist_ok=True)

    cap = cv2.VideoCapture(0)
    print("Press 'c' to capture an image, 'q' to finish.")
    count = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Camera not available")
            break
        cv2.putText(frame, f"{name} - images: {count}/{num_images}", (10,30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0), 2)
        cv2.imshow("Register - Press c to capture", frame)
        key = cv2.waitKey(1) & 0xFF
        if key == ord('c'):
            fname = os.path.join(person_dir, f"{int(datetime.now().timestamp())}_{count}.jpg")
            cv2.imwrite(fname, frame)
            print("Saved", fname)
            count += 1
            if count >= num_images:
                print("Captured required images.")
                break
        elif key == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

    # save to db
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    try:
        cur.execute("INSERT OR REPLACE INTO users (name, preferred_song_query) VALUES (?, ?)",
                    (name, song_query))
        conn.commit()
    except Exception as e:
        print("DB error:", e)
    finally:
        conn.close()

if __name__ == "__main__":
    init_db()
    name = input("Enter user name (no spaces recommended): ").strip()
    song_query = input("Enter preferred song or artist (or full YouTube URL): ").strip()
    register(name, song_query, num_images=8)
    print("Done. Run train_encodings.py next.")
