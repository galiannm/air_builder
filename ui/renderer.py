import pygame
import cv2
import math

from config import (
    WINDOW_WIDTH,
    WINDOW_HEIGHT,
    GRID_COLS,
    GRID_ROWS,
    BG_COLOR,
    GRID_COLOR,
)

BLOCK_COLOR = (200, 200, 200)

class Renderer:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode(
            (WINDOW_WIDTH, WINDOW_HEIGHT)
        )
        pygame.display.set_caption("Air Whiteboard - MVP")
        self.width = WINDOW_WIDTH
        self.height = WINDOW_HEIGHT
        self.cell_width = WINDOW_WIDTH // GRID_COLS
        self.cell_height = WINDOW_HEIGHT // GRID_ROWS

    def clear(self):
        self.screen.fill(BG_COLOR)

    def draw_grid(self):
        for col in range(GRID_COLS):
            x = col * self.cell_width
            pygame.draw.line(
                self.screen, GRID_COLOR, (x, 0), (x, WINDOW_HEIGHT)
            )

        for row in range(GRID_ROWS):
            y = row * self.cell_height
            pygame.draw.line(
                self.screen, GRID_COLOR, (0, y), (WINDOW_WIDTH, y)
            )

    def draw_blocks(self, grid):
        for y in range(grid.rows):
            for x in range(grid.cols):
                block = grid.cells[y][x]
                if block is not None:
                    rect = pygame.Rect(
                        x * self.cell_width,
                        y * self.cell_height,
                        self.cell_width,
                        self.cell_height,
                    )
                    pygame.draw.rect(self.screen, BLOCK_COLOR, rect)

    def draw_webcam(self, frame):
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB) 
        frame = cv2.rotate(frame, cv2.ROTATE_90_COUNTERCLOCKWISE)
        frame = pygame.surfarray.make_surface(frame) # converts NumPy array to Pygame surface
        frame = pygame.transform.scale( # scale to fit window (Webcam resolution ≠ screen resolution)
            frame, 
            (self.screen.get_width(), self.screen.get_height())
        )
        self.screen.blit(frame, (0, 0)) # draw at top-left corner

    def draw_indicator(self, text):
        font = pygame.font.SysFont(None, 36)
        indicator = font.render(text, True, (255, 0, 0))
        self.screen.blit(indicator, (10, 10))

    def draw_cursor(self, pos):
        if pos:
            x, y = pos
            pygame.draw.circle(self.screen, (255, 0, 0), (x, y), 5)

    def draw_loading_circle(self, pos, progress):
        """Draw a circular loading indicator. Progress is 0.0 to 1.0."""
        if pos is None:
            return
        x, y = pos
        radius = 20
        thickness = 4

        # Background circle
        pygame.draw.circle(self.screen, (100, 100, 100), (x, y), radius, thickness)

        # Progress arc
        if progress > 0:
            rect = pygame.Rect(x - radius, y - radius, radius * 2, radius * 2)
            start_angle = math.pi / 2  # Start from top
            end_angle = start_angle + (2 * math.pi * progress)
            pygame.draw.arc(self.screen, (0, 255, 100), rect, start_angle, end_angle, thickness)

    def present(self):
        pygame.display.flip()
