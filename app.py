from flask import Flask, render_template, request
from ultralytics import YOLO
from datetime import datetime
import os
import shutil
import glob
import time
from werkzeug.utils import secure_filename

app = Flask(__name__)

# -------------------------
# Load YOLO Model
# -------------------------
model = YOLO("model/best.pt")

UPLOAD_FOLDER = "static/uploads"
RESULT_FOLDER = "static/results"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULT_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    latitude = request.form.get("latitude", "Not Available")
    longitude = request.form.get("longitude", "Not Available")

    if "image" not in request.files:
        return "No image uploaded."

    file = request.files["image"]

    if file.filename == "":
        return "No image selected."

    # -------------------------
    # Save Uploaded Image
    # -------------------------
    filename = secure_filename(file.filename)

    filepath = os.path.join(
        UPLOAD_FOLDER,
        filename
    )

    file.save(filepath)

    # -------------------------
    # Run YOLO Prediction
    # -------------------------
    results = model.predict(
        source=filepath,
        save=True,
        conf=0.25
    )

    count = len(results[0].boxes)

    detections = []

    total_confidence = 0

    # -------------------------
    # Process Detection Results
    # -------------------------
    for box in results[0].boxes:

        confidence = float(box.conf[0])
        total_confidence += confidence

        x1, y1, x2, y2 = box.xyxy[0].tolist()

        width = x2 - x1
        height = y2 - y1
        area = width * height

        if area < 5000:
            severity = "Small"
        elif area < 15000:
            severity = "Medium"
        else:
            severity = "Large"

        detections.append({
            "severity": severity,
            "confidence": round(confidence * 100, 2)
        })

    # -------------------------
    # Average Confidence
    # -------------------------
    if count > 0:
        average_confidence = round(
            (total_confidence / count) * 100,
            2
        )
    else:
        average_confidence = 0

    # -------------------------
    # Overall Severity
    # -------------------------
    if count == 0:

        overall_severity = "None"

    else:

        severities = [d["severity"] for d in detections]

        if "Large" in severities:
            overall_severity = "Large"

        elif "Medium" in severities:
            overall_severity = "Medium"

        else:
            overall_severity = "Small"

    # -------------------------
    # Priority Ranking
    # -------------------------
    if count == 0:

        priority = "No Damage"

    elif overall_severity == "Large" and count >= 3:

        priority = "Critical"

    elif overall_severity == "Large":

        priority = "High"

    elif overall_severity == "Medium":

        priority = "Medium"

    else:

        priority = "Low"

    # -------------------------
    # Estimated Repair Cost
    # -------------------------
    if priority == "Critical":

        repair_cost = "₹50,000"

    elif priority == "High":

        repair_cost = "₹20,000"

    elif priority == "Medium":

        repair_cost = "₹8,000"

    elif priority == "Low":

        repair_cost = "₹3,000"

    else:

        repair_cost = "₹0"
        

    # -------------------------
    # Report Date & Time
    # -------------------------
    report_date = datetime.now().strftime("%d %B %Y")
    report_time = datetime.now().strftime("%I:%M %p")

    # -------------------------
    # Latest Prediction Folder
    # -------------------------
    prediction_folders = glob.glob("runs/detect/predict*")

    if len(prediction_folders) == 0:
        return "Prediction folder not found."

    latest_folder = max(
        prediction_folders,
        key=os.path.getmtime
    )

    predicted_images = []

    for ext in ("*.jpg", "*.jpeg", "*.png"):

        predicted_images.extend(
            glob.glob(
                os.path.join(
                    latest_folder,
                    ext
                )
            )
        )

    if len(predicted_images) == 0:
        return "Prediction image not found."

    source_image = predicted_images[0]

    # -------------------------
    # Clear Previous Results
    # -------------------------
    for img in os.listdir(RESULT_FOLDER):

        try:
            os.remove(
                os.path.join(
                    RESULT_FOLDER,
                    img
                )
            )

        except:
            pass

    extension = os.path.splitext(source_image)[1]

    result_image = f"result_{int(time.time())}{extension}"

    destination_image = os.path.join(
        RESULT_FOLDER,
        result_image
    )

    shutil.copy(
        source_image,
        destination_image
    )

    print("=" * 40)
    print("Road Damage Report")
    print("=" * 40)
    print("Latitude :", latitude)
    print("Longitude:", longitude)
    print("Total Damage:", count)
    print("Severity:", overall_severity)
    print("Priority:", priority)
    print("Repair Cost:", repair_cost)
    print("=" * 40)

    return render_template(

        "result.html",

        image=result_image,

        count=count,

        detections=detections,

        latitude=latitude,

        longitude=longitude,

        overall_severity=overall_severity,

        priority=priority,

        repair_cost=repair_cost,

        average_confidence=average_confidence,

        report_date=report_date,

        report_time=report_time,

        timestamp=int(time.time())

    )


if __name__ == "__main__":
    app.run(debug=True)