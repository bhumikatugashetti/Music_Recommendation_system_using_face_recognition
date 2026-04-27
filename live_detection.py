import cv2
from emotion_detector import EmotionDetector
from emotion_music_map import get_song
import webbrowser

detector = EmotionDetector()
cap = cv2.VideoCapture(0)
last_emotion = None

while True:
    ret, frame = cap.read()
    if not ret:
        break

    emotion = detector.get_emotion(frame)
    
    if emotion:
        cv2.putText(frame, f"Emotion: {emotion}", (30, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        # Play song only if new emotion detected
        if emotion != last_emotion:
            song = get_song(emotion)
            print(f"Playing: {song}")
            webbrowser.open(f"https://www.youtube.com/results?search_query={song}")
            last_emotion = emotion

    cv2.imshow("Live Emotion Detection", frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
