# Task 5 (Part 2): Polygon Clipping and Multiple Viewports

Part 2 demonstrates how to clip a polygon to a rectangular world window and
display the clipped scene in one or more viewports.

## How polygon clipping works

`clip_polygon` implements the Sutherland-Hodgman algorithm. It clips the input
polygon against the window's four edges in order: left, bottom, right, and top.
For each edge, it examines every polygon segment from the previous vertex to
the current vertex:

- If both vertices are inside, it keeps the current vertex.
- If the segment crosses into the window, it adds the edge intersection and
  the current vertex.
- If the segment crosses out of the window, it adds the edge intersection.
- If both vertices are outside, it adds neither.

The output from clipping one edge becomes the input for the next. The result
contains the portion of the polygon inside all four boundaries. Intersections
are calculated on the clipping edge, so new vertices are created where the
original polygon crosses the window.

## Window-to-viewport mapping

`window_to_viewport` maps a point from world-window coordinates to viewport
coordinates. It scales the point's horizontal and vertical distances from the
window's lower-left corner into the corresponding viewport dimensions:

```text
x_viewport = x_viewport_min + (x - x_window_min) * viewport_width / window_width
y_viewport = y_viewport_min + (y - y_window_min) * viewport_height / window_height
```

The interactive example applies clipping and mapping separately for each
viewport: the overview uses the full world window, while the zoom viewport uses
a smaller movable window.

## Files

- `polygon_viewports.py` contains `clip_polygon`, which performs polygon
  clipping, and `window_to_viewport`, which maps coordinates. It contains the
  reusable algorithms and does not open a window by itself.
- `interactive_viewports.py` creates the visual demonstration. The left
  viewport shows the full scene and the current zoom window; the right shows
  the clipped scene in that zoom window. The polygon is red, the line is blue,
  and visible points are green. `raster_canvas.py` draws these shapes into a
  pixel buffer using manual line, polygon-fill, circle, and rectangle
  algorithms; Tkinter only displays the finished PPM image. Use the arrow
  keys to move the zoom window; the display redraws after each move.
- `test_part2.py` checks the sample triangle's clipped vertices and a sample
  window-to-viewport mapping. It prints the polygon after each clipping edge
  and writes `task5_part2_preview.ppm`, a simple static preview image.
- `__init__.py` marks this directory as a Python package.

## Run and visualize

Part 2 uses Python's standard library. The interactive display uses Tkinter,
which is included with most standard Python installations.

From the repository root, run the tests:

```powershell
python task5_clipping\part2_sutherland_hodgman\test_part2.py
```

To open the interactive two-viewport demonstration:

```powershell
python task5_clipping\part2_sutherland_hodgman\interactive_viewports.py
```
