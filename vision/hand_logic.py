import vision.gestures as g

def get_all_gestures(hand_tracker, frame, timestamp_ms):
    # Process the frame EXACTLY once
    hands, handedness = hand_tracker.process(frame, timestamp_ms)
    
    results = {
        "Right": {"pinch": False, "point": False, "lms": None},
        "Left": {"open": False, "lms": None}
    }

    if hands and handedness:
        for landmarks, hand_info in zip(hands, handedness):
            label = hand_info[0].category_name 
            
            if label == "Right":
                results["Right"]["lms"] = landmarks
                results["Right"]["pinch"] = g.is_pinch(landmarks)
                results["Right"]["point"] = g.is_index_pointing(landmarks)
            
            elif label == "Left":
                results["Left"]["lms"] = landmarks
                results["Left"]["open"] = g.open_hand(landmarks)

    return results, hands, handedness

def get_normalized_hand_pos(landmarks):
        """
        Extracts the Index Finger Tip (Landmark 8) and returns 
        normalized coordinates (0.0 to 1.0) with mirrored X-axis.
        """
        if not landmarks:
            return None
            
        index_tip = landmarks[8]

        norm_x = 1.0 - index_tip.x
        norm_y = index_tip.y
        
        return (norm_x, norm_y)

def map_to_targets(norm_pos, grid, renderer):
    """
    Converts normalized (0.0-1.0) coordinates into:
    1. Grid indices (Integers for logic)
    2. Screen pixels (Integers for rendering)
    """
    if not norm_pos:
        return None, None
        
    nx, ny = norm_pos
    
    # Map to Grid Indices
    grid_x = int(nx * grid.cols)
    grid_y = int(ny * grid.rows)
    
    # Map to Screen Pixels
    pixel_x = int(nx * renderer.width)
    pixel_y = int(ny * renderer.height)
    
    return (grid_x, grid_y), (pixel_x, pixel_y)