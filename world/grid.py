from config import GRID_COLS, GRID_ROWS
from world.block import Block

class Grid:
    def __init__(self):
        self.cols = GRID_COLS
        self.rows = GRID_ROWS

        self.cells = [
            [None for _ in range(self.cols)]
            for _ in range(self.rows)
        ]

    def place_block(self, x, y, block_type="basic"):
        if self.in_bounds(x, y) and self.cells[y][x] is None:
            self.cells[y][x] = Block(x, y, block_type)

    def remove_block(self, x, y):
        if self.in_bounds(x, y) and self.cells[y][x] is not None:
            self.cells[y][x] = None

    def in_bounds(self, x, y):
        return 0 <= x < self.cols and 0 <= y < self.rows
