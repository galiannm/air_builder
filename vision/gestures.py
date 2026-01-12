import math
import config

def distance(a, b):
    return math.hypot(a.x - b.x, a.y - b.y)

def closed_hand(landmarks, threshold=config.FINGER_FOLD_THRESHOLD):
    if landmarks is None or len(landmarks) < 9:
        return False
    
    finger_tips = [landmarks[i] for i in [8, 12, 16, 20]]
    finger_mcps = [landmarks[i] for i in [5, 9, 13, 17]]
    
    for tip, mcp in zip(finger_tips, finger_mcps):
        if distance(tip, mcp) > threshold:
            return False
    return True

def open_hand(landmarks, threshold=config.HAND_OPEN_THRESHOLD):
    if landmarks is None or len(landmarks) < 9:
        return False
    
    finger_tips = [landmarks[i] for i in [8, 12, 16, 20]]
    finger_mcps = [landmarks[i] for i in [5, 9, 13, 17]]
    
    for tip, mcp in zip(finger_tips, finger_mcps):
        if distance(tip, mcp) < threshold:
            return False
    return True

def is_index_pointing(landmarks, threshold=config.POINTING_THRESHOLD):
    if landmarks is None or len(landmarks) < 9:
        return False
    tip = landmarks[8]
    pip = landmarks[6]
    mcp = landmarks[5]

    finger_tips = [landmarks[i] for i in [12, 16, 20]]
    finger_mcps = [landmarks[i] for i in [9, 13, 17]]
    
    for tip, mcp in zip(finger_tips, finger_mcps):
        if distance(tip, mcp) > threshold:
            return False

    return tip.y < pip.y < mcp.y

def is_pinch(landmarks, threshold=config.PINCH_THRESHOLD):
    if landmarks is None or len(landmarks) < 9:
        return False
    
    thumb_tip = landmarks[4]
    index_tip = landmarks[8]
    return distance(thumb_tip, index_tip) < threshold
