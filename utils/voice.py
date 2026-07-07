import pyttsx3
import time


class VoiceAssistant:

    def __init__(self):

        self.engine = pyttsx3.init()

        self.engine.setProperty("rate", 160)

        self.engine.setProperty("volume", 1.0)

        self.last_emotion = ""

        self.last_time = 0

        self.cooldown = 8

        self.responses = {

            "Happy":
            "You look happy today. Keep smiling.",

            "Sad":
            "You seem sad. I recommend relaxing music.",

            "Angry":
            "You appear angry. Please take a deep breath.",

            "Fear":
            "Stay calm. Everything will be alright.",

            "Disgust":
            "You seem uncomfortable. Take a short break.",

            "Surprise":
            "Wow! You look surprised.",

            "Neutral":
            "You look calm and relaxed.",

            "Contempt":
            "Maintain a positive mindset."

        }

    def speak(self, emotion):

        now = time.time()

        if emotion == self.last_emotion:
            return

        if now - self.last_time < self.cooldown:
            return

        self.last_emotion = emotion

        self.last_time = now

        text = self.responses.get(
            emotion,
            "Hello"
        )

        self.engine.say(text)

        self.engine.runAndWait()