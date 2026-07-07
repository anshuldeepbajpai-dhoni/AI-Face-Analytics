# 🎭 AI Face Analytics & Mood-Based Music Recommendation System

An intelligent Computer Vision application built using **Python, OpenCV, MediaPipe, ONNX Runtime, and Deep Learning** that detects faces in real-time and predicts **Age, Gender, and Emotion**. Based on the detected emotion, the system recommends music playlists and provides an interactive user experience.

---

## 🚀 Features

- 👤 Real-time Face Detection
- 😀 Emotion Recognition
- 👨 Age Prediction
- 🚻 Gender Prediction
- 📊 Emotion Confidence Score
- 🎵 Mood-Based Music Recommendation
- 📸 Screenshot Capture
- 🖥️ Live Webcam Processing
- ⌨️ Keyboard Shortcuts
- 🧠 ONNX Deep Learning Model
- ⚡ Fast Inference using OpenCV + ONNX Runtime
- 👥 Multiple Face Support

---

## 🛠️ Technologies Used

- Python 3.11
- OpenCV
- MediaPipe
- ONNX Runtime
- NumPy
- Caffe Models
- Deep Learning
- Computer Vision

---

## Download Pre-trained Models

Due to GitHub file size limitations, the AI models are not included in this repository.

Place the following files inside the `models/` folder:

- age_net.caffemodel
- gender_net.caffemodel
- emotion.onnx
- age_deploy.prototxt
- gender_deploy.prototxt

## 📂 Project Structure

```text
AI_Face_Analytics/
│
├── app.py
├── requirements.txt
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
│   ├── music.py
│   └── draw.py
│
├── screenshots/
│
└── README.md
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/yourusername/AI_Face_Analytics.git
```

Move to the project folder

```bash
cd AI_Face_Analytics
```

Create a virtual environment

```bash
python -m venv venv
```

Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python app.py
```

---

## 🎮 Keyboard Controls

| Key | Function |
|------|----------|
| M | Open Mood-Based Music Recommendation |
| S | Save Screenshot |
| Q | Quit Application |
| ESC | Exit Application |

---

## 🎵 Mood-Based Music Recommendation

The application recommends music playlists according to the detected facial emotion.

| Emotion | Suggested Playlist |
|----------|-------------------|
| 😀 Happy | Happy Hits |
| 😐 Neutral | Lo-Fi Beats |
| 😢 Sad | Relaxing Acoustic |
| 😠 Angry | Rock / Metal |
| 😨 Fear | Calm Instrumental |
| 😲 Surprise | Trending Songs |
| 🤢 Disgust | Chill Playlist |
| 😒 Contempt | Lo-Fi Playlist |

---

## 📸 Screenshots

All captured screenshots are automatically saved inside the **screenshots/** folder with timestamp-based filenames.

Example

```
capture_20260707_214530.jpg
```

---

## 📈 Future Improvements

- Spotify API Integration
- YouTube Playlist Integration
- Emotion Analytics Dashboard
- Emotion History Graph
- CSV Export
- Video Recording
- AI Voice Assistant
- AI Chatbot
- Streamlit Dashboard
- Cloud Deployment

---

## 💡 Applications

- Smart Music Recommendation
- Mental Wellness Monitoring
- Human Emotion Analysis
- AI-based Entertainment Systems
- Smart Kiosks
- Educational AI Projects
- Research in Affective Computing

---

## 👨‍💻 Author

**Anshul Deep Bajpai**

B.Tech CSE (AI & ML)

GitHub: https://github.com/anshuldeepbajpai-dhoni

---

## ⭐ If you found this project useful

Please consider giving this repository a ⭐ on GitHub.

It helps support future development and encourages more open-source AI projects.