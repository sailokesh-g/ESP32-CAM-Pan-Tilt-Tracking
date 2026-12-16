# Hardware Components

## Components Required

| S.No | Component | Purpose | Status |
|---|---|---|---|
| 1 | ESP32-CAM (OV2640) | Wireless video capture | Received - Testing Pending |
| 2 | Arduino Uno | Servo motor control | Received - Testing Pending |
| 3 | Servo Motor 1 | Pan movement | Received - Testing Pending |
| 4 | Servo Motor 2 | Tilt movement | Received - Testing Pending |
| 5 | Pan-Tilt Bracket | Camera mounting | Received - Testing Pending |
| 6 | 5V Power Supply | External servo power | Received - Testing Pending |
| 7 | USB Cable | Arduino programming | Received - Testing Pending |

## Testing Plan

Each component will be tested independently before complete system integration.

1. Verify ESP32-CAM power and camera output.
2. Verify Arduino Uno USB connection and code uploading.
3. Test each servo independently.
4. Verify pan-tilt bracket movement.
5. Verify external power supply voltage.
6. Integrate all components.

## Safety Notes

- Do not power multiple servos directly from the Arduino 5V pin.
- Use a suitable regulated external 5V supply for the servos.
- Connect external servo supply GND to Arduino GND.
- Verify component pinouts before making connections.
