import os
import pickle
import cv2
import face_recognition

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FACES_DIR = os.path.join(BASE_DIR, "faces")
ENC_PATH = os.path.join(BASE_DIR, "encodings.pickle")

known_encodings = []
known_names = []

for person in os.listdir(FACES_DIR):
    person_dir = os.path.join(FACES_DIR, person)
    for img_name in os.listdir(person_dir):
        img_path = os.path.join(person_dir, img_name)
        img = cv2.imread(img_path)
        rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        boxes = face_recognition.face_locations(rgb)
        encs = face_recognition.face_encodings(rgb, boxes)

        if len(encs) > 0:
            known_encodings.append(encs[0])
            known_names.append(person)

data = {"encodings": known_encodings, "names": known_names}

with open(ENC_PATH, "wb") as f:
    pickle.dump(data, f)

print("Encodings saved successfully!")
