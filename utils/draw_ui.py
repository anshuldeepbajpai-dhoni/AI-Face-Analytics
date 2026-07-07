import cv2


class DrawUI:

    @staticmethod
    def draw_face(frame, x, y, x2, y2):

        cv2.rectangle(
            frame,
            (x, y),
            (x2, y2),
            (0, 255, 0),
            2
        )


    @staticmethod
    def draw_labels(frame, x, y, gender, age, emotion, conf):

        cv2.putText(
            frame,
            f"{gender} | {age}",
            (x, y - 35),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 255),
            2
        )

        cv2.putText(
            frame,
            f"{emotion} ({conf*100:.1f}%)",
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )


    @staticmethod
    def draw_dashboard(
            frame,
            emotion,
            age,
            gender,
            conf,
            ai_message,
            recording,
            total_faces
            ):

        h, w = frame.shape[:2]

        # ---------------- Bottom Bar ----------------
        bar_height = 170

        cv2.rectangle(
            frame,
            (0, h-bar_height),
            (w, h),
            (25,25,25),
            -1
        )

        cv2.line(
            frame,
            (0, h-bar_height),
            (w, h-bar_height),
            (80,80,80),
            2
        )

        #------------------ Row 1 ------------------
        col1 = 20
        col2 = w // 2

        y = h - 115

        cv2.putText(frame,f"Mood : {emotion}",(col1,y),
                    cv2.FONT_HERSHEY_SIMPLEX,0.7,(0,255,0),2)

        cv2.putText(frame,f"Age : {age}",(col2,y),
                    cv2.FONT_HERSHEY_SIMPLEX,0.7,(255,255,255),2)
        
        #------------------ Row 2 ------------------
        y += 35

        cv2.putText(frame,f"Gender : {gender}",(col1,y),
                    cv2.FONT_HERSHEY_SIMPLEX,0.7,(255,255,255),2)

        cv2.putText(frame,f"Conf : {conf*100:.1f}%",(col2,y),
                    cv2.FONT_HERSHEY_SIMPLEX,0.7,(0,255,255),2)
    
        #------------------ Row 3 ------------------
        y += 35

        cv2.putText(frame,f"Faces : {total_faces}",(col1,y),
                    cv2.FONT_HERSHEY_SIMPLEX,0.7,(255,200,0),2)

        cv2.putText(frame,f"AI : {ai_message}",(col2,y),
                    cv2.FONT_HERSHEY_SIMPLEX,0.6,(255,255,255),2)
        
        #------------------ Row 4 ------------------
        y += 40

        keys = "M Music | S Shot | R Record | G Graph | V Voice | C Speak | Q Exit"

        cv2.putText(
            frame,
            keys,
            (20,y),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (255,255,0),
            2
        )

        # ---------------- Recording ----------------
        if recording:

            cv2.circle(
                frame,
                (w-25, 25),
                10,
                (0,0,255),
                -1
            )

            cv2.putText(
                frame,
                "REC",
                (w-75, 32),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.65,
                (0,0,255),
                2,
                cv2.LINE_AA
            )