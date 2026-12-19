
# Group 7 – Computer Graphics Systems Project

**Course:** COME5101 – Computer Graphics Systems  
**Project:** Building a 2D Graphics Toolkit  
**Language:** Python 3

## 1. Tools and Technologies

The project uses:

- **Python 3** – Main programming language.
- **Pillow** – Image creation, pixel manipulation and text rendering.
- **NumPy** – Numerical operations.
- **Tkinter** – Interactive graphics display.
- **CSV** – Storage of rainfall data.
- **Git and GitHub** – Version control and collaboration.

## 2. Installation

Install Python dependencies:

```bash
python3 -m pip install Pillow numpy
```

For the interactive Task 5 viewer on Ubuntu, install Tkinter if necessary:

```bash
sudo apt install python3-tk
```

## 3. Running the Assignments

Run these commands from the repository root directory.

### Task 1 – Styled Line Drawing

```bash
cd task1_styled_lines/code
python3 bresenham.py
python3 test_octants.py
python3 test_line_styles.py
```

**Results:** Generated line drawings and test images are saved in the Task 1 folders.

### Task 2 – Ellipse and Circle Drawing

```bash
cd Task2_Ellipses_Deliverables/task2_ellipses
python3 test_task2.py
```

**Results:** `task2_ellipse_and_circle.png` and `task2_atom.png`.

### Task 3 – Polygon Filling

```bash
cd task3_polygon_filling/code
python3 scan_fill.py
python3 seed.py
```

**Results:** Generated polygon filling images are available in the `results/` folder.

### Task 4 – 2D Transformations

From the repository root:

```bash
python3 task4_transformations/code/matrix.py
python3 task4_transformations/code/reflection.py
python3 task4_transformations/code/solar_system.py
```

Run tests:

```bash
python3 task4_transformations/tests/test_matrix.py
python3 task4_transformations/tests/test_reflection.py
```

**Results:** Transformation outputs and the solar system animation are in `task4_transformations/outputs/`.

### Task 5 – Clipping Algorithms

Install its requirements:

```bash
python3 -m pip install -r task5_clipping/requirements.txt
```

Run tests:

```bash
python3 task5_clipping/part1_cohen_sutherland/test_part1.py
python3 task5_clipping/part2_sutherland_hodgman/test_part2.py
```

Run the interactive viewer:

```bash
python3 task5_clipping/part2_sutherland_hodgman/interactive_viewports.py
```

**Results:** Clipping screenshots and demonstrations are available in `task5_clipping/results/`.

### Task 6 – Monthly Rainfall Plotting

Generate the rainfall chart:

```bash
python3 task6_plotter/code/plotter.py
```

Run tests:

```bash
python3 -m unittest discover -s task6_plotter/tests -v
```

**Results:** `task6_plotter/outputs/bamenda_rainfall_chart.png`.

*Note: The rainfall dataset contains illustrative sample values, not verified historical measurements for Bamenda.*

## 4. Documentation and Reports

Each task folder contains its relevant source code, README, pseudocode where provided, tests, outputs and supporting documentation.


