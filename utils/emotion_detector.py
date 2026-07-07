import cv2
import numpy as np
import onnxruntime as ort

EMOTIONS = [
    "Neutral",
    "Happy",
    "Surprise",
    "Sad",
    "Angry",
    "Disgust",
    "Fear",
    "Contempt"
]


class EmotionDetector:

    def __init__(self):
        self.session = ort.InferenceSession(
            "models/emotion.onnx",
            providers=["CPUExecutionProvider"]
        )

        self.input_name = self.session.get_inputs()[0].name

    # def predict(self, face):

    #     gray = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)

    #     gray = cv2.resize(gray, (64, 64))

    #     gray = gray.astype(np.float32)

    #     gray = gray / 255.0

    #     gray = np.expand_dims(gray, axis=0)
    #     gray = np.expand_dims(gray, axis=0)

    #     output = self.session.run(
    #         None,
    #         {self.input_name: gray}
    #     )[0]

    #     idx = np.argmax(output)

    #     confidence = float(output[0][idx])

    #     return EMOTIONS[idx], confidence

    def predict(self, face):

        gray = cv2.cvtColor(face, cv2.COLOR_BGR2GRAY)

        gray = cv2.resize(gray, (64, 64))

        gray = gray.astype(np.float32)

        # Shape: (1, 1, 64, 64)
        gray = np.expand_dims(gray, axis=0)
        gray = np.expand_dims(gray, axis=0)

        output = self.session.run(
            None,
            {self.input_name: gray}
        )[0]

        # Convert logits to probabilities
        exp = np.exp(output - np.max(output))
        probs = exp / np.sum(exp)

        idx = np.argmax(probs)
        confidence = float(probs[0][idx])

        return EMOTIONS[idx], confidence
