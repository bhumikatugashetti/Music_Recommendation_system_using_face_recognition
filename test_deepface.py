from deepface import DeepFace
import cv2
import numpy as np

# Create a dummy black image (or noise) just to see if the function runs without crashing
# DeepFace might complain no face is found, which is expected.
img = np.zeros((500, 500, 3), dtype=np.uint8)

print("Testing DeepFace import...")
try:
    print("DeepFace imported successfully.")
    print("Attempting analysis on dummy image...")
    # This should return "neutral" or throw an error about no face, but not crash the script
    analysis = DeepFace.analyze(img_path=img, actions=['emotion'], enforce_detection=False, detector_backend='opencv')
    print(f"Analysis result: {analysis}")
    print("DeepFace seems to be working.")
except Exception as e:
    print(f"DeepFace error: {e}")
