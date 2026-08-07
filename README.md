# 🛡️ AI-Powered PPE (Personal Protective Equipment) Compliance System
> **A Real-Time Computer Vision & Deep Learning System for Automated Workplace Safety Monitoring**

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-000000?style=for-the-badge&logo=ultralytics)
![PyQt6](https://img.shields.io/badge/PyQt6-GUI-41CD52?style=for-the-badge&logo=qt)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-5C3EE8?style=for-the-badge&logo=opencv)

This project is an automated desktop compliance monitoring system designed for high-risk industrial environments such as construction sites and manufacturing plants. Powered by a custom-trained **YOLOv8** object detection model and a **PyQt6** desktop interface, the system inspects live video streams in real-time to ensure workers are wearing mandatory Personal Protective Equipment (PPE) such as hardhats and safety vests, immediately flagging non-compliance violations.

---

## 🌟 Key Features

- **Real-Time Object Detection:** Custom-trained **YOLOv8** model fine-tuned for high-accuracy detection of safety gear (hardhats, vests, masks) and safety violations.
- **Multi-Threaded Architecture:** Complete separation of frame capture (`OpenCV`) and deep learning inference (`YOLOv8`) from the main GUI thread using `QThread`, ensuring a seamless, freeze-free UI experience.
- **Dynamic Violation & Alarm Engine:** Immediate visual status changes (Red Hazard State vs. Green Safe State) and real-time logging upon detecting non-compliant personnel.
- **Smart Event Log Filtering:** State-aware logging filter that eliminates redundant entries generated across high FPS rates (~30 FPS), protecting memory and storage usage.
- **Asynchronous Signal/Slot Communication:** Asynchronous event-driven data flow between the detection engine and presentation layer using C++ backed `pyqtSignal`.

---

## 🏗️ System Architecture

```text
       ┌────────────────────────┐
       │     Live Video Feed    │
       └───────────┬────────────┘
                   │ (Frame / BGR)
                   ▼
       ┌────────────────────────┐
       │ DetectionThread (CPU)  │ ◄─── YOLOv8 (models/best.pt)
       └───────────┬────────────┘
                   │ (pyqtSignal)
                   ▼
       ┌────────────────────────┐
       │    PyQt6 GUI (Main)    │
       ├────────────────────────┤
       │ 1. BGR -> RGB Convert  │
       │ 2. Video Rendering     │
       │ 3. Alarm / Log Filter  │
       └────────────────────────┘