import csv
import os
from datetime import datetime


class Analytics:

    def __init__(self):

        self.folder = "history"

        self.file = os.path.join(
            self.folder,
            "mood_history.csv"
        )

        if not os.path.exists(self.folder):
            os.makedirs(self.folder)

        if not os.path.exists(self.file):

            with open(
                self.file,
                "w",
                newline=""
            ) as f:

                writer = csv.writer(f)

                writer.writerow([
                    "Timestamp",
                    "Age",
                    "Gender",
                    "Emotion",
                    "Confidence"
                ])

    def save(
        self,
        age,
        gender,
        emotion,
        confidence
    ):

        with open(
            self.file,
            "a",
            newline=""
        ) as f:

            writer = csv.writer(f)

            writer.writerow([

                datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                ),

                age,

                gender,

                emotion,

                round(confidence * 100, 2)

            ])