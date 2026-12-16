import cv2
import mediapipe as mp
import numpy as np

mp_face_mesh = mp.solutions.face_mesh

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Camera not detected!")
    exit()

face_mesh = mp_face_mesh.FaceMesh(
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=0.6,
    min_tracking_confidence=0.6
)

# Standard 3D facial reference points
face_3d = np.array([
    (0.0, 0.0, 0.0),
    (0.0, -330.0, -65.0),
    (-225.0, 170.0, -135.0),
    (225.0, 170.0, -135.0),
    (-150.0, -150.0, -125.0),
    (150.0, -150.0, -125.0)
], dtype=np.float64)

# Correct corresponding MediaPipe landmark IDs
landmark_ids = [1, 152, 33, 263, 61, 291]

smooth_yaw = 0.0
smooth_pitch = 0.0

neutral_yaw = None
neutral_pitch = None

threshold = 10
smoothing = 0.15

print("Face Direction Tracking Started!")
print("Look straight and press C to calibrate.")
print("Press Q to exit.")

while True:

    ret, frame = cap.read()

    if not ret:
        break

    height, width, _ = frame.shape

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(rgb)

    if results.multi_face_landmarks:

        face = results.multi_face_landmarks[0]

        face_2d = []

        for idx in landmark_ids:

            landmark = face.landmark[idx]

            x = int(landmark.x * width)
            y = int(landmark.y * height)

            face_2d.append((x, y))

            cv2.circle(
                frame,
                (x, y),
                4,
                (0, 255, 0),
                -1
            )

        face_2d = np.array(face_2d, dtype=np.float64)

        focal_length = width

        camera_matrix = np.array([
            [focal_length, 0, width / 2],
            [0, focal_length, height / 2],
            [0, 0, 1]
        ], dtype=np.float64)

        distortion = np.zeros((4, 1))

        success, rotation_vector, translation_vector = cv2.solvePnP(
            face_3d,
            face_2d,
            camera_matrix,
            distortion,
            flags=cv2.SOLVEPNP_ITERATIVE
        )

        if success:

            rotation_matrix, _ = cv2.Rodrigues(rotation_vector)

            angles, _, _, _, _, _ = cv2.RQDecomp3x3(rotation_matrix)

            pitch = angles[0]
            yaw = angles[1]

            smooth_yaw = (
                0.85 * smooth_yaw + 0.15 * yaw
            )

            smooth_pitch = (
                0.85 * smooth_pitch + 0.15 * pitch
            )

            if neutral_yaw is not None:

                relative_yaw = smooth_yaw - neutral_yaw
                relative_pitch = smooth_pitch - neutral_pitch

                if relative_yaw > threshold:
                    direction = "RIGHT"

                elif relative_yaw < -threshold:
                    direction = "LEFT"

                elif relative_pitch > threshold:
                    direction = "UP"

                elif relative_pitch < -threshold:
                    direction = "DOWN"

                else:
                    direction = "CENTER"

                cv2.putText(
                    frame,
                    f"Direction: {direction}",
                    (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 255, 255),
                    2
                )

                cv2.putText(
                    frame,
                    f"Yaw: {relative_yaw:.1f}",
                    (20, 75),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 255, 0),
                    2
                )

                cv2.putText(
                    frame,
                    f"Pitch: {relative_pitch:.1f}",
                    (20, 110),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 255, 0),
                    2
                )

            else:

                cv2.putText(
                    frame,
                    "Look straight and press C",
                    (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (0, 255, 255),
                    2
                )

    else:

        cv2.putText(
            frame,
            "Face not detected",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 0, 255),
            2
        )

    cv2.imshow("Face Direction Tracking", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('c') and results.multi_face_landmarks:
        neutral_yaw = smooth_yaw
        neutral_pitch = smooth_pitch
        print("Neutral position calibrated!")

    elif key == ord('q'):
        break

cap.release()
face_mesh.close()
cv2.destroyAllWindows()