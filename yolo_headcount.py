import cv2
from ultralytics import YOLO

model = YOLO("yolov8n.pt") 

camera_index = 1 
cap = cv2.VideoCapture(camera_index)

if not cap.isOpened():
    print(f"Camera index {camera_index} not found. Try changing the index.")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    
    results = model(frame, verbose=False)

    count = 0
    for r in results:
        boxes = r.boxes
        for box in boxes:
            cls = int(box.cls[0]) 
            if cls == 0: 
                count += 1
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 200, 0), 2)


    cv2.rectangle(frame, (0, 0), (640, 50), (30, 30, 30), -1)
    cv2.putText(frame, f'Headcount: {count}', (10, 35),
                cv2.FONT_HERSHEY_DUPLEX, 1, (255, 255, 255), 2)

    cv2.imshow("Smart Attendance - YOLOv8 Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

print(f"Final headcount result: {count}")
