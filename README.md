<img width="1276" height="607" alt="image" src="https://github.com/user-attachments/assets/01a6f741-fa54-4b75-9970-c5adcda0ca25" /># AI-Based ESP32-CAM Pan-Tilt Tracking System

An intelligent camera tracking system combining computer vision, wireless video streaming and embedded motion control.

## 1. Project Overview

This project aims to develop an intelligent pan-tilt camera system using an ESP32-CAM mounted on a dual-axis servo bracket.

The ESP32-CAM captures live video and streams it wirelessly to a laptop. Python-based computer vision processes the video to detect facial landmarks and estimate human head orientation.

The laptop calculates the required camera movement and sends commands to an Arduino Uno through serial communication. The Arduino controls two servo motors to adjust the camera's pan and tilt.

## 2. Objectives

- Capture and stream live video using ESP32-CAM.
- Detect facial landmarks using MediaPipe.
- Estimate head orientation in real time.
- Calculate pan and tilt movement.
- Control servo motors using Arduino Uno.
- Achieve smooth and stable camera tracking.

## 3. System Architecture

ESP32-CAM (OV2640)
        |
        | Wi-Fi Video Stream
        v
Laptop (Python + OpenCV)
        |
        v
MediaPipe Face Mesh
        |
        v
Head Pose Estimation
        |
        v
Pan-Tilt Angle Calculation
        |
        | USB Serial
        v
Arduino Uno
        |
        v
Two Servo Motors
        |
        v
Pan-Tilt Camera Movement

## 4. Hardware Requirements

- ESP32-CAM with OV2640 camera
- Arduino Uno
- Two servo motors
- Dual-axis pan-tilt bracket
- Regulated 5V power supply for servos
- USB cable for Arduino
- Laptop or computer

## 5. Software and Technologies

- Python
- OpenCV
- MediaPipe Face Mesh
- NumPy
- Ultralytics YOLO
- Arduino IDE
- Serial Communication

## 6. Working Principle

1. Image Acquisition: ESP32-CAM captures and streams live video over Wi-Fi.
2. Face Detection: OpenCV and MediaPipe process the incoming frames and identify facial landmarks.
3. Head Pose Estimation: The system estimates head orientation and identifies directional changes.
4. Motion Control: The laptop sends movement commands to Arduino Uno, which controls the pan and tilt servos.

## 7. Repository Structure

software/
    face_tracking/
        face_direction_tracking.py
        human_detection.py
        pan_tilt_tracking.py
    esp32_cam/
    arduino/

hardware/
docs/
images/

README.md
requirements.txt
.gitignore

## 8. Current Development Status

### Completed
- Python development environment configured.
- OpenCV installed and tested.
- MediaPipe Face Mesh implemented.
- Facial landmark detection achieved.
- Head pose estimation implemented.
- LEFT, RIGHT, UP, DOWN and CENTER mapping tested using laptop webcam.

### In Progress
- Hardware component verification.
- ESP32-CAM camera testing.
- Arduino and servo motor testing.

### Planned
- ESP32-CAM Wi-Fi video streaming.
- Pan-tilt hardware integration.
- Python-to-Arduino serial communication.
- Real-time camera movement.
- Tracking stability and performance testing.

## 9. Installation

Clone the repository:

    git clone https://github.com/sailokesh-g/ESP32-CAM-Pan-Tilt-Tracking

Navigate into the project:

    cd ESP32-CAM-Pan-Tilt-Tracking

Create a virtual environment:

    python -m venv yolo_env

Activate it on Windows:

    .\yolo_env\Scripts\Activate.ps1

Install dependencies:

    pip install -r requirements.txt

Run face direction tracking:

    python software/face_tracking/face_direction_tracking.py

## 10. Future Improvements

- Improve head-pose estimation accuracy.
- Implement smooth servo movement.
- Add target selection and tracking.
- Improve real-time processing performance.
- Develop a complete autonomous pan-tilt camera system.

## 11. Project Status

Currently under development.

The computer vision module has been implemented and tested using a laptop webcam. ESP32-CAM streaming and physical pan-tilt integration are planned.

---

Developed as a Robotics and Artificial Intelligence engineering project.
