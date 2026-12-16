import cv2
from ultralytics import YOLO

# Load YOLO model
print("Loading YOLO model...")
model = YOLO("yolo26n.pt")

# Open laptop webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("ERROR: Webcam not detected!")
    exit()

print("Human Detection Started!")
print("Press Q to exit.")

while True:

    ret, frame = cap.read()

    if not ret:
        print("Failed to capture frame")
        break

    height, width, _ = frame.shape

    # Run YOLO detection
    results = model(frame, verbose=False)

    # Camera frame centre
    frame_cx = width // 2
    frame_cy = height // 2

    cv2.circle(frame, (frame_cx, frame_cy), 5, (255, 0, 0), -1)

    for result in results:

        for box in result.boxes:

            class_id = int(box.cls[0])

            # Detect only people
            if class_id == 0:

                x1, y1, x2, y2 = map(int, box.xyxy[0])

                # Calculate person centre
                center_x = (x1 + x2) // 2
                center_y = (y1 + y2) // 2

                # Draw bounding box
                cv2.rectangle(
                    frame,
                    (x1, y1),
                    (x2, y2),
                    (0, 255, 0),
                    2
                )

                # Draw centre point
                cv2.circle(
                    frame,
                    (center_x, center_y),
                    6,
                    (0, 0, 255),
                    -1
                )

                # Display label
                cv2.putText(
                    frame,
                    "PERSON",
                    (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 255, 0),
                    2
                )

                print(
                    f"Person Centre: X={center_x}, Y={center_y}"
                )

    cv2.imshow("YOLO Human Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()