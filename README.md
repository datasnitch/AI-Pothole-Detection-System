
<!-- ==========================================================
     AI POTHOLE DETECTION SYSTEM
     Professional Computer Vision Project README
     Theme: Midnight Navy | Electric Blue | Cyan
=========================================================== -->

<!-- ====================== HEADER ====================== -->

<div align="center">

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:081225,30:123C78,65:2563EB,100:0891B2&height=230&section=header&text=AI%20POTHOLE%20DETECTION%20SYSTEM&fontSize=40&fontColor=FFFFFF&fontAlignY=38&desc=YOLOv8%20ROAD%20DAMAGE%20DETECTION&descSize=17&descAlignY=60&animation=twinkling"/>

<a href="https://git.io/typing-svg">
<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=17&duration=2600&pause=900&color=36D6E7&center=true&vCenter=true&width=750&lines=Computer+Vision+for+Road+Safety;YOLOv8+Object+Detection;Automated+Road+Damage+Inspection;AI-Powered+Road+Monitoring+Prototype" alt="Project tagline"/>
</a>

<br/><br/>

<img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white"/>
<img src="https://img.shields.io/badge/YOLOv8-8B5CF6?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Flask-111827?style=for-the-badge&logo=flask&logoColor=white"/>
<img src="https://img.shields.io/badge/PyTorch-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white"/>
<img src="https://img.shields.io/badge/Computer%20Vision-0891B2?style=for-the-badge"/>

<br/><br/>

<a href="https://github.com/datasnitch/AI-Pothole-Detection-System">GitHub Repository</a> |
<a href="https://github.com/datasnitch">Author Profile</a> |
<a href="https://akash-jadhavportfolio.netlify.app/">Portfolio</a>

</div>

---

## 01 | PROJECT OVERVIEW

The **AI Pothole Detection System** is a computer vision-based web application that uses a trained YOLOv8 object detection model to identify road-related objects from uploaded images.

The system integrates a Flask backend with a YOLOv8 detection model to process images, generate annotated results, calculate detection statistics and produce an inspection summary.

Users can optionally provide their current GPS coordinates through browser location permission. The coordinates can then be displayed using Google Maps.

The model is configured to detect three classes:

| Class ID | Detection Class |
|---:|---|
| 0 | Drain Hole |
| 1 | Pothole |
| 2 | Sewer Cover |

The application distinguishes actual Pothole detections from other detected road-related objects.

---

## 02 | KEY FEATURES

<div align="center">

<img src="https://img.shields.io/badge/YOLOv8-Object%20Detection-8B5CF6?style=flat-square"/>
<img src="https://img.shields.io/badge/Flask-Web%20Application-111827?style=flat-square&logo=flask&logoColor=white"/>
<img src="https://img.shields.io/badge/GPS-Optional%20Tracking-0891B2?style=flat-square"/>
<img src="https://img.shields.io/badge/Responsive-Interface-2563EB?style=flat-square"/>

</div>

**Computer Vision**
- YOLOv8-based road object detection.
- Detection of Potholes, Drain Holes and Sewer Covers.
- Bounding-box visualization and confidence scores.
- Annotated image generation.

**Web Application**
- Flask-based backend.
- Image upload and validation.
- Responsive upload interface.
- Interactive detection report.
- Unique filenames for uploaded and generated images.

**Location & Reporting**
- Optional browser-based GPS coordinates.
- Google Maps location visualization.
- Detection count and class breakdown.
- Severity classification using bounding-box area.
- Rule-based repair priority.
- Illustrative repair-cost estimates.

---

## 03 | APPLICATION WORKFLOW

<div align="center">

<table align="center" width="90%">
<tr>
<td align="center">

<img src="https://img.shields.io/badge/01-2563EB?style=for-the-badge"/>

**IMAGE INPUT**

Select a road image for inspection.

</td>
</tr>
<tr><td align="center">↓</td></tr>
<tr>
<td align="center">

<img src="https://img.shields.io/badge/02-2563EB?style=for-the-badge"/>

**FLASK VALIDATION**

Validate image format, content and upload size.

</td>
</tr>
<tr><td align="center">↓</td></tr>
<tr>
<td align="center">

<img src="https://img.shields.io/badge/03-6D28D9?style=for-the-badge"/>

**YOLOv8 INFERENCE**

Run the trained object detection model.

</td>
</tr>
<tr><td align="center">↓</td></tr>
<tr>
<td align="center">

<img src="https://img.shields.io/badge/04-6D28D9?style=for-the-badge"/>

**OBJECT DETECTION**

Identify classes, bounding boxes and confidence scores.

</td>
</tr>
<tr><td align="center">↓</td></tr>
<tr>
<td align="center">

<img src="https://img.shields.io/badge/05-0891B2?style=for-the-badge"/>

**DAMAGE ANALYSIS**

Calculate detection statistics and image-relative severity.

</td>
</tr>
<tr><td align="center">↓</td></tr>
<tr>
<td align="center">

<img src="https://img.shields.io/badge/06-0891B2?style=for-the-badge"/>

**REPORT GENERATION**

Generate an annotated image and inspection summary.

</td>
</tr>
<tr><td align="center">↓</td></tr>
<tr>
<td align="center">

<img src="https://img.shields.io/badge/07-0F766E?style=for-the-badge"/>

**LOCATION INTEGRATION**

Optionally attach GPS coordinates and display Google Maps.

</td>
</tr>
<tr><td align="center">↓</td></tr>
<tr>
<td align="center">

<img src="https://img.shields.io/badge/08-0F766E?style=for-the-badge"/>

**FINAL DETECTION REPORT**

Display detection results, class counts and inspection details.

</td>
</tr>
</table>

</div>

*The GPS workflow is optional and can run independently of image detection.*

---

## 04 | SYSTEM ARCHITECTURE

<div align="center">

<table align="center" width="95%">
<tr>
<td align="center">

**USER INTERFACE**

HTML5 · CSS3 · JavaScript

</td>
</tr>
<tr><td align="center">↓</td></tr>
<tr>
<td align="center">

**FLASK BACKEND**

Request Handling · Image Validation · Routing

</td>
</tr>
<tr><td align="center">↓</td></tr>
<tr>
<td align="center">

**YOLOv8 DETECTION ENGINE**

Trained Model · Object Detection · Bounding Boxes

</td>
</tr>
<tr><td align="center">↓</td></tr>
<tr>
<td align="center">

**IMAGE ANALYSIS**

Class Counts · Confidence · Severity Heuristics

</td>
</tr>
<tr><td align="center">↓</td></tr>
<tr>
<td align="center">

**REPORTING MODULE**

Annotated Image · Inspection Summary · Priority

</td>
</tr>
<tr><td align="center">↓</td></tr>
<tr>
<td align="center">

**OPTIONAL LOCATION MODULE**

Browser Geolocation · Google Maps

</td>
</tr>
</table>

</div>

---

## 05 | TECHNOLOGY STACK

### Programming Language

<div align="center">

<img src="https://skillicons.dev/icons?i=python&theme=dark"/>

</div>

### Artificial Intelligence & Computer Vision

<div align="center">

<img src="https://skillicons.dev/icons?i=pytorch,opencv&theme=dark"/>

<br/><br/>

<img src="https://img.shields.io/badge/Ultralytics-YOLOv8-8B5CF6?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Computer%20Vision-0891B2?style=for-the-badge"/>

</div>

### Web Development

<div align="center">

<img src="https://skillicons.dev/icons?i=flask,html,css,js&theme=dark"/>

</div>

### Tools & Platforms

<div align="center">

<img src="https://skillicons.dev/icons?i=git,github,vscode&theme=dark"/>

<br/><br/>

<img src="https://img.shields.io/badge/Google%20Maps-4285F4?style=for-the-badge&logo=googlemaps&logoColor=white"/>
<img src="https://img.shields.io/badge/Pillow-Image%20Processing-0F766E?style=for-the-badge"/>

</div>

---

## 06 | DATASET INFORMATION

The repository contains a YOLO-format dataset configured for three road-related object classes.

### Dataset Distribution

| Dataset Split | Images | Labels |
|---|---:|---:|
| Training | 3,033 | 3,033 |
| Validation | 491 | 491 |
| Testing | 246 | 246 |
| **Total** | **3,770** | **3,770** |

### Detection Classes

| Class ID | Class Name |
|---:|---|
| 0 | Drain Hole |
| 1 | Pothole |
| 2 | Sewer Cover |

The dataset export configuration is available in:

```text
dataset/data.yaml
```

The accompanying dataset attribution and export information are retained within the dataset directory.

---

## 07 | PROJECT STRUCTURE

```text
AI-Pothole-Detection-System/
│
├── app.py
├── train.py
├── predict.py
├── predict_details.py
├── resume.py
│
├── requirements.txt
├── requirements-dev.txt
├── .env.example
├── .gitignore
├── README.md
│
├── model/
│   └── best.pt
│
├── yolov8n.pt
│
├── templates/
│   ├── index.html
│   ├── result.html
│   └── result.txt
│
├── dataset/
│   ├── data.yaml
│   ├── train/
│   ├── valid/
│   └── test/
│
├── datasets/
│   └── coco8/
│
├── tests/
│   └── test_app_helpers.py
│
└── .github/
    └── workflows/
        └── quality.yml
```

The Flask application creates the following directories automatically at runtime:

```text
static/
├── uploads/
└── results/
```

Original uploaded images are removed after processing, while annotated output images are saved in the results directory.

---

## 08 | INSTALLATION & SETUP

### Prerequisites

- Python 3.10 or newer.
- Git.
- Trained YOLOv8 weights.
- Modern web browser.
- Internet access for downloading dependencies.

### Step 1 | Clone the repository

```bash
git clone https://github.com/datasnitch/AI-Pothole-Detection-System.git

cd AI-Pothole-Detection-System
```

### Step 2 | Create a virtual environment

**macOS / Linux**

```bash
python3 -m venv .venv

source .venv/bin/activate
```

**Windows PowerShell**

```powershell
py -m venv .venv

.venv\Scripts\Activate.ps1
```

### Step 3 | Install dependencies

```bash
python -m pip install --upgrade pip

pip install -r requirements.txt
```

For hardware-specific PyTorch installation, refer to:

[Official PyTorch Installation Guide](https://pytorch.org/get-started/locally/)

### Step 4 | Configure the application

The optional application configuration is documented in:

```text
.env.example
```

The file is a reference; Flask does not automatically load it.

### Step 5 | Run the application

```bash
python app.py
```

### Step 6 | Open the application

```text
http://127.0.0.1:5000
```

---

## 09 | HOW TO USE

1. Open the application in your browser.
2. Upload a road image in JPG, JPEG, PNG or WebP format.
3. Optionally grant permission to capture GPS coordinates.
4. Start the detection process.
5. Wait for YOLOv8 inference to finish.
6. Review the annotated image.
7. Examine the detected classes and confidence scores.
8. Review the inspection summary and optional map.

---

## 10 | DETECTION REPORT & ANALYSIS

The system displays the following report information:

| Metric | Description |
|---|---|
| Potholes Detected | Count of detections labelled Pothole |
| Total Detections | Total objects detected across all classes |
| Class Breakdown | Count of each detected class |
| Average Confidence | Mean confidence of returned detections |
| Pothole Severity | Highest image-relative severity tier |
| Suggested Priority | Rule-based priority classification |
| Repair Estimate | Illustrative repair-cost value |
| GPS Coordinates | Optional browser-provided location |
| Report Timestamp | Inspection date and time |

### Severity Classification

Severity is estimated using the detected bounding-box area as a proportion of the original image area.

| Area Ratio | Severity |
|---|---|
| Below 1.5% | Small |
| 1.5% to below 5% | Medium |
| 5% or above | Large |

### Priority Classification

| Condition | Priority | Illustrative Cost |
|---|---|---:|
| No pothole found | No Pothole | Not estimated |
| Small pothole | Low | ₹3,000 |
| Medium pothole | Medium | ₹8,000 |
| Large pothole | High | ₹20,000 |
| Large pothole with at least 3 pothole detections | Critical | ₹50,000 |

> **Important:** Severity, priority and repair costs are demonstration heuristics, not validated engineering measurements or official municipal estimates. Bounding-box area does not establish actual pothole depth or dimensions. Model confidence is not equivalent to model accuracy.

---

## 11 | COMMAND-LINE PREDICTION

The project also provides command-line scripts for running model predictions.

### Run prediction

```bash
python predict.py \
    --source dataset/test/images \
    --weights model/best.pt \
    --conf 0.25
```

### Detailed detection output

```bash
python predict_details.py \
    --source dataset/test/images \
    --weights model/best.pt
```

### View available options

```bash
python predict.py --help

python predict_details.py --help
```

---

## 12 | MODEL TRAINING

The training script uses the dataset configuration and initial YOLOv8 weights.

### Start training

```bash
python train.py \
    --epochs 30 \
    --imgsz 640 \
    --batch 8 \
    --device auto
```

The training script supports automatic device selection:

- NVIDIA CUDA
- Apple Silicon MPS
- CPU

### Resume training

```bash
python resume.py \
    --weights runs/detect/road-damage/weights/last.pt
```

Training results are saved under:

```text
runs/detect/
```

---

## 13 | SCREENSHOTS & APPLICATION DEMO

Capture screenshots from the running application and add them to this repository.

Recommended structure:

```text
docs/
└── screenshots/
    ├── home.png
    ├── result.png
    └── location-map.png
```

Once uploaded, display them in this section:

```markdown
![Application Home Page](docs/screenshots/home.png)

![Pothole Detection Results](docs/screenshots/result.png)

![Google Maps Location](docs/screenshots/location-map.png)
```

---

## 14 | TESTING & CODE QUALITY

Install development dependencies:

```bash
pip install -r requirements-dev.txt
```

Run unit tests:

```bash
pytest -q
```

Run Ruff checks:

```bash
ruff check app.py train.py predict.py predict_details.py resume.py tests
```

The GitHub Actions workflow is configured to run automated tests and lint checks for Python 3.11 and 3.12.

---

## 15 | CURRENT LIMITATIONS

- The current application performs image-upload-based inference; live video-stream detection is not implemented.
- GPS functionality depends on browser location permission.
- Location is not inferred from the uploaded image.
- The report uses rule-based calculations rather than an LLM-generated narrative.
- Severity is based on relative bounding-box area and does not measure physical dimensions.
- Repair estimates are illustrative fixed values.
- Verified precision, recall, mAP50 and mAP50-95 evaluation results are not yet published.
- The application is an academic prototype, not a certified road-safety inspection system.

---

## 16 | FUTURE ENHANCEMENTS

- [ ] Publish reproducible model evaluation metrics.
- [ ] Add screenshots and a demonstration video.
- [ ] Implement downloadable inspection reports.
- [ ] Integrate PostgreSQL for inspection history.
- [ ] Add batch image and video detection.
- [ ] Add REST API endpoints.
- [ ] Introduce model versioning and experiment tracking.
- [ ] Implement Docker-based deployment.
- [ ] Add municipal inspection dashboards.
- [ ] Explore mobile application integration.
- [ ] Add automated email notifications.

---

## 17 | AUTHOR

<div align="center">

**AKASH JADHAV**

M.Sc. Data Science & Big Data Analytics  
MIT World Peace University, Pune

<br/>

<a href="https://github.com/datasnitch">
<img src="https://img.shields.io/badge/GITHUB-datasnitch-181717?style=for-the-badge&logo=github&logoColor=white"/>
</a>

<a href="https://www.linkedin.com/in/akash-jadhav6815/">
<img src="https://img.shields.io/badge/LINKEDIN-CONNECT-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white"/>
</a>

<a href="https://akash-jadhavportfolio.netlify.app/">
<img src="https://img.shields.io/badge/PORTFOLIO-VISIT-0F766E?style=for-the-badge&logo=googlechrome&logoColor=white"/>
</a>

<br/><br/>

<img src="https://komarev.com/ghpvc/?username=datasnitch&label=PROJECT%20VIEWS&color=0891B2&style=flat-square"/>

<br/><br/>

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:0E9AA7,35:2563EB,70:174EA6,100:081225&height=130&section=footer&animation=twinkling"/>

**AI POTHOLE DETECTION SYSTEM**

*Computer Vision for Better Road Awareness*

</div>
