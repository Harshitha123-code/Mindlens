import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from alerts.gmail_sender import send_gmail
import streamlit as st
import joblib
import numpy as np

st.set_page_config(page_title="MindLens – Burnout Predictor", layout="centered")
st.title("MindLens – Student Burnout Predictor")

model = joblib.load("../models/burnout_model.pkl")
scaler = joblib.load("../models/scaler.pkl")

# Text inputs instead of number_input (no + / - and no default 0)
sleep = st.text_input("Sleep Hours")
screen = st.text_input("Screen Time (hrs)")
attendance = st.text_input("Attendance %")
assign = st.text_input("Assignment Delay (days)")
stress = st.text_input("Stress Level (1-10)")
mood = st.text_input("Mood Rating (1-10)")
focus = st.text_input("Focus Hours")
email = st.text_input("Student Email")


if st.button("Predict Burnout"):
    if not all([sleep, screen, attendance, assign, stress, mood, focus]):
        st.error("Please fill in all fields.")
    else:
        try:
            X = np.array([[float(sleep), float(screen), float(attendance),
                           float(assign), float(stress), float(mood), float(focus)]])
            X_scaled = scaler.transform(X)
            pred = model.predict(X_scaled)[0]

            st.success(f"Burnout Risk: {pred}")

            if email:
                if pred == "Low":
                    msg = "Your burnout risk is LOW. Keep maintaining healthy habits."
                elif pred == "Medium":
                    msg = "Your burnout risk is MEDIUM. Please take care of your routine."
                else:
                    msg = "Your burnout risk is HIGH. Please seek rest and support."

                send_gmail(email, "MindLens Burnout Report", msg)
                st.info("Email sent successfully to the student.")
        except ValueError:
            st.error("All fields must contain only numbers.")
