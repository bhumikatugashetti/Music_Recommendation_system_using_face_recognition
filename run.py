import cv2
from emotion_detector import EmotionDetector
import webbrowser
from emotion_music_map import search_youtube

detector = EmotionDetector()

cap = cv2.VideoCapture(0)
last_emotion = ""

print("Press 'q' to quit")
print("Emotion detection will automatically open YouTube music videos")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    emotion = detector.detect_emotion(frame)

    cv2.putText(frame, f"Emotion: {emotion}", (30, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    # Open YouTube video when emotion changes
    if emotion != last_emotion and emotion:
        print(f"Detected emotion: {emotion}")
        video_info = search_youtube(emotion)
        print(f"Opening YouTube: {video_info['title']}")
        try:
            webbrowser.open(video_info['url'])
        except Exception as e:
            print(f"Error opening browser: {e}")
        last_emotion = emotion

    cv2.imshow("Emotion Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):  # press Q to exit
        break

cap.release()
cv2.destroyAllWindows()

