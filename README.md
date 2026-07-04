# 🎵 Music Recommendation System using Face Recognition

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-black?style=for-the-badge&logo=flask&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-Face%20Detection-green?style=for-the-badge&logo=opencv&logoColor=white)
![DeepFace](https://img.shields.io/badge/DeepFace-AI%20Recognition-orange?style=for-the-badge)
![YouTube](https://img.shields.io/badge/YouTube-Music%20Integration-red?style=for-the-badge&logo=youtube&logoColor=white)

*A real-time AI-powered system that recognizes your face, detects your emotion, and plays the perfect music — automatically.*

</div>

---

## 📖 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [How It Works](#-how-it-works)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Installation](#-installation)
- [Usage](#-usage)
- [Emotion-to-Music Mapping](#-emotion-to-music-mapping)
- [API Endpoints](#-api-endpoints)
- [Screenshots](#-screenshots)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🌟 Overview

The **Music Recommendation System using Face Recognition** is an intelligent web application that combines **computer vision**, **deep learning**, and **real-time emotion detection** to deliver a personalized music experience. 

The system uses your webcam to:
1. **Recognize who you are** using face recognition
2. **Detect your current emotion** using AI
3. **Automatically search and play** a matching YouTube song

---

## ✨ Features

- 🎭 **Real-time Emotion Detection** — Identifies 7 emotions: Happy, Sad, Angry, Fear, Disgust, Surprise, Neutral
- 👤 **Face Recognition** — Identifies registered users using DeepFace AI
- 🎵 **Smart Music Recommendations** — Automatically searches YouTube based on your mood
- 🌐 **Web-based Interface** — Runs in your browser, no desktop app needed
- 📷 **Live Camera Feed** — Captures frames directly from your webcam
- 📝 **User Registration** — Register your face for personalized recognition
- 🔄 **Cooldown System** — Prevents repeated song plays with a smart cooldown timer

---

## 🧠 How It Works

```
Webcam Feed
     │
     ▼
Face Detected?
     │
     ├── YES ──► DeepFace Verification ──► Known User? ──► Personalized Song
     │                                          │
     │                                          └── Unknown ──► Emotion-based Song
     │
     └── NO ──► Emotion-only Mode ──► FER Model ──► YouTube Search ──► Play Music
```

1. The browser captures a live frame from your webcam
2. The frame is sent to the Flask backend via API
3. **Face Recognition**: DeepFace compares the face against stored encodings
4. **Emotion Detection**: FER (with MTCNN) identifies the dominant emotion
5. The system searches YouTube using the emotion-mapped query
6. The recommended song is embedded and played in the browser

---

## 🛠 Tech Stack

| Category | Technology |
|---|---|
| **Backend** | Python, Flask |
| **Face Recognition** | DeepFace, face_recognition |
| **Emotion Detection** | FER (Facial Expression Recognition) with MTCNN |
| **Computer Vision** | OpenCV (cv2) |
| **Deep Learning** | TensorFlow |
| **Music Search** | YouTube Search Python (`youtubesearchpython`) |
| **Database** | SQLite |
| **Frontend** | HTML5, JavaScript (Webcam API) |

---

## 📁 Project Structure

```
music_face_recognition/
│
├── app.py                  # Main Flask application & API routes
├── emotion_detector.py     # FER-based emotion detection class
├── emotion_music_map.py    # Emotion → YouTube search query mapping
├── recognize_and_play.py   # Standalone face recognition + auto-play script
├── register_user.py        # Script to register new users' faces
├── train_encodings.py      # Train face encodings from registered photos
├── live_detection.py       # Live webcam detection script
├── run.py                  # Application launcher
├── simple_run.py           # Simplified runner script
│
├── requirements.txt        # Python dependencies
├── encodings.pickle        # Stored face encodings (auto-generated)
├── database.sqlite         # User preferences database (auto-generated)
│
├── faces/                  # Registered face images (auto-created)
├── static/                 # Static assets & captured frames
│   └── capture.png         # Last captured frame
│
└── templates/
    └── index.html          # Main web interface
```

---

## 🚀 Installation

### Prerequisites

- Python **3.8 or higher**
- A working **webcam**
- Internet connection (for YouTube search)
- pip (Python package manager)

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/Music_Recommendation_system_using_face_recognition.git
cd Music_Recommendation_system_using_face_recognition/music_face_recognition
```

### Step 2: Create a Virtual Environment (Recommended)

```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

> ⚠️ **Note:** Installing `face_recognition` requires `dlib`. On Windows, it is recommended to install a pre-built wheel:
> ```bash
> pip install cmake
> pip install dlib
> pip install face_recognition
> ```

### Step 4: Install Additional Dependencies

```bash
pip install flask deepface fer tensorflow
```

---

## 🎮 Usage

### 1. Register Your Face

Before using the system, register your face so it can recognize you:

```bash
python register_user.py
```

Follow the on-screen instructions to capture your face images.

### 2. Train Face Encodings

```bash
python train_encodings.py
```

This generates `encodings.pickle` used for recognition.

### 3. Run the Web Application

```bash
python app.py
```

Then open your browser and visit:
```
http://127.0.0.1:5000
```

### 4. (Optional) Run Standalone Recognition

To run the desktop-based recognition and auto-play:

```bash
python recognize_and_play.py
```

Press **`Q`** to quit the webcam window.

---

## 🎭 Emotion-to-Music Mapping

The system maps detected emotions to curated YouTube search queries:

| Emotion | Music Style |
|---|---|
| 😄 **Happy** | Happy upbeat Bollywood song |
| 😢 **Sad** | Heart touching sad emotional song |
| 😠 **Angry** | High energy rock metal song |
| 😨 **Fear** | Calm relaxing peaceful music |
| 🤢 **Disgust** | Motivational powerful anthem |
| 😲 **Surprise** | Exciting EDM dance track |
| 😐 **Neutral** | LoFi chill beats study music |

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Serve the main web interface |
| `POST` | `/capture` | Save a captured webcam frame |
| `POST` | `/api/recognize` | Recognize face from image (Base64) |
| `POST` | `/api/emotion` | Detect emotion & return YouTube recommendation |

### Example Request — Emotion Detection

```json
POST /api/emotion
Content-Type: application/json

{
  "image": "data:image/png;base64,..."
}
```

### Example Response

```json
{
  "emotion": "happy",
  "song": "Blinding Lights - The Weeknd",
  "video_url": "https://www.youtube.com/watch?v=xxxx",
  "video_id": "xxxx",
  "query": "Happy upbeat Bollywood song 2024"
}
```

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

1. Fork the repository
2. Create your feature branch: `git checkout -b feature/AmazingFeature`
3. Commit your changes: `git commit -m 'Add some AmazingFeature'`
4. Push to the branch: `git push origin feature/AmazingFeature`
5. Open a Pull Request

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**Sagar** — Built with ❤️ using Python & AI

---

<div align="center">
  <sub>⭐ If you found this project helpful, please give it a star!</sub>
</div>
