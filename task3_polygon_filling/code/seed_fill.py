import math
from canvas_seed_fill import set_pixel

def draw_line(x0, y0, x1, y1, color):
    dx = x1 - x0
    dy = y1 - y0
    steps = max(abs(dx), abs(dy))

    if steps == 0:
        set_pixel(x0, y0, color)
        return

    for i in range(steps + 1):
        x = x0 + i * dx / steps
        y = y0 + i * dy / steps
        set_pixel(math.floor(x + 0.5), math.floor(y + 0.5), color)

def draw_outline(corners, color):
    n = len(corners)
    for i in range(n):
        x0, y0 = corners[i]
        x1, y1 = corners[(i + 1) % n]
        draw_line(x0, y0, x1, y1, color)