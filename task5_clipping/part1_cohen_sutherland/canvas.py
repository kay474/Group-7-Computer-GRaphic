"""Standalone y-up Canvas module for Task 5 testing and visualization.

Matches Task 1's required interface (`set_pixel(x, y, colour)`) so that
Task 5's drawing and viewport code can later swap in Task 1's shared
canvas without changing any clipping or viewport logic.
"""

import numpy as np
from PIL import Image


class Canvas:
    """2D pixel buffer using mathematical y-up coordinates.

    Origin (0, 0) is at the bottom-left corner:
      - x increases to the right: 0 <= x < width
      - y increases upwards:      0 <= y < height
    """

    def __init__(self, width: int, height: int, bg_colour=(255, 255, 255)):
        self.width = int(width)
        self.height = int(height)
        self.bg_colour = tuple(bg_colour)
        # NumPy array of shape (height, width, 3) storing RGB uint8 values.
        # Row 0 is the TOP of the image; Row (height - 1) is the BOTTOM.
        self.pixels = np.full(
            (self.height, self.width, 3), self.bg_colour, dtype=np.uint8
        )

    def clear(self, bg_colour=None) -> None:
        """Reset every pixel on the canvas to the background colour."""
        colour = self.bg_colour if bg_colour is None else tuple(bg_colour)
        self.pixels[:, :] = colour

    def set_pixel(self, x: int, y: int, colour=(0, 0, 0)) -> None:
        """Set a single pixel at mathematical (x, y) with y increasing upwards.

        Out-of-bounds coordinates are safely ignored.
        """
        ix = int(round(x))
        iy = int(round(y))
        if 0 <= ix < self.width and 0 <= iy < self.height:
            # Flip y: mathematical y=0 maps to the bottom row (height - 1).
            image_y = self.height - 1 - iy
            self.pixels[image_y, ix] = colour

    def draw_line(self, x0: int, y0: int, x1: int, y1: int, colour=(0, 0, 0)) -> None:
        """Draw a line between (x0, y0) and (x1, y1) using integer Bresenham.

        Used only as a local test/preview helper until Task 1's shared
        Bresenham module is integrated.
        """
        x0, y0 = int(round(x0)), int(round(y0))
        x1, y1 = int(round(x1)), int(round(y1))

        dx = abs(x1 - x0)
        dy = abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx - dy

        while True:
            self.set_pixel(x0, y0, colour)
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x0 += sx
            if e2 < dx:
                err += dx
                y0 += sy

    def draw_rect(
        self, xmin: int, ymin: int, xmax: int, ymax: int, colour=(0, 0, 0)
    ) -> None:
        """Draw an axis-aligned rectangle outline using draw_line."""
        self.draw_line(xmin, ymin, xmax, ymin, colour)
        self.draw_line(xmax, ymin, xmax, ymax, colour)
        self.draw_line(xmax, ymax, xmin, ymax, colour)
        self.draw_line(xmin, ymax, xmin, ymin, colour)

    def draw_polygon(self, vertices, colour=(0, 0, 0), closed: bool = True) -> None:
        """Draw polygon edges connecting consecutive vertices."""
        if len(vertices) < 2:
            return
        count = len(vertices) if closed else len(vertices) - 1
        for i in range(count):
            x0, y0 = vertices[i]
            x1, y1 = vertices[(i + 1) % len(vertices)]
            self.draw_line(x0, y0, x1, y1, colour)

    def to_pil_image(self) -> Image.Image:
        """Convert the internal pixel array to a Pillow Image."""
        return Image.fromarray(self.pixels, mode="RGB")

    def save(self, filepath: str) -> None:
        """Save the canvas to an image file (e.g., PNG)."""
        self.to_pil_image().save(filepath)
