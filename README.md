# 🎨 Task 1: Styled Line Drawing Using Bresenham's Algorithm

**Course:** COME5101 – Computer Graphics Systems  
**Project:** Building a 2D Graphics Toolkit  
**Language:** Python 3  
**Team Members:** Valeuga Kelsey and Lanso James

---

## Task 2: Ellipses, Circles & Atom Drawing

**Team Members (Task 2):** Mbuh Blaise and Nuru Mohammed

Implementation of the Midpoint Ellipse Algorithm (two-region), circle drawing as a special case (`rx == ry`), and an atom illustration (three rotated orbital ellipses + filled nucleus). See `Task2_Ellipses_Deliverables/task2_ellipses/` for code, tests, and outputs.

Run:
```bash
cd Task2_Ellipses_Deliverables/task2_ellipses
python3 test_task2.py
```

---

## 1. About This Project

Have you ever wondered how a computer draws a straight line on a screen?

A computer screen is made up of tiny squares called **pixels**. To draw a line, the computer must decide which pixels should be coloured so that they form a straight line.

In this task, we developed a simple 2D line-drawing system using **Bresenham's Line Drawing Algorithm**.

Instead of using Python's built-in line-drawing functions, we implemented the algorithm ourselves. This allows us to understand how a computer selects individual pixels to form a line.

Our program can:

- Draw ordinary solid lines.
- Draw dashed and dotted lines.
- Draw lines with different thicknesses.
- Draw lines in all eight octants.
- Generate a 20 × 20 dotted graph-paper grid with solid axes.

## 2. What Are We Trying to Achieve?

The main goal is to understand how raster graphics work by implementing line drawing at the pixel level.

We divided the implementation into five main parts:

| Part | What it does |
|---|---|
| Canvas | Creates the drawing area and plots individual pixels. |
| Bresenham algorithm | Calculates which pixels form a straight line. |
| Eight octants | Allows lines to be drawn in every direction. |
| Line styling | Produces solid, dashed, dotted and thick lines. |
| Graph paper | Creates a dotted 20 × 20 grid with solid axes. |

## 3. Tools and Technologies

We used the following technologies:

- **Python 3:** Used to write the drawing algorithms.
- **Pillow (PIL):** Used to create a blank image, access pixels and save images.
- **Ubuntu Linux:** Our development environment.
- **Git and GitHub:** Used to manage and share our source code.

**Important:** Pillow does not draw the lines for us. Our own Bresenham implementation decides which pixels to colour.

## 4. Understanding How the Program Works

### 4.1 The Canvas

Before drawing anything, we need a surface on which to draw.

We created a class called `Canvas`.

Think of it as a blank sheet of paper. It provides a method called:

```python
set_pixel(x, y, colour)
```

This method colours one pixel at a particular coordinate.

For example:

```python
canvas.set_pixel(50, 50, (255, 0, 0))
```

This colours the pixel at coordinate `(50, 50)` red.

The Canvas also handles coordinate conversion because mathematical graphs normally have the y-axis increasing upwards, while image coordinates increase downwards.

### 4.2 Bresenham's Line Drawing Algorithm

Imagine that we want to draw a line between two points:

- Starting point: `(5, 5)`
- Ending point: `(17, 12)`

The computer cannot colour an infinitely thin mathematical line. It must choose actual pixels.

Bresenham's algorithm solves this problem by calculating which pixel is the best next choice.

It uses a value called the **decision parameter**.

The decision parameter helps the algorithm decide whether it should move diagonally or continue horizontally or vertically.

For a line where horizontal movement is greater than or equal to vertical movement:

\[
p_0 = 2dy-dx
\]

For a line where vertical movement is greater:

\[
p_0 = 2dx-dy
\]

Where:

- `dx` is the difference between the x-coordinates.
- `dy` is the difference between the y-coordinates.
- `p0` is the initial decision parameter.

For our example:

\[
dx=17-5=12
\]

\[
dy=12-5=7
\]

Therefore:

\[
p_0=2(7)-12=2
\]

The initial decision parameter is **2**.

The algorithm continues updating this value as it selects pixels until it reaches the ending point.

### 4.3 Drawing in All Eight Octants

A line can travel in different directions.

For example, it can move:

- Towards the right and upwards.
- Towards the left and upwards.
- Towards the right and downwards.
- Towards the left and downwards.

It can also be steep or shallow.

These different directions are grouped into eight regions called **octants**.

Our implementation supports all eight octants by checking the direction of movement and identifying the major axis.

This means the algorithm does not only work for lines that slope upwards to the right. It works in every direction.

### 4.4 Creating Different Line Styles

We extended our line-drawing function to support different patterns.

A binary pattern determines whether a pixel should be drawn or skipped.

For example:

| Pattern | Appearance | Explanation |
|---|---|---|
| `1` | Solid | Every pixel is drawn. |
| `11110000` | Dashed | Four pixels are drawn, then four skipped. |
| `10001000` | Dotted | One pixel is drawn, followed by three skipped. |

The patterns repeat until the line reaches its endpoint.

### 4.5 Drawing Thick Lines

We also added a `width` parameter to our drawing function.

This allows us to increase the thickness of a line.

For example:

```python
draw_line(canvas, 30, 130, 450, 130, width=5)
```

This draws a line with a thickness of five pixels.

The program plots additional pixels perpendicular to the line's major axis.

### 4.6 Creating Graph Paper

The final part of our implementation generates a 20 × 20 dotted graph-paper grid.

It contains:

- 21 vertical grid boundaries.
- 21 horizontal grid boundaries.
- Dotted grey grid lines.
- A solid horizontal axis.
- A solid vertical axis.
- Three-pixel-thick axes.

This demonstrates how the line-drawing algorithm can be reused to create a larger graphics object.

## 5. Project Folder Structure

```text
task1_styled_lines/
│
├── README.md
│
├── code/
│   ├── canvas.py
│   ├── bresenham.py
│   ├── test_octants.py
│   └── test_line_styles.py
│
└── tests/
    ├── bresenham_test.png
    ├── graph_paper.png
    └── line_styles_test.png
```

### What are these files for?

| File | Purpose |
|---|---|
| `canvas.py` | Creates the drawing surface and plots pixels. |
| `bresenham.py` | Contains the line-drawing algorithm and graph-paper generation. |
| `test_octants.py` | Tests the algorithm in all eight octants. |
| `test_line_styles.py` | Tests solid, dashed, dotted and thick lines. |

## 6. How to Install and Run the Program

### Step 1: Install Pillow

Open your Ubuntu terminal and run:

```bash
sudo apt install python3-pil
```

### Step 2: Enter the project directory

```bash
cd task1_styled_lines/code
```

### Step 3: Run the main program

```bash
python3 bresenham.py
```

This generates the Bresenham test image and graph-paper image.

### Step 4: Test all eight octants

```bash
python3 test_octants.py
```

### Step 5: Test the line styles

```bash
python3 test_line_styles.py
```

The generated images are saved inside the `tests` folder.

## 7. Testing and Results

We performed tests to verify that the implementation works correctly.

### Eight-Octant Test

We tested eight different line directions, starting from `(10, 10)`.

All eight tests passed.

| Octant | Result |
|---|---|
| 1 | PASS |
| 2 | PASS |
| 3 | PASS |
| 4 | PASS |
| 5 | PASS |
| 6 | PASS |
| 7 | PASS |
| 8 | PASS |

Each test also checked the starting point, ending point, expected number of pixels and whether consecutive pixels were connected.

### Line Style Test

We tested:

- Solid lines.
- Dashed lines.
- Dotted lines.
- Five-pixel-thick solid lines.
- Five-pixel-thick dashed lines.

All these tests executed successfully.

### Graph Paper Test

The program successfully generated the 20 × 20 dotted grid with solid horizontal and vertical axes.

## 8. Screenshots of Our Results

### Bresenham Line Test

This image shows the line generated between the specified starting and ending coordinates.

![Bresenham test](tests/bresenham_test.png)

### Line Styles Test

This image demonstrates the different line patterns and thicknesses.

![Line styles](tests/line_styles_test.png)

### Graph Paper

This image shows the generated 20 × 20 dotted grid.

![Graph paper](tests/graph_paper.png)

## 9. Team Contributions

| Member | Contribution |
|---|---|
| Kelsey | Task coordination and implementation of the line-drawing system. |
| James | Collaboration on Task 1 implementation and testing. |

## 10. Conclusion

Through this task, we implemented a basic 2D raster line-drawing system using Bresenham's algorithm.

We learned how a computer selects individual pixels to represent straight lines and how a decision parameter helps determine the next pixel.

We also extended the implementation to support all eight octants, different line styles, variable thickness and graph-paper generation.

The task provides a foundation for understanding more advanced computer graphics algorithms.
