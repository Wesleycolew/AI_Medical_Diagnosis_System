
import joblib
import numpy as np

class DiagnosisModel:
    def __init__(self, model_path="model/medical_model.pkl"):
        self.model = joblib.load(model_path)

    def predict(self, input_data):
        features = np.array(input_data).reshape(1, -1)
        return self.model.predict(features)[0]
