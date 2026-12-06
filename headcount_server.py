import cv2
from ultralytics import YOLO
import json
import time
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
import socketserver
from urllib.parse import urlparse, parse_qs
import os
from pathlib import Path

# Load YOLO model with error handling
print("🔄 Loading YOLO model...")
model = None

# Try multiple possible model locations
model_paths = [
    str(Path.home() / "yolov8n.pt"),  # Home directory (where we downloaded it)
    "yolov8n.pt",  # Current directory
    "yolov8n",  # Let YOLO handle it
]

for model_path in model_paths:
    try:
        print(f"   Trying: {model_path}")
        model = YOLO(model_path)
        print("✅ YOLO model loaded successfully")
        break
    except Exception as e:
        if model_path == model_paths[-1]:  # Last attempt
            print(f"❌ Failed to load model from all locations: {e}")
            print("\n💡 Run: python scripts/fix_model.py to download the model")
            raise
        continue

if model is None:
    raise RuntimeError("Failed to initialize YOLO model")

# Global variables for headcount data
current_headcount = 0
detection_data = {"count": 0, "timestamp": time.time(), "detections": []}

class HeadcountHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/headcount':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            
            response = {
                "headcount": current_headcount,
                "timestamp": detection_data["timestamp"],
                "detections": detection_data["detections"]
            }
            self.wfile.write(json.dumps(response).encode())
        else:
            self.send_response(404)
            self.end_headers()

def find_webcam(max_index=5):
    """Find first available webcam"""
    for i in range(max_index):
        cap = cv2.VideoCapture(i)
        if cap.isOpened():
            print(f"✅ Found camera at index {i}")
            return cap
        cap.release()
    return None

def run_detection():
    """Run continuous webcam detection"""
    global current_headcount, detection_data
    
    cap = find_webcam()
    if not cap:
        print("❌ No webcam found. Make sure camera is connected.")
        return
    
    print("🎥 Starting headcount detection...")
    
    while True:
        ret, frame = cap.read()
        if not ret:
            print("❌ Failed to grab frame")
            break
        
        # Run YOLO inference with confidence threshold
        # Remove stream=True to get proper results
        results = model(frame, conf=0.3, verbose=False)  # 0.3 confidence threshold for better detection
        
        head_count = 0
        detections = []
        
        # Process results (results is a list, not a generator when stream=False)
        for r in results:
            if r.boxes is not None and len(r.boxes) > 0:
                for box in r.boxes:
                    cls = int(box.cls[0])
                    confidence = float(box.conf[0])
                    
                    # Only count person class (class 0) with confidence > 0.3
                    if cls == 0 and confidence >= 0.3:
                        head_count += 1
                        x1, y1, x2, y2 = box.xyxy[0].int().tolist()
                        
                        detections.append({
                            "x1": x1, "y1": y1, "x2": x2, "y2": y2,
                            "confidence": round(confidence, 2)
                        })
        
        # Update global data atomically
        current_headcount = head_count
        detection_data = {
            "count": head_count,
            "timestamp": time.time(),
            "detections": detections
        }
        
        print(f"📊 Current headcount: {head_count} (confidence threshold: 0.3, detections: {len(detections)})")
        time.sleep(1)  # Update every second
    
    cap.release()

def start_server():
    """Start HTTP server for headcount API"""
    server = HTTPServer(('localhost', 8080), HeadcountHandler)
    print("🌐 Headcount server running on http://localhost:8080")
    server.serve_forever()

if __name__ == "__main__":
    # Start detection in separate thread
    detection_thread = threading.Thread(target=run_detection, daemon=True)
    detection_thread.start()
    
    # Start HTTP server
    start_server()
