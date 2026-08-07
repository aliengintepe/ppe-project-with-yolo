import sys
import cv2
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QPushButton, QLabel, QListWidget)
from PyQt6.QtGui import QImage, QPixmap
from PyQt6.QtCore import Qt
from detector import DetectionThread

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("AI-Powered PPE Compliance Monitoring System")
        self.setGeometry(100, 100, 1000, 600)

        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QHBoxLayout(main_widget)

        # LEFT PANEL (Video Screen and Buttons)
        left_layout = QVBoxLayout()
        self.video_label = QLabel("System Standby")
        self.video_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.video_label.setStyleSheet("background-color: black; color: white; min-width: 640px; min-height: 480px; font-size: 16px;")
        left_layout.addWidget(self.video_label)

        btn_layout = QHBoxLayout()
        self.start_btn = QPushButton("Start Inspection")
        self.start_btn.clicked.connect(self.start_system)
        
        self.stop_btn = QPushButton("Stop Inspection")
        self.stop_btn.clicked.connect(self.stop_system)
        
        btn_layout.addWidget(self.start_btn)
        btn_layout.addWidget(self.stop_btn)
        left_layout.addLayout(btn_layout)
        main_layout.addLayout(left_layout)

        # Right Panel 
        right_layout = QVBoxLayout()
        self.alarm_label = QLabel("SYSTEM INACTIVE")
        self.alarm_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.alarm_label.setStyleSheet("background-color: gray; color: white; font-size: 18px; font-weight: bold; min-height: 60px; border-radius: 5px;")
        right_layout.addWidget(self.alarm_label)

        right_layout.addWidget(QLabel("Event Logs:"))
        self.log_list = QListWidget()
        right_layout.addWidget(self.log_list)

        main_layout.addLayout(right_layout)
        self.thread = None

    def start_system(self):
        if self.thread is None or not self.thread.isRunning():
            # models/best.pt yolunu çağırıyoruz
            self.thread = DetectionThread(model_path="models/best.pt")
            self.thread.change_pixmap_signal.connect(self.update_image)
            self.thread.violation_signal.connect(self.update_alarm)
            self.thread.start()
            self.log_list.addItem("[SYSTEM] Inspection service activated.")

    def stop_system(self):
        if self.thread and self.thread.isRunning():
            self.thread.stop()
            self.video_label.clear()
            self.video_label.setText("Camera Stopped")
            self.alarm_label.setText("SYSTEM INACTIVE")
            self.alarm_label.setStyleSheet("background-color: gray; color: white; font-size: 18px; font-weight: bold; min-height: 60px; border-radius: 5px;")
            self.log_list.addItem("[SYSTEM] Inspection service stopped")

    def update_image(self, cv_img):
        rgb_image = cv2.cvtColor(cv_img, cv2.COLOR_BGR2RGB)
        h, w, ch = rgb_image.shape
        bytes_per_line = ch * w
        qt_format = QImage(rgb_image.data, w, h, bytes_per_line, QImage.Format.Format_RGB888)
        pixmap = qt_format.scaled(640, 480, Qt.AspectRatioMode.KeepAspectRatio)
        self.video_label.setPixmap(QPixmap.fromImage(pixmap))

    def update_alarm(self, is_violation, msg):
        if is_violation:
            self.alarm_label.setText(msg)
            self.alarm_label.setStyleSheet("background-color: #d9534f; color: white; font-size: 18px; font-weight: bold; min-height: 60px; border-radius: 5px;")
            
            if self.log_list.count() == 0 or msg != self.log_list.item(self.log_list.count()-1).text():
                self.log_list.addItem(f"[HAZARD] {msg}")
        else:
            self.alarm_label.setText("SAFE WORK AREA")
            self.alarm_label.setStyleSheet("background-color: #5cb85c; color: white; font-size: 18px; font-weight: bold; min-height: 60px; border-radius: 5px;")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())