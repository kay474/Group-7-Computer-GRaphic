"""Keyboard-controlled dual-viewport demonstration for Task 5, Part 2."""

import os
import sys
import tkinter as tk

PART1 = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "part1_cohen_sutherland")
)
sys.path.insert(0, PART1)

from line_point_clipping import cohen_sutherland, point_clip
from polygon_viewports import clip_polygon, window_to_viewport
from raster_canvas import RasterCanvas


WIDTH, HEIGHT = 620, 300
WORLD = (10, 10, 30, 25)
OVERVIEW = (20, 20, 300, 280)
ZOOM_VIEWPORT = (320, 20, 600, 280)
TRIANGLE = [(15, 5), (35, 20), (20, 30)]
LINE = (5, 15, 35, 30)
POINTS = [(15, 20), (9, 20), (20, 26)]
BLACK = (0, 0, 0)
RED = (220, 80, 80)
BLUE = (40, 120, 220)
GREEN = (20, 150, 40)


class ViewportDemo:
    def __init__(self, window):
        self.window = window
        self.window.title("Task 5 - Multiple Viewports")
        self.window.resizable(False, False)

        self.zoom = (12, 12, 28, 23)
        self.display = tk.Label(self.window)
        self.display.pack()
        self.window.bind("<Up>", lambda event: self.move_zoom(0, 1))
        self.window.bind("<Down>", lambda event: self.move_zoom(0, -1))
        self.window.bind("<Left>", lambda event: self.move_zoom(-1, 0))
        self.window.bind("<Right>", lambda event: self.move_zoom(1, 0))

        self.render()

    def move_zoom(self, dx, dy):
        xmin, ymin, xmax, ymax = self.zoom
        step = 1.0
        dx *= step
        dy *= step
        if xmin + dx >= WORLD[0] and xmax + dx <= WORLD[2]:
            xmin += dx
            xmax += dx
        if ymin + dy >= WORLD[1] and ymax + dy <= WORLD[3]:
            ymin += dy
            ymax += dy
        self.zoom = (xmin, ymin, xmax, ymax)
        self.render()

    def draw_scene(self, canvas, viewport, world_window):
        xmin, ymin, xmax, ymax = world_window
        xv0, yv0, xv1, yv1 = viewport

        clipped_polygon = clip_polygon(TRIANGLE, xmin, ymin, xmax, ymax)
        mapped_polygon = [
            window_to_viewport(x, y, xmin, ymin, xmax, ymax, xv0, yv0, xv1, yv1)
            for x, y in clipped_polygon
        ]
        if len(mapped_polygon) >= 3:
            canvas.draw_filled_polygon(mapped_polygon, RED)

        clipped_line = cohen_sutherland(
            *LINE, xmin, ymin, xmax, ymax
        )
        if clipped_line is not None:
            x0, y0, x1, y1 = clipped_line
            p0 = window_to_viewport(x0, y0, xmin, ymin, xmax, ymax, xv0, yv0, xv1, yv1)
            p1 = window_to_viewport(x1, y1, xmin, ymin, xmax, ymax, xv0, yv0, xv1, yv1)
            canvas.draw_line(
                int(round(p0[0])),
                int(round(p0[1])),
                int(round(p1[0])),
                int(round(p1[1])),
                BLUE,
            )

        for x, y in POINTS:
            clipped_pt = point_clip(x, y, xmin, ymin, xmax, ymax)
            if clipped_pt is not None:
                px, py = window_to_viewport(
                    clipped_pt[0], clipped_pt[1], xmin, ymin, xmax, ymax, xv0, yv0, xv1, yv1
                )
                ix, iy = int(round(px)), int(round(py))
                canvas.draw_filled_circle(ix, iy, 3, GREEN)

    def render(self):
        canvas = RasterCanvas(WIDTH, HEIGHT)
        canvas.draw_rectangle(*OVERVIEW, BLACK)
        canvas.draw_rectangle(*ZOOM_VIEWPORT, BLACK)
        self.draw_scene(canvas, OVERVIEW, WORLD)

        # Draw zoom-window indicator box inside the Overview viewport
        zx0, zy0 = window_to_viewport(self.zoom[0], self.zoom[1], *WORLD, *OVERVIEW)
        zx1, zy1 = window_to_viewport(self.zoom[2], self.zoom[3], *WORLD, *OVERVIEW)
        canvas.draw_rectangle(
            int(round(zx0)), int(round(zy0)), int(round(zx1)), int(round(zy1)), GREEN
        )

        self.draw_scene(canvas, ZOOM_VIEWPORT, self.zoom)
        self.photo = tk.PhotoImage(data=canvas.to_ppm_bytes(), format="PPM")
        self.display.configure(image=self.photo)


if __name__ == "__main__":
    window = tk.Tk()
    ViewportDemo(window)
    window.mainloop()
