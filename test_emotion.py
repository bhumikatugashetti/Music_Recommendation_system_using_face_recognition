from emotion_detector import EmotionDetector
import cv2
import numpy as np

def test_emotion_detection():
    print("Initializing EmotionDetector...")
    detector = EmotionDetector()
    
    # Create a dummy image (black square) just to test the pipeline doesn't crash
    # In a real scenario, we'd need a face image, but this tests the import and method call.
    dummy_image = np.zeros((480, 640, 3), dtype=np.uint8)
    
    print("Testing detection on dummy image (expecting neutral or no face)...")
    emotion = detector.detect_emotion(dummy_image)
    print(f"Result: {emotion}")
    
    print("Emotion detection test passed (pipeline works).")

if __name__ == "__main__":
    test_emotion_detection()
