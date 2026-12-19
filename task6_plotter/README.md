
# Task 6: Monthly Rainfall Plotting Program

**Course:** COME5101 – Computer Graphics Systems  
**Project:** Data Plotting and Visualization  
**Dataset:** Bamenda Monthly Rainfall

## 1. Introduction

This project implements a data plotting program using Python and fundamental computer graphics algorithms.

The program reads monthly rainfall data from a CSV file and displays the information as a combined bar chart and line graph.

The chart includes coordinate axes, tick marks, pattern-filled bars, a dashed line graph, point markers and a legend.

## 2. Objectives

The objectives are to:

1. Read numerical data from a CSV file.
2. Draw coordinate axes and tick marks.
3. represent data using pattern-filled bars.
4. Draw a line graph with dashed lines and point markers.
5. Apply window-to-viewport transformation.
6. Apply line and point clipping.
7. Save the final chart as an image.

## 3. Project Structure

```text
task6_plotter/
├── README.md
├── PSEUDOCODE.md
├── code/
│   ├── canvas.py
│   ├── bresenham.py
│   ├── line_clipping.py
│   ├── viewport.py
│   └── plotter.py
├── data/
│   └── bamenda_rainfall.csv
├── outputs/
│   └── bamenda_rainfall_chart.png
└── tests/
    └── test_plotter.py
```

## 4. Technologies and Algorithms

- **Python:** Main programming language.
- **Pillow:** Image creation, pixel manipulation and text rendering.
- **Bresenham's Line Algorithm:** Rasterizes lines on the canvas.
- **Window-to-Viewport Transformation:** Maps data coordinates to screen coordinates.
- **Cohen-Sutherland Algorithm:** Clips line segments against the plotting window.
- **Point Clipping:** Checks whether data points lie inside the plotting window.
- **CSV:** Stores the monthly rainfall data.

## 5. Program Operation

The program performs the following operations:

1. Reads the rainfall dataset.
2. Creates a drawing canvas.
3. Draws the plot axes, grid and tick marks.
4. Transforms rainfall data into viewport coordinates.
5. Draws pattern-filled bars.
6. Clips and draws the dashed rainfall trend line.
7. Clips and draws point markers.
8. Adds the title, axis labels, month labels and legend.
9. Saves the completed chart as a PNG image.

## 6. Dataset

The CSV file contains 12 monthly rainfall records.

The values used in this demonstration are illustrative sample values and should not be interpreted as verified historical rainfall measurements for Bamenda.

## 7. Requirements

- Python 3
- Pillow library

Install Pillow if it is not already installed:

```bash
python3 -m pip install Pillow
```

## 8. Running the Program

From the repository root directory, execute:

```bash
python3 task6_plotter/code/plotter.py
```

The generated chart is saved to:

```text
task6_plotter/outputs/bamenda_rainfall_chart.png
```

## 9. Output

The program generates a chart showing:

- Monthly rainfall represented by diagonal pattern-filled bars.
- Rainfall trend represented by a red dashed line.
- Square markers showing monthly data points.
- Rainfall values on the vertical axis.
- Months on the horizontal axis.
- A legend explaining the chart symbols.


## 10. Testing and Results

The program was tested using Python's built-in `unittest` framework.

The following tests were executed:

| No. | Test case | Expected result | Actual result |
|---:|---|---|---|
| 1 | Read rainfall CSV | 12 records loaded | PASS |
| 2 | Check rainfall values | Minimum 15 mm, maximum 320 mm | PASS |
| 3 | Transform world origin | Maps to viewport origin | PASS |
| 4 | Transform maximum coordinates | Maps to viewport maximum | PASS |
| 5 | Transform midpoint | Maps to viewport midpoint | PASS |
| 6 | Point clipping inside | Point accepted | PASS |
| 7 | Point clipping outside | Point rejected | PASS |
| 8 | Line clipping inside | Line accepted | PASS |
| 9 | Line clipping outside | Line rejected | PASS |
| 10 | Chart generation | Valid PNG image saved | PASS |

**Test summary:** 10 tests executed, 10 passed, 0 failed.

Command used:

```bash
python3 -m unittest discover -s task6_plotter/tests -v
```

All automated tests completed successfully.

## 11. Conclusion

The project demonstrates how fundamental computer graphics algorithms can be combined to produce a graphical representation of numerical data.

It applies coordinate transformation, clipping and rasterization to create a rainfall chart from a CSV dataset.
