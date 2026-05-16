"""
detector.py — HudaVision
All detection & tracking logic lives here.
No UI code. Safe to edit model settings without touching the dashboard.
"""

import cv2
import time
import numpy as np
from ultralytics import YOLO
from collections import defaultdict
from datetime import datetime
import os

# ─────────────────────────────────────────────
#  Model — loaded once, shared across panels
# ─────────────────────────────────────────────
print("[Vision] Loading YOLOv8 model...")
model = YOLO("yolov8n.pt")          # auto-downloads if missing
print("[Vision] ✓ Model ready ")

os.makedirs("screenshots", exist_ok=True)
os.makedirs("input",       exist_ok=True)
os.makedirs("output",      exist_ok=True)

# ─────────────────────────────────────────────
#  Internal state
# ─────────────────────────────────────────────
TRAIL_LEN    = 28
_track_colors: dict = {}
_stop_flags          = {"webcam": False, "video": False}

# ─────────────────────────────────────────────
#  Helpers
# ─────────────────────────────────────────────
def get_color(tid: int) -> tuple:
    """Return a consistent BGR color for a given track ID."""
    if tid not in _track_colors:
        np.random.seed(int(tid) * 7 + 3)
        _track_colors[tid] = tuple(int(c) for c in np.random.randint(80, 230, 3))
    return _track_colors[tid]


def draw_label(img, text: str, x1: int, y1: int, color: tuple):
    """Draw a filled-background label above a bounding box."""
    font = cv2.FONT_HERSHEY_SIMPLEX
    (tw, th), _ = cv2.getTextSize(text, font, 0.52, 1)
    cv2.rectangle(img, (x1, y1 - th - 8), (x1 + tw + 8, y1), color, -1)
    cv2.putText(img, text, (x1 + 4, y1 - 4), font, 0.52, (255, 255, 255), 1)


def draw_hud(img, fps: float, obj_count: int):
    """Minimal FPS / object-count overlay on the frame."""
    cv2.rectangle(img, (0, 0), (190, 48), (0, 0, 0), -1)
    cv2.putText(img, f"FPS {fps:5.1f}",    (8, 18), cv2.FONT_HERSHEY_SIMPLEX, 0.58, (0, 255, 150), 2)
    cv2.putText(img, f"OBJ {obj_count}",   (8, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.58, (0, 200, 255), 2)


# ─────────────────────────────────────────────
#  Core generator  (webcam + video share this)
# ─────────────────────────────────────────────
def run_detection(source, conf: float, show_trails: bool,
                  show_labels: bool, stop_key: str):
    """
    Yields (rgb_frame, fps, current_ids, unique_ids, frame_num, class_counts)
    one iteration per frame. Caller decides how to render stats.
    """
    cap = cv2.VideoCapture(source)
    if not cap.isOpened():
        yield None, 0.0, 0, 0, 0, {}
        return

    track_history: dict = defaultdict(list)
    _track_colors.clear()
    _stop_flags[stop_key] = False

    frame_num  = 0
    unique_ids: set = set()
    prev_time  = time.time()

    while cap.isOpened():
        if _stop_flags[stop_key]:
            break

        ret, frame = cap.read()
        if not ret:
            if isinstance(source, str):          # loop video
                cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
                continue
            break

        frame_num += 1
        results = model.track(
            frame,
            persist = True,
            verbose = False,
            tracker = "bytetrack.yaml",
            conf    = conf,
            iou     = 0.5,
        )

        annotated    = frame.copy()
        class_counts: dict = {}
        current_ids: set   = set()

        if results[0].boxes is not None and results[0].boxes.id is not None:
            boxes   = results[0].boxes.xyxy.cpu().numpy()
            ids     = results[0].boxes.id.int().cpu().tolist()
            classes = results[0].boxes.cls.int().cpu().tolist()
            confs   = results[0].boxes.conf.cpu().tolist()
            names   = results[0].names

            for box, tid, cls, conf_val in zip(boxes, ids, classes, confs):
                x1, y1, x2, y2 = map(int, box)
                label = names[cls]
                color = get_color(tid)

                cv2.rectangle(annotated, (x1, y1), (x2, y2), color, 2)

                if show_labels:
                    draw_label(annotated, f"{label} #{tid} {conf_val:.0%}", x1, y1, color)

                if show_trails:
                    cx, cy = (x1 + x2) // 2, (y1 + y2) // 2
                    track_history[tid].append((cx, cy))
                    if len(track_history[tid]) > TRAIL_LEN:
                        track_history[tid].pop(0)
                    pts = track_history[tid]
                    for i in range(1, len(pts)):
                        t = max(1, int((i / len(pts)) * 3))
                        cv2.line(annotated, pts[i - 1], pts[i], color, t)

                class_counts[label] = class_counts.get(label, 0) + 1
                current_ids.add(tid)
                unique_ids.add(tid)

        now       = time.time()
        fps       = 1.0 / max(now - prev_time, 1e-6)
        prev_time = now

        draw_hud(annotated, fps, len(current_ids))

        rgb = cv2.cvtColor(annotated, cv2.COLOR_BGR2RGB)
        yield rgb, fps, len(current_ids), len(unique_ids), frame_num, class_counts

    cap.release()


# ─────────────────────────────────────────────
#  Stop controls
# ─────────────────────────────────────────────
def stop_webcam():
    _stop_flags["webcam"] = True

def stop_video():
    _stop_flags["video"] = True


# ─────────────────────────────────────────────
#  Snapshot
# ─────────────────────────────────────────────
def save_snapshot(rgb_frame) -> str:
    """Save current frame to screenshots/. Returns status message."""
    if rgb_frame is None:
        return "⚠️ No frame available"
    ts   = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = os.path.join("screenshots", f"snap_{ts}.jpg")
    bgr  = cv2.cvtColor(np.array(rgb_frame), cv2.COLOR_RGB2BGR)
    cv2.imwrite(path, bgr)
    return f"✅  Saved → {path}"