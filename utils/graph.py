import pandas as pd
import matplotlib.pyplot as plt
import os


class EmotionGraph:

    def __init__(self):
        self.file = "history/mood_history.csv"

    def show(self):

        if not os.path.exists(self.file):
            print("History file not found!")
            return

        df = pd.read_csv(self.file)

        if df.empty:
            print("No history available.")
            return

        counts = df["Emotion"].value_counts()

        # -------- BAR CHART --------
        plt.figure(figsize=(8, 5))
        counts.plot(kind="bar")

        plt.title("Emotion Frequency")
        plt.xlabel("Emotion")
        plt.ylabel("Count")

        plt.tight_layout()
        plt.show()

        # -------- PIE CHART --------
        plt.figure(figsize=(7, 7))

        plt.pie(
            counts,
            labels=counts.index,
            autopct="%1.1f%%",
            startangle=90
        )

        plt.title("Emotion Distribution")

        plt.show()

        print("\nMost Frequent Emotion:", counts.idxmax())