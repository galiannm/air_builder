import sys
import pygame
import time 

from ui.renderer import Renderer
from world.grid import Grid
from vision.webcam import Webcam
from config import FPS
from vision.hand_tracker import HandTracker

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

        # Webcam feed
        frame = webcam.read()

        landmarks = None
        if frame is not None:
            landmarks, handedness = hand_tracker.process(frame, timestamp_ms)
            frame = hand_tracker.draw_landmarks(frame, landmarks, handedness)

        renderer.clear()
        if frame is not None:
            renderer.draw_webcam(frame)

        renderer.draw_grid()
        renderer.draw_blocks(grid)
        renderer.present()

        clock.tick(FPS)

    webcam.release()
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()