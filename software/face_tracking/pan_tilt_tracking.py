import cv2
from ultralytics import YOLO

model = YOLO("yolo26n.pt")
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Webcam not detected!")
    exit()

pan_angle = 90.0
tilt_angle = 90.0

Kp = 0.035
deadband = 25
smoothing = 0.08
box_scale = 0.75

smooth_x = None
smooth_y = None

print("Smooth Pan-Tilt Tracking Started!")
print("Press Q to exit.")

while True:
    ret, frame = cap.read()

    if not ret:
        break

    height, width, _ = frame.shape

    center_x = width // 2
    center_y = height // 2

    results = model(frame, verbose=False)

    cv2.circle(frame, (center_x, center_y), 6, (255, 0, 0), -1)

    for result in results:
        for box in result.boxes:

            if int(box.cls[0]) == 0:

                x1, y1, x2, y2 = map(int, box.xyxy[0])

                person_x = (x1 + x2) // 2
                person_y = (y1 + y2) // 2

                # Smooth the person's centre position
                if smooth_x is None:
                    smooth_x = person_x
                    smooth_y = person_y

                smooth_x = 0.8 * smooth_x + 0.2 * person_x
                smooth_y = 0.8 * smooth_y + 0.2 * person_y

                error_x = smooth_x - center_x
                error_y = smooth_y - center_y

                if abs(error_x) < deadband:
                    error_x = 0

                if abs(error_y) < deadband:
                    error_y = 0

                target_pan = 90 + Kp * error_x
                target_tilt = 90 + Kp * error_y

                pan_angle += smoothing * (target_pan - pan_angle)
                tilt_angle += smoothing * (target_tilt - tilt_angle)

                pan_angle = max(0, min(180, pan_angle))
                tilt_angle = max(0, min(180, tilt_angle))

                # Make the displayed bounding box smaller
                box_width = int((x2 - x1) * box_scale)
                box_height = int((y2 - y1) * box_scale)

                small_x1 = int(person_x - box_width / 2)
                small_y1 = int(person_y - box_height / 2)
                small_x2 = int(person_x + box_width / 2)
                small_y2 = int(person_y + box_height / 2)

                cv2.rectangle(
                    frame,
                    (small_x1, small_y1),
                    (small_x2, small_y2),
                    (0, 255, 0),
                    2
                )

                cv2.circle(
                    frame,
                    (int(smooth_x), int(smooth_y)),
                    6,
                    (0, 0, 255),
                    -1
                )

                break

    cv2.putText(frame, f"Pan: {pan_angle:.1f}",
                (20, 35), cv2.FONT_HERSHEY_SIMPLEX,
                0.7, (0, 255, 255), 2)

    cv2.putText(frame, f"Tilt: {tilt_angle:.1f}",
                (20, 65), cv2.FONT_HERSHEY_SIMPLEX,
                0.7, (0, 255, 255), 2)

    cv2.imshow("Smooth Pan-Tilt Tracking", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()