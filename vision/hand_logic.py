import vision.gestures as g

def get_right_hand_gestures(hand_tracker, frame, timestamp_ms):
    """
    Returns: (pinch, point, landmarks)
    """
    pinch = False
    point = False
    right_hand_landmarks = None

    hands, handedness = hand_tracker.process(frame, timestamp_ms)

    if hands and handedness:
        for landmarks, hand_info in zip(hands, handedness):
            label = hand_info[0].category_name
            if label == "Right":
                right_hand_landmarks = landmarks
                break

    if right_hand_landmarks:
        pinch = g.is_pinch(right_hand_landmarks)
        point = g.is_index_pointing(right_hand_landmarks)

    return pinch, point, right_hand_landmarks, hands, handedness
