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
            num_hands=1,
            running_mode=vision.RunningMode.VIDEO # Optimized for camera
        )
        self.detector = vision.HandLandmarker.create_from_options(options)

    def process(self, frame, timestamp_ms):
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame)
        
        result = self.detector.detect_for_video(mp_image, timestamp_ms)
        
        if result.hand_landmarks:
            return result.hand_landmarks[0]
        return None
        
    def get_hand_pos(self, frame):
        """
        Returns: 
        - (x, y) in normalized screen coords [0..1]
        - landmarks: list of hand landmarks
        """
        pass

    def draw_landmarks(self, frame, landmarks):
        if landmarks is None:
            return frame

        for lm in landmarks:
            h, w, _ = frame.shape
            x = int(lm.x * w)
            y = int(lm.y * h)
            cv2.circle(frame, (x, y), 5, (0, 255, 0), -1)

        return frame


