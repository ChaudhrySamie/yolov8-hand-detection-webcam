from ultralytics import YOLO
import cv2

model = YOLO("yolov8n.pt")

# Open webcam
cap = cv2.VideoCapture(0)

frame_count = 0
last_result_frame = None 

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame_count += 1

    if frame_count % 2 == 0:
        results = model(frame, imgsz=320, verbose=False)
        last_result_frame = results[0].plot()

    if last_result_frame is not None:
        display_frame = last_result_frame
    else:
        display_frame = frame

    # Show video
    cv2.imshow("YOLOv8n - Optimized", display_frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
