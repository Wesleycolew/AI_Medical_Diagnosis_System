
import streamlit as st
from backend.diagnosis_model import DiagnosisModel

model = DiagnosisModel()

st.title("AI Medical Diagnosis System")
st.write("Enter patient data to get an AI diagnosis.")

age = st.number_input("Age", min_value=0)
blood_pressure = st.number_input("Blood Pressure")
cholesterol = st.number_input("Cholesterol")
heart_rate = st.number_input("Heart Rate")
glucose = st.number_input("Glucose Level")

if st.button("Diagnose"):
    result = model.predict([age, blood_pressure, cholesterol, heart_rate, glucose])
    st.success(f"Predicted Diagnosis: {result}")
