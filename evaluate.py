from ultralytics import YOLO
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "dataset.yaml"
WEIGHTS = ROOT / "runs" / "shape_detector" / "weights" / "best.pt"
CONF = 0.9  # Confidence threshold (変更して使用)

def main():
    if not WEIGHTS.exists():
        raise FileNotFoundError("Run train.py first, or set WEIGHTS to an existing .pt model.")
    model = YOLO(str(WEIGHTS))
    metrics = model.val(data=str(DATA), split="test", imgsz=640, conf=CONF)
    print(metrics)

if __name__ == "__main__":
    main()
