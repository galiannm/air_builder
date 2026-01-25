import sys
import pygame
import time 

from ui.renderer import Renderer
from world.grid import Grid
from vision.webcam import Webcam
from config import FPS
from vision.hand_tracker import HandTracker
import vision.hand_logic as hand_logic

PINCH_COOLDOWN = 1.5  # seconds

def main():
    renderer = Renderer()
    grid = Grid()
    webcam = Webcam()
    hand_tracker = HandTracker()

    clock = pygame.time.Clock()
    running = True
    pinch_start_time = None
    block_placed = False
    
    while running:
        timestamp_ms = int(time.time() * 1000)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        frame = webcam.read()
        if frame is None:
            continue

        gesture_data, hands, handedness = hand_logic.get_all_gestures(
            hand_tracker, frame, timestamp_ms
        )

        # Extract for readability
        right = gesture_data["Right"]
        left = gesture_data["Left"]

        frame = hand_tracker.draw_landmarks(frame, hands, handedness)

        renderer.clear()
        renderer.draw_webcam(frame)
        renderer.draw_grid()
        renderer.draw_blocks(grid)

        if right["lms"]:
            norm_pos = hand_logic.get_normalized_hand_pos(right["lms"])

            grid_pos, screen_pos = hand_logic.map_to_targets(norm_pos, grid, renderer)

            if right["pinch"]:
                if pinch_start_time is None:
                    pinch_start_time = time.time()
                    block_updated = False

                elapsed = time.time() - pinch_start_time
                progress = min(elapsed / PINCH_COOLDOWN, 1.0)
                renderer.draw_loading_circle(screen_pos, progress)

                if progress >= 1.0 and not block_updated and grid_pos:
                    if left["open"]:
                        grid.remove_block(*grid_pos)
                    else:
                        grid.place_block(*grid_pos)
                        block_updated = True
            else:
                pinch_start_time = None
                block_updated = False

            renderer.draw_cursor(screen_pos)

        renderer.present()
        clock.tick(FPS)

if __name__ == "__main__":
    main()