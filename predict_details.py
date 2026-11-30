"""Print class, confidence, and bounding-box details for YOLO predictions."""

from __future__ import annotations

import argparse
from pathlib import Path

from ultralytics import YOLO


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Print detailed road-damage predictions.")
    parser.add_argument("--source", default="dataset/test/images", help="Image, directory, or video path.")
    parser.add_argument("--weights", default="model/best.pt", help="Trained YOLO weights.")
    parser.add_argument("--conf", type=float, default=0.25, help="Confidence threshold between 0 and 1.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    weights = Path(args.weights)
    source = Path(args.source)

    if not weights.is_file():
        raise FileNotFoundError(f"Model weights not found: {weights}")
    if not source.exists():
        raise FileNotFoundError(f"Prediction source not found: {source}")
    if not 0.0 <= args.conf <= 1.0:
        raise ValueError("--conf must be between 0 and 1.")

    model = YOLO(str(weights))
    results = model.predict(source=str(source), conf=args.conf, save=False, verbose=False)

    for result in results:
        print(f"\nImage: {result.path}")
        boxes = result.boxes
        if boxes is None or len(boxes) == 0:
            print("  No detections.")
            continue

        for box in boxes:
            class_id = int(box.cls[0].item())
            names = result.names or {}
            class_name = names.get(class_id, str(class_id)) if isinstance(names, dict) else names[class_id]
            confidence = float(box.conf[0].item())
            coordinates = [round(float(value), 1) for value in box.xyxy[0].tolist()]
            print(f"  {class_name}: {confidence:.3f} | xyxy={coordinates}")


if __name__ == "__main__":
    main()
