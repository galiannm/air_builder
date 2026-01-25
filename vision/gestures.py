import math
import config

def distance(a, b):
    return math.hypot(a.x - b.x, a.y - b.y)

def is_finger_extended(landmarks, tip_idx, pip_idx):
    wrist = landmarks[0]
    tip = landmarks[tip_idx]
    pip = landmarks[pip_idx]
    return distance(tip, wrist) > distance(pip, wrist)

def is_index_pointing(landmarks):
    if landmarks is None or len(landmarks) < 21:
        return False

    # Index must be extended
    if not is_finger_extended(landmarks, 8, 6):
        return False

    # Middle, ring, pinky must be curled
    if is_finger_extended(landmarks, 12, 10):  # middle
        return False
    if is_finger_extended(landmarks, 16, 14):  # ring
        return False
    if is_finger_extended(landmarks, 20, 18):  # pinky
        return False

    return True

def is_pinch(landmarks, threshold=config.PINCH_THRESHOLD):
    if landmarks is None or len(landmarks) < 21:
        return False

    thumb_tip = landmarks[4]
    index_tip = landmarks[8]
    return distance(thumb_tip, index_tip) < threshold

def closed_hand(landmarks):
    if landmarks is None or len(landmarks) < 21:
        return False

    # All four fingers curled
    for tip_idx, pip_idx in [(8, 6), (12, 10), (16, 14), (20, 18)]:
        if is_finger_extended(landmarks, tip_idx, pip_idx):
            return False
    return True

def open_hand(landmarks):
    if landmarks is None or len(landmarks) < 21:
        return False

    # All four fingers extended
    for tip_idx, pip_idx in [(8, 6), (12, 10), (16, 14), (20, 18)]:
        if not is_finger_extended(landmarks, tip_idx, pip_idx):
            return False
    return True
