"""Train the YOLOv8 road-damage model."""

from __future__ import annotations

import argparse
from pathlib import Path

import torch
from ultralytics import YOLO


def select_device(requested: str) -> str | int:
    """Resolve 'auto' to CUDA, Apple MPS, or CPU."""
    if requested != "auto":
        return requested
    if torch.cuda.is_available():
        return 0
    if getattr(torch.backends, "mps", None) and torch.backends.mps.is_available():
        return "mps"
    return "cpu"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Train the YOLOv8 road-damage detector.")
    parser.add_argument("--data", default="dataset/data.yaml", help="Path to the YOLO dataset YAML.")
    parser.add_argument("--weights", default="yolov8n.pt", help="Initial model weights.")
    parser.add_argument("--epochs", type=int, default=30)
    parser.add_argument("--imgsz", type=int, default=640)
    parser.add_argument("--batch", type=int, default=8)
    parser.add_argument("--device", default="auto", help="auto, cpu, mps, or CUDA device index.")
    parser.add_argument("--name", default="road-damage", help="Run name under runs/detect.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    data_path = Path(args.data)
    weights_path = Path(args.weights)

    if not data_path.is_file():
        raise FileNotFoundError(f"Dataset configuration not found: {data_path}")
    if not weights_path.is_file():
        raise FileNotFoundError(f"Initial weights not found: {weights_path}")
    if args.epochs < 1 or args.imgsz < 32 or args.batch < 1:
        raise ValueError("epochs, imgsz, and batch must be positive values.")

    device = select_device(args.device)
    print(f"Training on device: {device}")

    model = YOLO(str(weights_path))
    model.train(
        data=str(data_path),
        epochs=args.epochs,
        imgsz=args.imgsz,
        batch=args.batch,
        device=device,
        workers=0,
        project="runs/detect",
        name=args.name,
        exist_ok=True,
    )


if __name__ == "__main__":
    main()
