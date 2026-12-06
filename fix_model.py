"""Fix corrupted YOLO model by downloading fresh"""
import requests
import os
from pathlib import Path

print("🔄 Downloading YOLO model directly...")

# YOLOv8n model URL from Ultralytics
model_url = "https://github.com/ultralytics/assets/releases/download/v8.2.0/yolov8n.pt"
model_path = Path.home() / "yolov8n.pt"

try:
    print(f"📥 Downloading from: {model_url}")
    print(f"💾 Saving to: {model_path}")
    
    response = requests.get(model_url, stream=True, timeout=30)
    response.raise_for_status()
    
    total_size = int(response.headers.get('content-length', 0))
    downloaded = 0
    
    with open(model_path, 'wb') as f:
        for chunk in response.iter_content(chunk_size=8192):
            if chunk:
                f.write(chunk)
                downloaded += len(chunk)
                if total_size > 0:
                    percent = (downloaded / total_size) * 100
                    print(f"\r📊 Progress: {percent:.1f}%", end='', flush=True)
    
    print(f"\n✅ Model downloaded successfully! ({downloaded / 1024 / 1024:.2f} MB)")
    print(f"📍 Location: {model_path}")
    
    # Verify the model
    print("\n🔍 Verifying model...")
    from ultralytics import YOLO
    model = YOLO(str(model_path))
    print("✅ Model verification successful!")
    
except Exception as e:
    print(f"\n❌ Error: {e}")
    raise


