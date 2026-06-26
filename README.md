# 🛣️ AI Smart Pothole Detection & Reporting System

> **AI-powered Road Damage Detection using YOLOv8, Flask, OpenCV and GPS Location Tracking**

![Python](https://img.shields.io/badge/Python-3.11-blue)
![YOLOv8](https://img.shields.io/badge/YOLO-v8-red)
![Flask](https://img.shields.io/badge/Flask-Web_App-black)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer_Vision-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

# 📌 Project Overview

AI Smart Pothole Detection & Reporting System is an intelligent web application that automatically detects potholes from uploaded road images using the YOLOv8 object detection model.

The application also captures the user's GPS location, analyzes the detected damage, estimates its severity, assigns a repair priority, estimates repair costs, and generates an AI-based road damage report.

This project demonstrates how Artificial Intelligence and Computer Vision can assist municipal corporations in identifying damaged roads efficiently.

---

# 🚀 Features

✅ AI-based pothole detection using YOLOv8

✅ Real-time image upload

✅ GPS Location Capture

✅ Google Maps Integration

✅ Automatic Severity Analysis

✅ Priority Ranking (Critical / High / Medium / Low)

✅ Estimated Road Repair Cost

✅ AI Generated Damage Report

✅ Professional Dashboard UI

✅ Responsive Web Interface

---

# 🧠 AI Workflow

```text
Road Image
      │
      ▼
Image Upload
      │
      ▼
YOLOv8 Detection Model
      │
      ▼
Pothole Detection
      │
      ▼
Severity Analysis
      │
      ▼
Priority Ranking
      │
      ▼
Repair Cost Estimation
      │
      ▼
GPS Mapping
      │
      ▼
AI Road Damage Report
```

---

# 🏗️ System Architecture

```text
User
 │
 ▼
Upload Image + GPS Location
 │
 ▼
Flask Backend
 │
 ▼
YOLOv8 AI Model
 │
 ▼
Damage Detection
 │
 ▼
Severity Classification
 │
 ▼
Priority Ranking
 │
 ▼
Repair Cost Estimation
 │
 ▼
Google Maps Integration
 │
 ▼
AI Road Damage Report
```

---

# 🛠 Tech Stack

| Technology  | Purpose                |
| ----------- | ---------------------- |
| Python      | Backend                |
| Flask       | Web Framework          |
| YOLOv8      | AI Object Detection    |
| OpenCV      | Image Processing       |
| Ultralytics | AI Model               |
| HTML5       | Frontend               |
| CSS3        | UI Design              |
| JavaScript  | GPS Location           |
| Google Maps | Location Visualization |
| Git         | Version Control        |
| GitHub      | Project Hosting        |

---

# 📂 Project Structure

```
AI-Pothole-Detection-System
│
├── app.py
├── predict.py
├── train.py
├── requirements.txt
├── README.md
│
├── model/
│     └── best.pt
│
├── templates/
│     ├── index.html
│     └── result.html
│
├── static/
│     ├── uploads/
│     └── results/
│
└── dataset/
```

---

# 📸 Screenshots

## Home Page

```
Add screenshot here
```

Example:

```
images/home.png
```

---

## Detection Result

```
Add screenshot here
```

Example:

```
images/result.png
```

---

## Google Maps Integration

```
Add screenshot here
```

Example:

```
images/maps.png
```

---

# ⚙ Installation

Clone the repository

```bash
git clone https://github.com/datasnitch/AI-Pothole-Detection-System.git
```

Go inside project

```bash
cd AI-Pothole-Detection-System
```

Create virtual environment

```bash
python -m venv venv
```

Activate

Windows

```bash
venv\Scripts\activate
```

Mac/Linux

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run

```bash
python app.py
```

Open

```
http://127.0.0.1:5000
```

---

# 📊 AI Detection Report

The application automatically generates:

* Number of Potholes
* Overall Severity
* Repair Priority
* Estimated Repair Cost
* GPS Coordinates
* Google Maps Link
* Detection Timestamp

---

# 🎯 Current Capabilities

* AI Detection
* GPS Tracking
* Road Damage Report
* Severity Analysis
* Priority Ranking
* Repair Cost Estimation
* Interactive Map
* Responsive Dashboard

---

# 🔮 Future Enhancements

* Crack Detection
* Road Patch Detection
* Multiple Damage Classification
* Live Camera Detection
* Video Processing
* Municipal Dashboard
* PostgreSQL Database
* User Authentication
* PDF Report Generation
* Email Notifications
* Cloud Deployment
* Docker Support
* REST API
* Mobile Application

---

# 👨‍💻 Author

**Akash Jadhav**

B.Sc. Computer Science Hons

MIT World Peace University

GitHub

https://github.com/datasnitch

---

# ⭐ Support

If you found this project useful,

⭐ Star this repository

🍴 Fork this repository

📢 Share it with others

---

# 📄 License

This project is developed for academic and educational purposes.
