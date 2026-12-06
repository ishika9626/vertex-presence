"""Script to manually download and verify YOLO model"""
from ultralytics import YOLO
import os
from pathlib import Path

print("🔄 Attempting to download YOLO model...")

# Try to download using different methods
methods = [
    ("yolov8n", "Model name without extension"),
    ("yolov8n.pt", "Model name with extension"),
]

for model_name, description in methods:
    try:
        print(f"\n📥 Trying: {description} ({model_name})...")
        model = YOLO(model_name)
        # Test the model by getting its info
        print(f"✅ Model loaded successfully!")
        print(f"   Model info: {model.info()}")
        break
    except Exception as e:
        print(f"❌ Failed: {e}")
        continue
else:
    print("\n❌ All download methods failed")
    print("\n💡 Try manually:")
    print("   python -m ultralytics.models download yolov8n")
    raise RuntimeError("Could not download model")

print("\n✅ Model is ready to use!")


