"""Tests for Task 5, Part 2."""

import os
import sys

from polygon_viewports import clip_polygon, window_to_viewport
from raster_canvas import RasterCanvas


def close(a, b, tolerance=1e-2):
    return abs(a - b) <= tolerance


def test_polygon_clipping():
    xmin, ymin, xmax, ymax = 10, 10, 30, 25
    triangle = [(15, 5), (35, 20), (20, 30)]

    print("=== PART 2 TEST 1: Sutherland-Hodgman Polygon ===")
    result = clip_polygon(triangle, xmin, ymin, xmax, ymax, verbose=True)

    expected = [
        (16.0, 10.0),
        (21.6666666667, 10.0),
        (30.0, 16.25),
        (30.0, 23.3333333333),
        (27.5, 25.0),
        (19.0, 25.0),
    ]

    assert len(result) == len(expected), result
    for actual_point in result:
        assert any(
            close(actual_point[0], expected_point[0])
            and close(actual_point[1], expected_point[1])
            for expected_point in expected
        ), (actual_point, expected)


def test_window_to_viewport():
    print("\n=== PART 2 TEST 2: Window-to-Viewport ===")
    point = window_to_viewport(
        20, 17.5,
        10, 10, 30, 25,
        100, 50, 300, 250,
    )
    assert close(point[0], 200)
    assert close(point[1], 150)
    print(f"  (20, 17.5) maps to ({point[0]:g}, {point[1]:g})")


def test_manual_raster_drawing():
    print("\n=== PART 2 TEST 3: Manual Raster Drawing ===")
    canvas = RasterCanvas(8, 8)
    canvas.draw_line(0, 0, 4, 4, (0, 0, 255))
    for coordinate in range(5):
        assert canvas.pixels[7 - coordinate][coordinate] == (0, 0, 255)

    canvas.draw_filled_polygon(
        [(1, 1), (6, 1), (1, 6)],
        (255, 0, 0),
    )
    assert canvas.pixels[7 - 2][2] == (255, 0, 0)
    assert canvas.pixels[7 - 5][5] == (255, 255, 255)

    canvas.draw_filled_circle(4, 4, 1, (0, 255, 0))
    assert canvas.pixels[7 - 4][4] == (0, 255, 0)
    print("  Manual line, polygon fill, and circle pixels verified")


def test_preview_image():
    print("\n=== PART 2 TEST 4: Preview Image ===")
    output = os.path.join(os.path.dirname(__file__), "task5_part2_preview.ppm")
    canvas = RasterCanvas(620, 300)
    canvas.draw_rectangle(20, 20, 300, 280, (0, 0, 0))
    canvas.draw_rectangle(320, 20, 600, 280, (0, 0, 0))
    assert canvas.pixels[299 - 20][20] == (0, 0, 0)
    with open(output, "w", encoding="ascii") as ppm:
        ppm.write(canvas.to_ppm())

    assert os.path.exists(output)
    print(f"  Saved: {output}")


if __name__ == "__main__":
    test_polygon_clipping()
    test_window_to_viewport()
    test_manual_raster_drawing()
    test_preview_image()
    print("\nALL PART 2 TESTS PASSED!")
