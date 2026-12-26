import cv2
from ultralytics import YOLO

model = YOLO("yolov8n.pt")
camera = cv2.VideoCapture(0)

while True:
    worked, frame = camera.read()
    
    if not worked:
        break

    frame = cv2.flip(frame, 1)   
    results = model(frame, conf=0.05)
    frame = results[0].plot()
    cv2.imshow("Webcam", frame)

    if cv2.waitKey(1) == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()