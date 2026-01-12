import sys
import pygame
import time 

from ui.renderer import Renderer
from world.grid import Grid
from vision.webcam import Webcam
from config import FPS
from vision.hand_tracker import HandTracker
import vision.hand_logic as hand_logic

def main():
    renderer = Renderer()
    grid = Grid()
    webcam = Webcam()
    
    hand_tracker = HandTracker()

    clock = pygame.time.Clock()
    running = True
    
    while running:
        timestamp_ms = int(time.time() * 1000)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        frame = webcam.read()

        right_hand_landmarks = None
        pinch = False
        point = False

        if frame is not None:
            pinch, point, right_hand_landmarks, hands, handedness = hand_logic.get_right_hand_gestures(hand_tracker, frame, timestamp_ms)

            frame = hand_tracker.draw_landmarks(frame, hands, handedness)

        renderer.clear()

        if frame is not None:
            renderer.draw_webcam(frame)

        renderer.draw_grid()
        renderer.draw_blocks(grid)

        if point:
            renderer.draw_indicator("point")
        if pinch:
            renderer.draw_indicator("pinch")

        renderer.present()
        clock.tick(FPS)



if __name__ == "__main__":
    main()