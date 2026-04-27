import cv2
from deepface import DeepFace

def main():
    # Initialize webcam
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return

    print("Press 'q' to quit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error: Failed to capture frame.")
            break

        try:
            # Analyze emotions using DeepFace
            result = DeepFace.analyze(frame, actions=['emotion'], enforce_detection=False)

            # Extract dominant emotion
            # DeepFace.analyze returns a list of dicts if multiple faces, or a dict if one (depending on version/params)
            # But with enforce_detection=False and recent versions, it returns a list.
            if isinstance(result, list):
                dominant_emotion = result[0]['dominant_emotion']
            else:
                dominant_emotion = result['dominant_emotion']

            # Display emotion on the frame
            cv2.putText(frame, f"Emotion: {dominant_emotion}",
                        (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        except Exception as e:
            print(f"Analysis error: {e}")

        # Show the video feed
        cv2.imshow("Emotion Detection", frame)

        # Exit on pressing 'q'
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
