import cv2

MODEL_MEAN_VALUES = (78.4263377603, 87.7689143744, 114.895847746)

ageList = [
    '(0-2)', '(4-6)', '(8-12)', '(15-20)',
    '(25-32)', '(38-43)', '(48-53)', '(60-100)'
]

genderList = ['Male', 'Female']


class AgeGenderDetector:

    def __init__(self):

        self.ageNet = cv2.dnn.readNet(
            "models/age_net.caffemodel",
            "models/age_deploy.prototxt"
        )

        self.genderNet = cv2.dnn.readNet(
            "models/gender_net.caffemodel",
            "models/gender_deploy.prototxt"
        )

    def predict(self, face):

        blob = cv2.dnn.blobFromImage(
            face,
            1.0,
            (227, 227),
            MODEL_MEAN_VALUES,
            swapRB=False
        )

        self.genderNet.setInput(blob)
        gender = genderList[
            self.genderNet.forward()[0].argmax()
        ]

        self.ageNet.setInput(blob)
        age = ageList[
            self.ageNet.forward()[0].argmax()
        ]

        return age, gender