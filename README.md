# Real-Time Gender Detection

Live face detection and gender classification using deep learning.

---

## Overview

A real-time computer vision application that uses your webcam to detect faces and classify gender instantly. Built with DeepFace and Streamlit, the app draws bounding boxes around detected faces and labels them with gender predictions in real time.

---

## Features

- Real-time face detection via webcam
- Gender classification using DeepFace deep learning framework
- Live bounding box visualization with gender labels
- Simple one-click interface

---

## Tech Stack

| Layer | Technology |
|---|---|
| Computer Vision | OpenCV, DeepFace |
| Web App | Streamlit |
| Language | Python 3.13 |

---

## Run Locally

Clone the repo:
```bash
git clone https://github.com/yrufai/gender-detection.git
cd gender-detection
```

Install dependencies:
```bash
pip install -r requirements.txt
```

Run the app:
```bash
streamlit run app.py
```

Open in browser:
```
http://localhost:8501
```

Check the Start Camera box and allow webcam access.

---

## How It Works

1. Webcam feed is captured frame by frame
2. DeepFace analyzes each frame for faces
3. Gender is classified for each detected face
4. Bounding boxes and labels are drawn in real time

---

## Author

Rufai - ML Engineer
GitHub: https://github.com/yrufai