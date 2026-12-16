# Hardware Connections

## System Architecture

The system uses three main processing and control units:

1. ESP32-CAM: Captures live video and streams it over Wi-Fi.
2. Laptop: Processes the video using Python, OpenCV and MediaPipe.
3. Arduino Uno: Receives movement commands through USB serial communication and controls two servo motors.

## Communication

- ESP32-CAM to Laptop: Wi-Fi video streaming.
- Laptop to Arduino Uno: USB serial communication.
- Arduino Uno to Servos: PWM control signals.

## Power Distribution

- ESP32-CAM: Stable regulated supply according to its board specifications.
- Arduino Uno: USB connection to laptop.
- Servo motors: Separate regulated external 5V supply, subject to servo specifications.

## Important Safety Precautions

- Do not power multiple servos directly from the Arduino 5V pin.
- Connect external servo supply GND to Arduino GND.
- Do not connect the external servo supply positive terminal to Arduino 5V.
- Verify board pinouts and power requirements before connecting components.

## Status

Exact pin connections will be documented after identifying and testing the hardware components.
