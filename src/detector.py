import cv2
from PyQt6.QtCore import QThread, pyqtSignal
from ultralytics import YOLO

class DetectionThread(QThread):
    # Signals for communicating with the main GUI thread
    change_pixmap_signal = pyqtSignal(object) # Emits processed video frames
    violation_signal = pyqtSignal(bool, str) # Emits violation status and message

    def __init__(self, model_path="models/best.pt"):
        super().__init__()
        self.model_path = model_path
        self.running = True

    def run(self):
        # Modeli yüklüyoruz
        model = YOLO(self.model_path)
        cap = cv2.VideoCapture(0) 

        while self.running and cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break

            # Perform inference with a confidence threshold of 40%
            results = model(frame, conf=0.4)
            annotated_frame = results[0].plot()

            # Violation Control
            has_violation = False
            violation_msg = "SAFE WORK AREA"

            # Retrieve names of all detected classes in the current frame
            detected_classes = [model.names[int(box.cls[0])] for box in results[0].boxes]

            # Check detected labels against non-compliance keywords
            for item in detected_classes:
                if any(keyword in item.upper() for keyword in ["NO", "WITHOUT", "NO-HELMET", "NO-VEST"]):
                    has_violation = True
                    violation_msg = f"İHLAL TESPİT EDİLDİ: {item}"
                    break

           # Emit results back to the main UI thread via signals
            self.change_pixmap_signal.emit(annotated_frame)
            self.violation_signal.emit(has_violation, violation_msg)

        cap.release()

    def stop(self):
        self.running = False
        self.wait()