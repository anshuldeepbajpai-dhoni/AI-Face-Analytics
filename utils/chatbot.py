import random


class MoodChatbot:

    def __init__(self):

        self.responses = {

            "Happy":[
                "Keep smiling! 😊",
                "You look energetic today.",
                "Have an amazing day!"
            ],

            "Sad":[
                "Try listening to calm music.",
                "Take a short break.",
                "Everything will be alright."
            ],

            "Angry":[
                "Take a deep breath.",
                "Relax your shoulders.",
                "Stay calm."
            ],

            "Neutral":[
                "You look relaxed.",
                "Enjoy your day.",
                "Stay productive."
            ],

            "Fear":[
                "Stay calm.",
                "Everything is okay.",
                "Believe in yourself."
            ],

            "Surprise":[
                "Looks like something surprised you!",
                "Hope it's good news!"
            ],

            "Disgust":[
                "Take a short break.",
                "Refresh yourself."
            ],

            "Contempt":[
                "Stay positive.",
                "Keep moving forward."
            ]

        }

    def get_response(self, emotion):

        if emotion in self.responses:
            return random.choice(self.responses[emotion])

        return "Hello!"