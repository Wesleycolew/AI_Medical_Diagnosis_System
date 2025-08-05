
import unittest
from backend.diagnosis_model import DiagnosisModel

class TestDiagnosisModel(unittest.TestCase):
    def test_prediction(self):
        model = DiagnosisModel()
        result = model.predict([50, 130, 220, 85, 100])
        self.assertIn(result, ["Healthy", "Diabetes"])

if __name__ == '__main__':
    unittest.main()
