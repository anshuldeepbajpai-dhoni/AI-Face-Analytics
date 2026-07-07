import cv2
import os
from datetime import datetime


class VideoRecorder:

    def __init__(self):

        self.recording = False
        self.writer = None

        self.folder = "history/videos"

        if not os.path.exists(self.folder):
            os.makedirs(self.folder)

    def start(self, frame):

        if self.recording:
            return

        h, w = frame.shape[:2]

        filename = datetime.now().strftime(
            "record_%Y%m%d_%H%M%S.mp4"
        )

        filepath = os.path.join(
            self.folder,
            filename
        )

        fourcc = cv2.VideoWriter_fourcc(*'mp4v')

        self.writer = cv2.VideoWriter(
            filepath,
            fourcc,
            20,
            (w, h)
        )

        self.recording = True

        print(f"Recording Started : {filepath}")

    def write(self, frame):

        if self.recording and self.writer is not None:
            self.writer.write(frame)

    def stop(self):

        if self.recording:

            self.writer.release()

            self.writer = None

            self.recording = False

            print("Recording Saved")