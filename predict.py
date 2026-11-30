"""Run YOLOv8 inference on an image, folder, or video source."""

from __future__ import annotations

import argparse
from pathlib import Path

from ultralytics import YOLO


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run road-damage detection.")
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
    results = model.predict(source=str(source), save=True, conf=args.conf, verbose=False)

    total = sum(len(result.boxes) if result.boxes is not None else 0 for result in results)
    print(f"Prediction complete. Detected {total} object(s) across {len(results)} result(s).")
    print("Annotated outputs are saved by Ultralytics under runs/detect/.")


if __name__ == "__main__":
    main()
