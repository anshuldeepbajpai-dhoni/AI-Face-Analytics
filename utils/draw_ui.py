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
            recording):

        h, w = frame.shape[:2]

        # ---------------- Bottom Bar ----------------
        bar_height = 120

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

        # ---------------- Row 1 ----------------
        y = h - 80

        section = w // 4

        cv2.putText(
            frame,
            f"MOOD : {emotion}",
            (20, y),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.75,
            (0,255,0),
            2,
            cv2.LINE_AA
        )

        cv2.putText(
            frame,
            f"AGE : {age}",
            (section + 20, y),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.75,
            (255,255,255),
            2,
            cv2.LINE_AA
        )

        cv2.putText(
            frame,
            f"GENDER : {gender}",
            (2 * section + 20, y),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.75,
            (255,255,255),
            2,
            cv2.LINE_AA
        )

        cv2.putText(
            frame,
            f"CONF : {conf*100:.1f}%",
            (3 * section + 20, y),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.75,
            (0,255,255),
            2,
            cv2.LINE_AA
        )

        # ---------------- Row 2 ----------------
        cv2.putText(
            frame,
            f"AI : {ai_message}",
            (20, h-45),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.60,
            (255,255,255),
            2
        )
        # ---------------- Row 3 ----------------

        y1 = h - 18
        y2 = h - 45

        section = w // 4

        # -------- First Row --------
        cv2.putText(
            frame,
            "[M] Music",
            (20, y2),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (0,255,255),
            2,
            cv2.LINE_AA
        )

        cv2.putText(
            frame,
            "[S] Screenshot",
            (section, y2),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (0,255,255),
            2,
            cv2.LINE_AA
        )

        cv2.putText(
            frame,
            "[R] Record",
            (2*section, y2),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (0,255,255),
            2,
            cv2.LINE_AA
        )

        cv2.putText(
            frame,
            "[G] Graph",
            (3*section, y2),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (0,255,255),
            2,
            cv2.LINE_AA
        )

        # -------- Second Row --------
        cv2.putText(
            frame,
            "[V] Voice",
            (20, y1),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (255,255,255),
            2,
            cv2.LINE_AA
        )

        cv2.putText(
            frame,
            "[C] Speak",
            (section, y1),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (255,255,255),
            2,
            cv2.LINE_AA
        )

        cv2.putText(
            frame,
            "[Q] Exit",
            (2*section, y1),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            (255,255,255),
            2,
            cv2.LINE_AA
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