import sys
import pygame

from ui.renderer import Renderer
from world.grid import Grid
from vision.webcam import Webcam
from config import FPS

def main():
    renderer = Renderer()
    grid = Grid()
    webcam = Webcam()

    clock = pygame.time.Clock()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Webcame feed
        frame = webcam.read()
        renderer.clear()
        if frame is not None:
            renderer.draw_webcam(frame)

        # render grid
        renderer.draw_grid()
        renderer.draw_blocks(grid)
        renderer.present()

        clock.tick(FPS)

    webcam.release()
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()
        