"""
canvas_stub.py
Standalone y-up pixel canvas module compatible with Task 1's shared canvas interface.
Allows Task 2 to run independently or integrate seamlessly with Task 1's canvas module.
"""

import numpy as np
from PIL import Image


class Canvas:
    def __init__(self, width=600, height=600, bg_color=(255, 255, 255)):
        self.width = width
        self.height = height
        self.bg_color = bg_color
        self.buffer = np.full((height, width, 3), bg_color, dtype=np.uint8)

    def set_pixel(self, x, y, colour=(0, 0, 0)):
        """Sets pixel at integer (x, y) with y increasing upwards."""
        ix, iy = int(round(x)), int(round(y))
        if 0 <= ix < self.width and 0 <= iy < self.height:
            # Convert y-up Cartesian coordinate to top-down image row index
            row = (self.height - 1) - iy
            self.buffer[row, ix] = colour

    def get_pixel(self, x, y):
        ix, iy = int(round(x)), int(round(y))
        if 0 <= ix < self.width and 0 <= iy < self.height:
            row = (self.height - 1) - iy
            return tuple(int(c) for c in self.buffer[row, ix])
        return None

    def save(self, filename):
        img = Image.fromarray(self.buffer, mode="RGB")
        img.save(filename)
