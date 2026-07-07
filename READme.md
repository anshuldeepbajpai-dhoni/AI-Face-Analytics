# 🤖 AI Face Analytics System

An advanced real-time AI-powered Face Analytics application built using OpenCV, ONNX Runtime, and Python. The system detects faces from a webcam and predicts **Age**, **Gender**, and **Emotion** while providing mood-based recommendations, analytics, screenshots, and recording capabilities.

---

## ✨ Features

### 👤 Face Analytics
- Real-time Face Detection
- Age Prediction
- Gender Prediction
- Emotion Detection
- Emotion Confidence Score
- Multiple Face Detection

### 🎵 Smart Features
- Mood-Based Music Recommendation
- AI Mood Assistant
- Voice Assistant
- Emotion Analytics
- Emotion History Logging

### 📊 Analytics
- Emotion History (CSV)
- Emotion Distribution Graph
- Mood Tracking

### 📸 Utilities
- Screenshot Capture
- Video Recording
- Recording Indicator
- Modern Bottom Dashboard UI

---

## 🛠 Tech Stack

- Python 3.11.9
- OpenCV
- ONNX Runtime
- MediaPipe
- NumPy
- Pandas
- Matplotlib

---

## 📂 Project Structure

```text
AI_Face_Analytics/
│
├── app.py
├── requirements.txt
├── README.md
│
├── models/
│   ├── emotion.onnx
│   ├── age_net.caffemodel
│   ├── gender_net.caffemodel
│   ├── age_deploy.prototxt
│   └── gender_deploy.prototxt
│
├── utils/
│   ├── face_detector.py
│   ├── age_gender.py
│   ├── emotion_detector.py
│   ├── analytics.py
│   ├── music.py
│   ├── recorder.py
│   ├── graph.py
│   ├── voice.py
│   ├── chatbot.py
│   ├── draw_ui.py
│   └── keyboard.py
│
├── history/
│   ├── mood_history.csv
│   └── videos/
│
├── screenshots/
│
└── assets/
```

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/anshuldeepbajpai-dhoni/AI-Face-Analytics.git
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it:

### Windows

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the project:

```bash
python app.py
```

---

## ⌨ Keyboard Shortcuts

| Key | Action |
|-----|--------|
| M | Music Recommendation |
| S | Save Screenshot |
| R | Start/Stop Recording |
| G | Show Emotion Analytics |
| V | Voice Assistant |
| C | Speak AI Suggestion |
| Q | Exit Application |

---

## 📸 Output

- Face Detection
- Age Prediction
- Gender Prediction
- Emotion Prediction
- AI Suggestions
- Emotion Confidence
- Screenshot Capture
- Video Recording
- Analytics Dashboard

---

## 📈 Future Improvements

- Face Recognition
- Attendance System
- Emotion Timeline
- Streamlit Dashboard
- Database Integration
- Cloud Deployment
- AI Chat Assistant
- Dark/Light Theme

---

## 👨‍💻 Developer

**Anshul Deep Bajpai**

AI & ML Enthusiast

GitHub: https://github.com/anshuldeepbajpai-dhoni

---

## ⭐ If you like this project

Give this repository a ⭐ on GitHub.