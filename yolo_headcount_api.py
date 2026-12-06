import cv2
from ultralytics import YOLO
import sys

def get_headcount():
    model = YOLO("yolov8n.pt") 
    
    camera_index = 1 
    cap = cv2.VideoCapture(camera_index)
    
    if not cap.isOpened():
        print(f"Camera index {camera_index} not found. Trying index 0.")
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            print("No camera found.")
            return 0
    
    # Take a single frame for headcount
    ret, frame = cap.read()
    if not ret:
        cap.release()
        return 0
    
    results = model(frame, verbose=False)
    
    count = 0
    for r in results:
        boxes = r.boxes
        if boxes is not None:
            for box in boxes:
                cls = int(box.cls[0]) 
                if cls == 0:  # Person class
                    count += 1
    
    cap.release()
    return count

if __name__ == "__main__":
    count = get_headcount()
    print(f"Final headcount result: {count}")
