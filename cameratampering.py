
# ========================================================
# CAMERA TAMPERING
# ========================================================

import cv2
import numpy as np
from ultralytics import YOLO

# ====== CONFIG ======
BLACKOUT_THRESHOLD_PERCENT = 70
DARK_PIXEL_VALUE = 40
MOVEMENT_MAGNITUDE_THRESHOLD = 5.0
CLOSE_OBJECT_RATIO = 0.8

# Load YOLO model
model = YOLO("yolov8n.pt")

cap = cv2.VideoCapture(0)

# Reduce buffering (important for latency)
cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

# Function to always grab the latest frame
def read_latest_frame(cap):
    for _ in range(5):  # discard a few frames
        cap.grab()
    ret, frame = cap.read()
    return ret, frame

# Grab initial frame
ret, prev_frame = read_latest_frame(cap)
if not ret or prev_frame is None:
    print("❌ Cannot open camera stream")
    exit()
prev_gray = cv2.cvtColor(prev_frame, cv2.COLOR_BGR2GRAY)

# ====== Detection Functions ======
def detect_camera_covered(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    dark_pixels = np.sum(gray < DARK_PIXEL_VALUE)
    total_pixels = gray.size
    percent_dark = (dark_pixels / total_pixels) * 100
    return percent_dark >= BLACKOUT_THRESHOLD_PERCENT

def detect_camera_moved(prev_gray, gray):
    flow = cv2.calcOpticalFlowFarneback(prev_gray, gray, None,
                                        pyr_scale=0.5, levels=3, winsize=15,
                                        iterations=3, poly_n=5, poly_sigma=1.2, flags=0)
    mag, _ = cv2.cartToPolar(flow[..., 0], flow[..., 1])
    avg_magnitude = np.mean(mag)
    return avg_magnitude > MOVEMENT_MAGNITUDE_THRESHOLD

# ====== Main Loop ======
while True:
    ret, frame = read_latest_frame(cap)
    if not ret or frame is None:
        print("⚠️ Skipped a corrupted frame")
        continue

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # 1. Check if camera is covered
    camera_covered = detect_camera_covered(frame)

    # 2. Detect if object too close
    object_too_close = False
    results = model(frame, verbose=False)
    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            label = model.names[cls]
            conf = float(box.conf[0])
            if label == "person" and conf > 0.6:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                height = y2 - y1
                if height > frame.shape[0] * CLOSE_OBJECT_RATIO:
                    object_too_close = True
                    break
        if object_too_close:
            break

    # Display alerts based on priority
    if camera_covered:
        cv2.putText(frame, "CAMERA COVERED!", (50, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 255), 3)
    elif object_too_close:
        cv2.putText(frame, "OBJECT TOO CLOSE!", (50, 100),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 165, 255), 3)
    else:
        if detect_camera_moved(prev_gray, gray):
            cv2.git initputText(frame, "CAMERA MOVED!", (50, 150),
                        cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 0, 0), 3)

    # Update previous frame
    prev_gray = gray.copy()

    # Show output
    cv2.imshow("Camera Tampering Detection (Low Latency)", frame)

    # Press ESC to quit
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()

