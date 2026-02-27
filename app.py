import streamlit as st
import cv2
import numpy as np
from deepface import DeepFace

st.set_page_config(page_title="Gender Detection", page_icon="👤", layout="centered")
st.title("👤 Real-Time Gender Detection")
st.markdown("Live face detection and gender classification using deep learning.")
st.divider()

run = st.checkbox("Start Camera")
frame_window = st.image([])

cap = cv2.VideoCapture(0)

while run:
    ret, frame = cap.read()
    if not ret:
        st.error("Could not access webcam.")
        break

    try:
        result = DeepFace.analyze(frame, actions=["gender"], enforce_detection=False)
        gender = result[0]["dominant_gender"]
        x, y, w, h = result[0]["region"]["x"], result[0]["region"]["y"], result[0]["region"]["w"], result[0]["region"]["h"]
        color = (255, 0, 0) if gender == "Man" else (255, 105, 180)
        cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)
        cv2.putText(frame, gender, (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, 2)
    except:
        pass

    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    frame_window.image(frame_rgb)

cap.release()

if not run:
    st.info("Check the box above to start the camera.")
