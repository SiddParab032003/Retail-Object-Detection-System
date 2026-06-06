# Retail Object Detection System

## Project Overview

This project is a real-time object detection and tracking system developed using YOLOv8 and computer vision techniques. The system detects objects through webcam or video input, tracks them across frames, and applies business logic for object monitoring and reminder generation.

The project demonstrates object detection, tracking, custom model training, dashboard integration, and real-time monitoring.

---

## Features

* Real-time Object Detection using YOLOv8
* Object Tracking using BoT-SORT
* Custom Product Detection using Custom-Trained Model
* Shopping / To-Do Item Monitoring
* Cart Zone Logic for Pickup Verification
* Dashboard Visualization
* Webcam and Video Support
* Real-Time Notifications

---

## Technologies Used

* Python
* YOLOv8
* OpenCV
* Tkinter
* Pillow (PIL)
* BoT-SORT Tracking
* RoboFlow
* NumPy

---

## System Architecture

Camera / Video Input

↓

YOLO Object Detection

↓

Object Tracking (BoT-SORT)

↓

Business Logic Layer

↓

Dashboard + Notifications

↓

Storage / State Management

---

## Models Used

### Pretrained Model

**YOLOv8n**

Used for:

* Generic Object Detection
* Real-Time Inference
* Baseline Detection Pipeline

### Custom Model

**best.pt**

Used for:

* Retail Product Recognition
* Custom Object Detection
* Domain Specific Detection

---

## Project Workflow

1. Input is captured through webcam or video

2. YOLO detects objects and generates bounding boxes

3. Tracking algorithm assigns IDs

4. Business logic checks whether detected object exists in shopping list

5. Cart zone logic validates pickup

6. Dashboard updates object status

---

## Installation

Clone Repository:

```bash
git clone https://github.com/SiddParab032003/Retail-Object-Detection-System.git
```

Install Dependencies:

```bash
pip install -r requirements.txt
```

Run Project:

```bash
python main.py
```

---

## Project Structure

main.py

smart_dashboard.py

video_detection.py

shopping_data.py

save_data.py

train_model.py

---

## Results

* Real-Time Object Detection Achieved

* Custom Product Recognition Implemented

* Tracking Across Frames Implemented

* Dashboard Monitoring Developed

* Pickup Verification Logic Implemented

---

## Future Scope

* Multi Product Support

* Mobile Integration

* Cloud Deployment

* Improved Accuracy Using Larger Datasets

* Predictive Analytics Integration

---

## Author

Siddharth Parab
