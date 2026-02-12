import cv2
import mediapipe as mp
import time

print("Script started")

mp_pose = mp.solutions.pose
pose = mp_pose.Pose()
mp_drawing = mp.solutions.drawing_utils

cap = cv2.VideoCapture(1)
prev_hip_y = None
fall_threshold = 50

print("Starting camera. Press 'q' to quit.")

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    result = pose.process(rgb_frame)

    if result.pose_landmarks:
        mp_drawing.draw_landmarks(
            frame, result.pose_landmarks, mp_pose.POSE_CONNECTIONS)

        hip_landmark = result.pose_landmarks.landmark[24]
        hip_y = hip_landmark.y * frame.shape[0]
        if prev_hip_y:
            movement = abs(hip_y - prev_hip_y)
            if movement > fall_threshold:
                cv2.putText(frame, "FALL DETECTED!", (50, 100),
                            cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 4)
                print("Fall Detected!")
        prev_hip_y = hip_y
    cv2.imshow("Emergency Assistant - Camera", frame)
    if cv2.waitKey(10) & 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()

