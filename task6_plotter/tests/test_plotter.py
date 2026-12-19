import os
import sys
import unittest

from PIL import Image

PROJECT_ROOT = os.path.dirname(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

CODE_DIR = os.path.join(PROJECT_ROOT, "task6_plotter", "code")
sys.path.insert(0, CODE_DIR)

import plotter


class TestRainfallPlotter(unittest.TestCase):

    def test_read_rainfall_data(self):
        months, rainfall = plotter.read_rainfall_data(
            plotter.DATA_FILE
        )
        self.assertEqual(len(months), 12)
        self.assertEqual(len(rainfall), 12)
        self.assertEqual(months[0], "January")
        self.assertEqual(months[-1], "December")

    def test_rainfall_values(self):
        months, rainfall = plotter.read_rainfall_data(
            plotter.DATA_FILE
        )
        self.assertEqual(min(rainfall), 15)
        self.assertEqual(max(rainfall), 320)

    def test_viewport_origin(self):
        result = plotter.map_to_viewport(0, 0)
        self.assertEqual(
            result,
            (plotter.PLOT_LEFT, plotter.PLOT_BOTTOM)
        )

    def test_viewport_maximum(self):
        result = plotter.map_to_viewport(12, 350)
        self.assertEqual(
            result,
            (plotter.PLOT_RIGHT, plotter.PLOT_TOP)
        )

    def test_viewport_middle(self):
        result = plotter.map_to_viewport(6, 175)
        self.assertEqual(
            result,
            (
                (plotter.PLOT_LEFT + plotter.PLOT_RIGHT) // 2,
                (plotter.PLOT_BOTTOM + plotter.PLOT_TOP) // 2
            )
        )

    def test_point_clipping_inside(self):
        result = plotter.point_clip(5, 100, 0, 0, 12, 350)
        self.assertIsNotNone(result)

    def test_point_clipping_outside(self):
        result = plotter.point_clip(15, 100, 0, 0, 12, 350)
        self.assertIsNone(result)

    def test_line_clipping_inside(self):
        result = plotter.clip_line(2, 50, 10, 200)
        self.assertIsNotNone(result)

    def test_line_clipping_outside(self):
        result = plotter.clip_line(-5, 400, -2, 450)
        self.assertIsNone(result)

    def test_chart_generation(self):
        plotter.main()

        self.assertTrue(os.path.exists(plotter.OUTPUT_FILE))

        with Image.open(plotter.OUTPUT_FILE) as image:
            self.assertEqual(
                image.size,
                (plotter.CANVAS_WIDTH, plotter.CANVAS_HEIGHT)
            )
            self.assertEqual(image.format, "PNG")


if __name__ == "__main__":
    unittest.main(verbosity=2)
