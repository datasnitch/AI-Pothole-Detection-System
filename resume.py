"""Resume a YOLOv8 training run from an explicit last.pt checkpoint."""

from __future__ import annotations

import argparse
from pathlib import Path

from ultralytics import YOLO


def main() -> None:
    parser = argparse.ArgumentParser(description="Resume YOLOv8 training.")
    parser.add_argument(
        "--weights",
        required=True,
        help="Path to the training checkpoint, for example runs/detect/road-damage/weights/last.pt.",
    )
    args = parser.parse_args()

    checkpoint = Path(args.weights)
    if not checkpoint.is_file():
        raise FileNotFoundError(f"Training checkpoint not found: {checkpoint}")

    model = YOLO(str(checkpoint))
    model.train(resume=True)


if __name__ == "__main__":
    main()
