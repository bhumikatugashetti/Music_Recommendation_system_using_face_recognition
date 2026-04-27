from fer import FER
import cv2
import numpy as np

class EmotionDetector:
    def __init__(self):
        # Initialize the FER detector with MTCNN for better accuracy
        # This might be slower than Haar Cascade but results are usually better
        try:
            self.detector = FER(mtcnn=True)
        except Exception as e:
            print(f"Warning: Could not load MTCNN, falling back to default: {e}")
            self.detector = FER()

    def detect_emotion(self, frame):
        """
        Detects the dominant emotion in the given frame.
        Args:
            frame: numpy array (image)
        Returns:
            str: dominant emotion or 'neutral'
        """
        try:
            # FER expects RGB usually, but works with BGR too often. 
            # Let's ensure it's RGB as that's standard for these models.
            # If frame is BGR (OpenCV default), convert it.
            # However, we don't know for sure if input is BGR or RGB here without context,
            # but usually cv2 reads BGR.
            
            # FER detect_emotions returns a list of dictionaries
            top_emotion, score = self.detector.top_emotion(frame)
            
            if top_emotion:
                print(f"Detected: {top_emotion} (Score: {score})")
                return top_emotion
            else:
                return "neutral"

        except Exception as e:
            print(f"Error in detect_emotion: {e}")
            return "neutral"
