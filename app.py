from __future__ import annotations

import logging
import os
import uuid
from datetime import datetime
from functools import lru_cache
from pathlib import Path
from typing import Any

from flask import Flask, render_template, request
from PIL import Image, UnidentifiedImageError
from werkzeug.utils import secure_filename

ROOT_DIR = Path(__file__).resolve().parent
MODEL_PATH = Path(os.getenv("YOLO_MODEL_PATH", ROOT_DIR / "model" / "best.pt"))
UPLOAD_DIR = ROOT_DIR / "static" / "uploads"
RESULT_DIR = ROOT_DIR / "static" / "results"

ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}
MAX_UPLOAD_MB = int(os.getenv("MAX_UPLOAD_MB", "10"))
CONFIDENCE_THRESHOLD = float(os.getenv("YOLO_CONFIDENCE", "0.25"))

SEVERITY_ORDER = {"Small": 1, "Medium": 2, "Large": 3}
ILLUSTRATIVE_REPAIR_COSTS = {
    "Critical": "₹50,000",
    "High": "₹20,000",
    "Medium": "₹8,000",
    "Low": "₹3,000",
}

logging.basicConfig(level=os.getenv("LOG_LEVEL", "INFO"))
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = MAX_UPLOAD_MB * 1024 * 1024

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
RESULT_DIR.mkdir(parents=True, exist_ok=True)


@lru_cache(maxsize=1)
def get_model() -> Any:
    """Load the configured YOLO model once, on the first prediction request."""
    if not MODEL_PATH.is_file():
        raise FileNotFoundError(
            f"Model weights were not found at {MODEL_PATH}. "
            "Set YOLO_MODEL_PATH or add model/best.pt."
        )

    from ultralytics import YOLO

    logger.info("Loading YOLO model from %s", MODEL_PATH)
    return YOLO(str(MODEL_PATH))


def parse_coordinate(value: str | None, minimum: float, maximum: float) -> float | None:
    """Parse and range-check an optional latitude or longitude value."""
    if value is None or not value.strip():
        return None

    try:
        coordinate = float(value)
    except (TypeError, ValueError):
        return None

    if not minimum <= coordinate <= maximum:
        return None

    return coordinate


def classify_severity(
    box_xyxy: list[float] | tuple[float, float, float, float],
    image_width: int,
    image_height: int,
) -> str:
    """
    Assign a visual severity tier from bounding-box area as a fraction of
    image area. This is a demo heuristic, not a physical road-damage measure.
    """
    image_area = max(image_width * image_height, 1)
    x1, y1, x2, y2 = box_xyxy
    box_area = max(x2 - x1, 0) * max(y2 - y1, 0)
    area_ratio = box_area / image_area

    if area_ratio < 0.015:
        return "Small"
    if area_ratio < 0.05:
        return "Medium"
    return "Large"


def summarize_detections(result: Any) -> dict[str, Any]:
    """Convert one Ultralytics result into display-ready detection metadata."""
    image_height, image_width = result.orig_shape
    class_names = result.names or {}
    detections: list[dict[str, Any]] = []
    class_counts: dict[str, int] = {}
    confidences: list[float] = []

    boxes = result.boxes
    if boxes is not None:
        for box in boxes:
            class_id = int(box.cls[0].item())
            if isinstance(class_names, dict):
                class_name = str(class_names.get(class_id, f"Class {class_id}"))
            else:
                class_name = str(class_names[class_id])

            confidence = float(box.conf[0].item())
            coordinates = [float(value) for value in box.xyxy[0].tolist()]
            severity = classify_severity(coordinates, image_width, image_height)
            is_pothole = "pothole" in class_name.casefold()

            detections.append(
                {
                    "class_name": class_name,
                    "confidence": round(confidence * 100, 2),
                    "severity": severity,
                    "is_pothole": is_pothole,
                }
            )
            class_counts[class_name] = class_counts.get(class_name, 0) + 1
            confidences.append(confidence)

    pothole_detections = [item for item in detections if item["is_pothole"]]
    pothole_count = len(pothole_detections)

    if not pothole_detections:
        overall_severity = "None"
        priority = "No Pothole"
        repair_cost = "Not estimated"
    else:
        overall_severity = max(
            (item["severity"] for item in pothole_detections),
            key=lambda value: SEVERITY_ORDER[value],
        )

        if overall_severity == "Large" and pothole_count >= 3:
            priority = "Critical"
        elif overall_severity == "Large":
            priority = "High"
        elif overall_severity == "Medium":
            priority = "Medium"
        else:
            priority = "Low"

        repair_cost = ILLUSTRATIVE_REPAIR_COSTS[priority]

    average_confidence = (
        round((sum(confidences) / len(confidences)) * 100, 2)
        if confidences
        else 0.0
    )

    return {
        "detections": detections,
        "class_counts": class_counts,
        "total_detections": len(detections),
        "pothole_count": pothole_count,
        "overall_severity": overall_severity,
        "priority": priority,
        "repair_cost": repair_cost,
        "average_confidence": average_confidence,
    }


def render_home(error: str | None = None, status: int = 200):
    return render_template(
        "index.html",
        error=error,
        max_upload_mb=MAX_UPLOAD_MB,
    ), status


@app.get("/")
def home():
    return render_home()


@app.post("/predict")
def predict():
    uploaded_file = request.files.get("image")

    if uploaded_file is None or not uploaded_file.filename:
        return render_home("Choose an image before starting detection.", 400)

    safe_name = secure_filename(uploaded_file.filename)
    extension = Path(safe_name).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        allowed = ", ".join(sorted(ALLOWED_EXTENSIONS))
        return render_home(f"Unsupported file type. Use: {allowed}.", 400)

    unique_name = f"{uuid.uuid4().hex}{extension}"
    upload_path = UPLOAD_DIR / unique_name
    result_name = f"result_{uuid.uuid4().hex}.jpg"
    result_path = RESULT_DIR / result_name

    latitude = parse_coordinate(request.form.get("latitude"), -90, 90)
    longitude = parse_coordinate(request.form.get("longitude"), -180, 180)

    # A partial coordinate pair is not useful for mapping.
    if latitude is None or longitude is None:
        latitude = None
        longitude = None

    try:
        uploaded_file.save(upload_path)

        try:
            with Image.open(upload_path) as image:
                image.verify()
        except (UnidentifiedImageError, OSError, ValueError) as exc:
            return render_home("The uploaded file is not a valid supported image.", 400)

        model = get_model()
        results = model.predict(
            source=str(upload_path),
            conf=CONFIDENCE_THRESHOLD,
            save=False,
            verbose=False,
        )

        if not results:
            return render_home("The model did not return a prediction result.", 500)

        result = results[0]
        summary = summarize_detections(result)

        # Ultralytics returns an annotated BGR array; convert it to RGB for Pillow.
        annotated_bgr = result.plot()
        annotated_rgb = annotated_bgr[:, :, ::-1].copy()
        Image.fromarray(annotated_rgb).save(
            result_path,
            format="JPEG",
            quality=92,
            optimize=True,
        )

        now = datetime.now().astimezone()
        return render_template(
            "result.html",
            image=result_name,
            timestamp=int(now.timestamp()),
            latitude=latitude,
            longitude=longitude,
            location_available=latitude is not None and longitude is not None,
            report_date=now.strftime("%d %B %Y"),
            report_time=now.strftime("%I:%M %p %Z"),
            **summary,
        )

    except FileNotFoundError:
        logger.exception("YOLO model weights are unavailable.")
        return render_home(
            "Model weights were not found. Check that model/best.pt exists.",
            500,
        )
    except Exception:
        logger.exception("Image detection failed.")
        result_path.unlink(missing_ok=True)
        return render_home(
            "Detection failed. Check the model weights and installed dependencies, then try again.",
            500,
        )
    finally:
        # The original upload is removed after processing; only the annotated
        # result is retained for the result page.
        upload_path.unlink(missing_ok=True)


@app.errorhandler(413)
def request_entity_too_large(_error):
    return render_home(
        f"Image is too large. The maximum upload size is {MAX_UPLOAD_MB} MB.",
        413,
    )


if __name__ == "__main__":
    app.run(
        host=os.getenv("FLASK_HOST", "127.0.0.1"),
        port=int(os.getenv("PORT", "5000")),
        debug=os.getenv("FLASK_DEBUG", "0").strip() == "1",
    )
