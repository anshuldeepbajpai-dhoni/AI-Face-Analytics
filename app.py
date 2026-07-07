import cv2
from utils.face_detector import FaceDetector
from utils.age_gender import AgeGenderDetector
from utils.emotion_detector import EmotionDetector
from utils.music import play_music
from datetime import datetime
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

while True:

    ret, frame = cap.read()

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

        if face.size == 0:
            continue

        try:
            # -------- Age & Gender --------
            age_face = cv2.resize(face, (227, 227))
            age, gender = age_gender.predict(age_face)

            # -------- Emotion --------
            emotion, conf = emotion_detector.predict(face)
            current_emotion = emotion

            # -------- Draw Rectangle --------
            cv2.rectangle(
                frame,
                (x, y),
                (x2, y2),
                (0, 255, 0),
                2
            )

            # -------- Age & Gender --------
            cv2.putText(
                frame,
                f"{gender} {age}",
                (x, y - 35),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 255),
                2
            )

            # -------- Emotion --------
            cv2.putText(
                frame,
                f"{emotion} ({conf:.2f})",
                (x, y - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )
            cv2.putText(
                frame,
                f"Press M : Music",
                (20,35),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255,255,255),
                2
            )

            cv2.putText(
                frame,
                f"Press S : Screenshot",
                (20,65),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255,255,255),
                2
            )

            cv2.putText(
                frame,
                f"Press Q : Exit",
                (20,95),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255,255,255),
                2
            )
        

        except Exception as e:
            print("Prediction Error:", e)
    

    cv2.imshow("AI Face Analytics", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('m'):
        play_music(current_emotion)

    elif key == ord('s'):

        filename = datetime.now().strftime("capture_%Y%m%d_%H%M%S.jpg")

        filepath = os.path.join(SCREENSHOT_DIR, filename)

        cv2.imwrite(filepath, frame)

        print(f"Screenshot saved: {filepath}")

    elif key == ord('q') or key == 27:
        break

    # Press Q or ESC to Exit
    if key == ord('q') or key == 27:
        break

cap.release()
cv2.destroyAllWindows()