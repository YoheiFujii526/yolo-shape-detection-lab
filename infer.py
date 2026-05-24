from ultralytics import YOLO
from pathlib import Path

ROOT = Path(__file__).resolve().parent
WEIGHTS = ROOT / "runs" / "shape_detector" / "weights" / "best.pt"
SOURCE = ROOT / "data" / "images" / "test"
CONF = 0.9  # Confidence threshold (変更して使用)

def main():
    if not WEIGHTS.exists():
        raise FileNotFoundError("Run train.py first, or set WEIGHTS to an existing .pt model.")
    model = YOLO(str(WEIGHTS))
    model.predict(
        source=str(SOURCE),
        conf=CONF,
        save=True,
        project=str(ROOT / "runs"),
        name="predictions",
        exist_ok=True,
    )
    print("Predictions saved to runs/predictions")

if __name__ == "__main__":
    main()
