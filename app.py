import cv2
from utils.face_detector import FaceDetector
from utils.age_gender import AgeGenderDetector
from utils.emotion_detector import EmotionDetector
from utils.music import play_music
from datetime import datetime
from utils.analytics import Analytics
from utils.graph import EmotionGraph
from utils.recorder import VideoRecorder
from utils.voice import VoiceAssistant
from utils.chatbot import MoodChatbot
from utils.draw_ui import DrawUI
import os

SCREENSHOT_DIR = "screenshots"

if not os.path.exists(SCREENSHOT_DIR):
    os.makedirs(SCREENSHOT_DIR)

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Cannot open webcam.")
    exit()

face_detector = FaceDetector()
age_gender = AgeGenderDetector()
emotion_detector = EmotionDetector()
analytics = Analytics()
graph = EmotionGraph()
recorder = VideoRecorder()
voice = VoiceAssistant()
chatbot = MoodChatbot()
cv2.namedWindow("AI Face Analytics", cv2.WINDOW_NORMAL)
cv2.resizeWindow("AI Face Analytics", 1280, 720)

current_emotion = "Unknown"
emotion = "Unknown"
age = "-"
gender = "-"
conf = 0.0
ai_message = "No face detected."
people = []

while True:

    ret, frame = cap.read()
    people.clear()

    if not ret:
        print("Failed to grab frame.")
        break

    faces = face_detector.detect(frame)

    for (x, y, w, h) in faces:

        x = max(0, x)
        y = max(0, y)

        x2 = min(x + w, frame.shape[1])
        y2 = min(y + h, frame.shape[0])

        face = frame[y:y2, x:x2]

        DrawUI.draw_face(
            frame,
            x,
            y,
            x2,
            y2
        )

        DrawUI.draw_labels(
            frame,
            x,
            y,
            gender,
            age,
            emotion,
            conf
        )

        if face.size == 0:
            continue

        try:
            # -------- Age & Gender --------
            age_face = cv2.resize(face, (227, 227))
            age, gender = age_gender.predict(age_face)

            # -------- Emotion --------
            emotion, conf = emotion_detector.predict(face)
            current_emotion = emotion
            people.append(
                {
                    "age":age,
                    "gender":gender,
                    "emotion":emotion,
                    "conf":conf
                }
            )

            # -------- Voice Assistant --------
            voice.speak(current_emotion)

            # -------- Chatbot --------
            ai_message = chatbot.get_response(current_emotion)

            # -------- Save Analytics --------
            analytics.save(
                age,
                gender,
                emotion,
                conf
            )

        except Exception as e:
            print("Prediction Error:", e)

    

    # ==========================
    # End of Face Detection Loop
    # ==========================

    # -----------------------------
    # Video Recorder
    # -----------------------------
    recorder.write(frame)

    if recorder.recording:

        cv2.circle(
            frame,
            (frame.shape[1]-30,30),
            10,
            (0,0,255),
            -1
        )

        cv2.putText(
            frame,
            "REC",
            (frame.shape[1]-90,35),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0,0,255),
            2
        )

    DrawUI.draw_face(
        frame,
        x,
        y,
        x2,
        y2
    )
    

    DrawUI.draw_labels(
        frame,
        x,
        y,
        gender,
        age,
        emotion,
        conf
    )

    if people: 
        main=max(people,key=lambda x:x['conf'])
        DrawUI.draw_dashboard(
            frame,
            main["emotion"],
            main["age"],
            main["gender"],
            main["conf"],
            chatbot.get_response(main["emotion"]),recorder.recording,len(people)
        )

    else:
        DrawUI.draw_dashboard(
            frame,
            "No face detected.",
            "-",
            "-",
            0.0,
            "No face detected.",recorder.recording,0
        )

    cv2.imshow("AI Face Analytics", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('m'):
        play_music(current_emotion)

    elif key == ord('s'):

        filename = datetime.now().strftime("capture_%Y%m%d_%H%M%S.jpg")

        filepath = os.path.join(SCREENSHOT_DIR, filename)

        cv2.imwrite(filepath, frame)

        print(f"Screenshot saved: {filepath}")
    
    elif key == ord('c'):

        voice.engine.say(ai_message)
        voice.engine.runAndWait()
    
    elif key == ord('v'):

        voice.speak(current_emotion)

    elif key == ord('r'):

        if recorder.recording:

            recorder.stop()

        else:

            recorder.start(frame)

    elif key == ord('h'):

        print("""
    ================ HELP ================

    M : Music Recommendation
    S : Save Screenshot
    R : Record Video
    G : Analytics Graph
    V : Voice Assistant
    C : AI Chatbot
    Q : Quit

    ======================================
    """)
    elif key == ord('g'):

        graph.show()

    elif key == ord('q') or key == 27:
        break

cap.release()
cv2.destroyAllWindows()