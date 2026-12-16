"""A small pixel canvas with manually implemented raster drawing routines."""

from math import ceil, floor
from typing import List, Tuple

Colour = Tuple[int, int, int]


class RasterCanvas:
    """Pixel buffer using mathematical coordinates with the origin at bottom-left."""

    def __init__(self, width: int, height: int, background: Colour = (255, 255, 255)):
        self.width = width
        self.height = height
        self.background = background
        self.pixels: List[List[Colour]] = []
        self.clear()

    def clear(self) -> None:
        self.pixels = [
            [self.background for _ in range(self.width)]
            for _ in range(self.height)
        ]

    def set_pixel(self, x: int, y: int, colour: Colour) -> None:
        if 0 <= x < self.width and 0 <= y < self.height:
            self.pixels[self.height - 1 - y][x] = colour

    def draw_line(self, x0: int, y0: int, x1: int, y1: int, colour: Colour) -> None:
        dx = abs(x1 - x0)
        dy = abs(y1 - y0)
        step_x = 1 if x0 < x1 else -1
        step_y = 1 if y0 < y1 else -1
        error = dx - dy

        while True:
            self.set_pixel(x0, y0, colour)
            if x0 == x1 and y0 == y1:
                break

            doubled_error = 2 * error
            if doubled_error > -dy:
                error -= dy
                x0 += step_x
            if doubled_error < dx:
                error += dx
                y0 += step_y

    def draw_rectangle(
        self, xmin: int, ymin: int, xmax: int, ymax: int, colour: Colour
    ) -> None:
        self.draw_line(xmin, ymin, xmax, ymin, colour)
        self.draw_line(xmax, ymin, xmax, ymax, colour)
        self.draw_line(xmax, ymax, xmin, ymax, colour)
        self.draw_line(xmin, ymax, xmin, ymin, colour)

    def draw_filled_polygon(self, vertices, colour: Colour) -> None:
        if len(vertices) < 3:
            return

        minimum_y = max(0, int(min(y for _, y in vertices)))
        maximum_y = min(self.height - 1, int(max(y for _, y in vertices)))
        for y in range(minimum_y, maximum_y + 1):
            scan_y = y + 0.5
            intersections = []
            previous = vertices[-1]
            for current in vertices:
                x0, y0 = previous
                x1, y1 = current
                if (y0 <= scan_y < y1) or (y1 <= scan_y < y0):
                    intersections.append(x0 + (scan_y - y0) * (x1 - x0) / (y1 - y0))
                previous = current

            intersections.sort()
            index = 0
            while index + 1 < len(intersections):
                left = intersections[index]
                right = intersections[index + 1]
                first_x = max(0, ceil(left - 0.5))
                last_x = min(self.width - 1, floor(right - 0.5))
                for x in range(first_x, last_x + 1):
                    self.set_pixel(x, y, colour)
                index += 2

        previous = vertices[-1]
        for current in vertices:
            self.draw_line(
                int(round(previous[0])),
                int(round(previous[1])),
                int(round(current[0])),
                int(round(current[1])),
                colour,
            )
            previous = current

    def draw_filled_circle(self, center_x: int, center_y: int, radius: int, colour: Colour):
        radius_squared = radius * radius
        for y in range(center_y - radius, center_y + radius + 1):
            for x in range(center_x - radius, center_x + radius + 1):
                dx = x - center_x
                dy = y - center_y
                if dx * dx + dy * dy <= radius_squared:
                    self.set_pixel(x, y, colour)

    def to_ppm(self) -> str:
        rows = ["P3", f"{self.width} {self.height}", "255"]
        for row in self.pixels:
            rows.append(" ".join(f"{red} {green} {blue}" for red, green, blue in row))
        return "\n".join(rows) + "\n"

    def to_ppm_bytes(self) -> bytes:
        """Return binary P6 PPM bytes for fast, cross-version Tkinter PhotoImage loading."""
        header = f"P6\n{self.width} {self.height}\n255\n".encode("ascii")
        body = bytes(channel for row in self.pixels for pixel in row for channel in pixel)
        return header + body
