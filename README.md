# YOLOv8 Hand/Object Detection with Webcam 🎥

Real-time hand/object detection using **YOLOv8n** and OpenCV.  
This script is optimized for low-end systems by skipping frames and keeping the last detected bounding boxes visible, ensuring smoother performance.

---

## 🚀 Features
- Uses **YOLOv8n** (lightweight, fast model).
- Works with **webcam** for real-time detection.
- Optimized with frame skipping to reduce CPU/GPU load.
- Displays previous detections when skipping frames.

---

## 📦 Requirements
Install dependencies inside a virtual environment:

```bash
pip install ultralytics opencv-python

## ▶️ Usage

Run the script:

python hand_object_detection.py


Press q to quit the program.