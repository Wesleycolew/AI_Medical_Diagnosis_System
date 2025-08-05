
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

def train():
    df = pd.read_csv("data/medical_records.csv")
    X = df.drop("diagnosis", axis=1)
    y = df["diagnosis"]
    model = RandomForestClassifier()
    model.fit(X, y)
    joblib.dump(model, "model/medical_model.pkl")
    print("Model trained and saved.")

if __name__ == "__main__":
    train()
