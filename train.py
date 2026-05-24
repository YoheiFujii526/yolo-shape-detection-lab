from ultralytics import YOLO
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "dataset.yaml"

def main():
    # yolov8n is small enough for a 4-hour lab. Use yolov8s.pt only if GPU time is available.
    model = YOLO("yolov8n.pt")
    model.train(
        data=str(DATA),
        epochs=20,
        imgsz=640,
        batch=16,
        project=str(ROOT / "runs"),
        name="shape_detector",
        exist_ok=True,
        patience=5,
    )

if __name__ == "__main__":
    main()
