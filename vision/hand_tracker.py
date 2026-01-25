import os
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import cv2

current_dir = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(current_dir, "..", "hand_landmarker.task")

class HandTracker:
    def __init__(self):
        base_options = python.BaseOptions(model_asset_path='hand_landmarker.task')
        options = vision.HandLandmarkerOptions(
            base_options=base_options,
            num_hands=2,
            running_mode=vision.RunningMode.VIDEO # Optimized for camera
        )
        self.detector = vision.HandLandmarker.create_from_options(options)

    def process(self, frame, timestamp_ms):
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame)
        
        result = self.detector.detect_for_video(mp_image, timestamp_ms)

        if result.hand_landmarks:
            return result.hand_landmarks, result.handedness
        return [], []
        
    def get_hand_pos(self, frame, timestamp_ms):
        """
        Returns: 
        - (x, y) in normalized screen coords [0..1]
        - landmarks: list of hand landmarks
        """
        landmarks = self.process(frame, timestamp_ms)
        if landmarks:
            index_tip = landmarks[self.mp_hands.HandLandmark.INDEX_FINGER_TIP]
            return (index_tip.x, index_tip.y), landmarks
        return None, None

    def draw_landmarks(self, frame, landmarks_list, handedness_list):
        if not landmarks_list:
            return frame

        height, width, _ = frame.shape
        
        # Correctly zip the landmarks with the handedness labels
        for landmark_group, hand_info in zip(landmarks_list, handedness_list):
            label = hand_info[0].category_name  
            
            if label == "Right":
                color = (220, 180, 255)  # Pastel Pink
            else:
                color = (180, 255, 180)  # Pastel Green
                
            for lm in landmark_group:
                cx, cy = int(lm.x * width), int(lm.y * height)
                cv2.circle(frame, (cx, cy), 5, color, -1)
                
        return frame