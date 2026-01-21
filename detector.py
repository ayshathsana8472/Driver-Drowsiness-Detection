import cv2
import mediapipe as mp
import math
import winsound
import time

mp_face = mp.solutions.face_mesh
face_mesh = mp_face.FaceMesh(refine_landmarks=True, max_num_faces=1)

RIGHT_EYE = [33, 160, 158, 133, 153, 144]

EAR_THRESHOLD = 0.27
FRAME_LIMIT = 30

counter = 0
alert_played = False
last_alert_time = 0
ALERT_COOLDOWN = 3   # seconds

def dist(p1, p2):
    return math.dist(p1, p2)

def detect_drowsiness(frame):
    global counter, alert_played, last_alert_time

    h, w, _ = frame.shape
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(rgb)

    status = "AWAKE"
    color = (0, 200, 0)
    ear = 0.0

    if results.multi_face_landmarks:
        face = results.multi_face_landmarks[0]
        p1, p2, p3, p4, p5, p6 = [face.landmark[i] for i in RIGHT_EYE]

        v1 = dist((p2.x*w, p2.y*h), (p6.x*w, p6.y*h))
        v2 = dist((p3.x*w, p3.y*h), (p5.x*w, p5.y*h))
        h1 = dist((p1.x*w, p1.y*h), (p4.x*w, p4.y*h))

        ear = (v1 + v2) / (2.0 * h1)

        if ear < EAR_THRESHOLD:
            counter += 1
            if counter >= FRAME_LIMIT:
                status = "DROWSY"
                color = (0, 0, 255)

                current_time = time.time()
                if not alert_played or current_time - last_alert_time > ALERT_COOLDOWN:
                    winsound.Beep(1200, 700)
                    alert_played = True
                    last_alert_time = current_time
        else:
            counter = 0
            alert_played = False

    return status, color, ear
