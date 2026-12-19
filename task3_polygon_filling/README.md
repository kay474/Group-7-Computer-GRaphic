# Task 3: Polygon Filling with Scan Lines and Seeds

- **Course:** COME5101 – Computer Graphics Systems
- **Project:** Building a 2D Graphics Toolkit
- **Language:** Python 3
- **Team members:**
  - Mbungai Marie Josette (UBa23E0264)
  - Achucho Noel Mokum (UBa23E0203)

## 1. About this project

How does a computer colour the inside of a shape?

We see the inside of a triangle or a star at once. The computer doesn't. It knows only the corners, or the pixels of a border. It needs a method to decide which pixels are inside.

In this task we wrote two methods ourselves:

| Method | What we give it | How it works |
|---|---|---|
| **Scan-line fill** | The corners of the shape | Calculates where each row enters and leaves the shape |
| **Seed fill** | One pixel inside a border | Spreads from that pixel until it meets the border |

Our program can:

- Fill polygons with whole-number corners, including shapes with gaps and shapes that cross themselves.
- Use the **even–odd** rule or the **non-zero winding** rule.
- Fill with a solid colour, a checkerboard or diagonal hatching.
- Fill a bordered area from a single seed, without recursion.

## 2. Main parts

| Part | What it does |
|---|---|
| Canvas | Creates the image, colours one pixel, and remembers every colour |
| Edge table | Stores notes about every edge of the polygon |
| Active edges | Selects only the edges that are on the current row |
| Fill rules | Decide which parts of a row are inside |
| Patterns | Decide which inside pixels are coloured |
| Seed fill | Fills a bordered area, one run at a time |

## 3. Tools

- **Python 3:** all the algorithms.
- **Pillow (PIL):** only to create a blank image, set one pixel and save the image.

Pillow doesn't draw or fill anything for us. Our own code chooses every pixel.

## 4. The canvas

The canvas is the image we draw on. It is 400 pixels wide and 400 pixels high. Each method has its own canvas file:

| File | Used by | What it can do |
|---|---|---|
| `canvas_scan_fill.py` | Scan-line fill | Colour a pixel |
| `canvas_seed_fill.py` | Seed fill | Colour a pixel and read its colour |

```python
set_pixel(x, y, color)     # colour one pixel
get_pixel(x, y)            # ask which colour a pixel has (seed fill only)
```

**Direction of y.** In our course, y increases upwards. In Pillow, rows are counted from the top. So `set_pixel` converts the row: `H - 1 - y`.

**Remembering colours.** The scan-line fill calculates where to colour, so it never reads a pixel. The seed fill must look for the border, so it reads pixels all the time. The library may be used only to create an image, set a pixel and save it, so we keep our own list of colours, called `pixels`. `set_pixel` writes in the list and in the image, and `get_pixel` reads from the list.

## 5. The scan-line fill

![From corners to pixels](diagrams/pipeline.png)

### 5.1 The idea

We take one horizontal row at a time. We find where it crosses the edges, sort the crossings from left to right, and colour the parts that are inside.

<img src="diagrams/scanline.png" alt="A row crossing a U shape" width="480">

Here the crossings are 0, 3, 6 and 9. The row is inside from 0 to 3 and from 6 to 9. The part from 3 to 6 is a gap.

### 5.2 The edge table

For each edge we store five values:

| Value | Meaning |
|---|---|
| Start row | The lower y of the edge |
| Stop row | The upper y of the edge |
| First x | The x at the lower end |
| Move | How much x changes when we go up one row |
| Direction | +1 if the edge goes up, -1 if it goes down |

The move is calculated like this:

```
move = (x1 - x0) / (y1 - y0)
```

**Example:** for the edge from (2, 1) to (8, 4), move = (8 - 2) / (4 - 1) = **2**.

<img src="diagrams/crossing.png" alt="Moving along an edge" width="480">

On row 3 we are two rows above the start, so x = 2 + 2 × 2 = **6**.

- If an edge goes down, we store the direction -1 and swap its ends, so that every edge starts from the bottom.
- Horizontal edges are left out. They don't cross a row, and their move would need a division by zero.

### 5.3 The active edges

Most edges aren't on every row. On each row we use only the **active edges**, which are the edges that cross that row. For each row we:

1. Go through the edge table and select the active edges, with the test `start row <= row < stop row`.
2. Calculate the x of each active edge: `x = first x + (row - start row) * move`.
3. Sort the crossings from left to right.
4. Colour the inside parts.

We select the active edges again on each row. We don't keep them in a separate table from one row to the next.

**Example:** the polygon (4, 0), (9, 0), (9, 6), (4, 6), (1, 3).

| Row | Active edges | Crossings | Coloured |
|---|---|---|---|
| 0 | A, right | 4, 9 | 4 to 9 |
| 1 | A, right | 3, 9 | 3 to 9 |
| 2 | A, right | 2, 9 | 2 to 9 |
| 3 | **B**, right | 1, 9 | 1 to 9 |
| 4 | B, right | 2, 9 | 2 to 9 |
| 5 | B, right | 3, 9 | 3 to 9 |

On row 3, edge A stops and edge B starts. The diagram in the next section shows both.

### 5.4 Special case: a row through a corner

Row 3 goes exactly through the corner (1, 3). Edges A and B meet there, so both could give x = 1. The list would be 1, 1, 9, and the pairs would be wrong.

![The corner rule](diagrams/corner.png)

Our rule is:

```
start row <= row < stop row
```

An edge counts on the row where it starts, but not on the row where it stops. So only B is counted, and the list is 1, 9.

One result of this rule is that the top row of a polygon isn't filled.

### 5.5 Crossings between two pixels

A crossing can be a decimal number, but pixels are whole numbers. If a part goes from 2.3 to 6.8, we colour pixels 3 to 6. We round the start up with `ceil` and the end down with `floor`, so that we stay inside the shape.

## 6. The two fill rules

We go along the row from left to right and look at each edge we cross.

| Rule | At each edge | Inside when |
|---|---|---|
| **Even–odd** | Add 1 | The number is odd |
| **Non-zero winding** | Add 1 if the edge goes up, subtract 1 if it goes down | The total isn't zero |

For simple shapes, both rules give the same result. They can differ when a shape crosses itself.

**Example:** the star (10, 0), (16, 18), (1, 7), (19, 7), (4, 18). From the centre (10, 9), a ray to the right crosses two edges, and both go up.

![The two rules on the star](diagrams/rules.png)

- **Even–odd:** 2 is even, so the centre is empty.
- **Non-zero:** the winding number is 2, which isn't zero, so the centre is filled.

Our program moves along the row from the left side, so it gets -2 at the centre. The sign is different because it counts from the other side. The result is the same, because -2 isn't zero.

## 7. Pattern fills

The fill rule decides which pixels are inside. The pattern then decides which of them are coloured, using only the position of the pixel.

![The three patterns](diagrams/patterns.png)

| Pattern | A pixel is coloured when |
|---|---|
| Solid | Always |
| Checkerboard | `(x // 4 + y // 4)` is even |
| Diagonal hatching | `(x + y) % 8 < 2` |

- **Checkerboard:** `//` divides and removes the decimals, so it gives the number of the 4 × 4 block. Neighbouring blocks change between even and odd.
- **Hatching:** pixels with the same x + y are on the same diagonal. `% 8` repeats the diagonal every 8 pixels, and `< 2` makes each line 2 pixels wide.

## 8. The seed fill

Here the shape is already drawn as a border. We choose one pixel inside it, the **seed**.

![The steps of the seed fill](diagrams/seed.png)

We keep the seeds in a list and repeat these steps until the list is empty:

1. Take a seed from the list. If it's already filled, skip it.
2. Go left and right until the border.
3. Colour the whole run.
4. Look at the row above and the row below. Save **one** seed for each empty run.

**Why one seed per run?** One pixel is enough to find the rest of the run, so we store far fewer seeds than pixels.

**Why no recursion?** A recursive function calls itself again and again, and Python stops when there are too many calls. A list and a loop don't have this limit.

## 9. Project folder

```
task3_polygon_filling/
├── README.md
├── code/
│   ├── canvas_scan_fill.py
│   ├── scan_fill.py
│   ├── canvas_seed_fill.py
│   ├── seed_fill.py
│   └── seed.py
├── diagrams/          (the pictures that explain the methods)
└── results/           (the images made by the program)
```

| File | Purpose |
|---|---|
| `canvas_scan_fill.py` | The canvas for the scan-line fill |
| `scan_fill.py` | Edge table, active edges, fill rules, patterns and the star |
| `canvas_seed_fill.py` | The canvas for the seed fill, with `get_pixel` |
| `seed_fill.py` | Draws the border: `draw_line` and `draw_outline` |
| `seed.py` | The seed fill itself, and the star filled from seeds |

## 10. How to run the program

Install Pillow:

```
python -m pip install pillow
```

Go to the code folder and run the two programs:

```
cd task3_polygon_filling/code
python scan_fill.py
python seed.py
```

On Linux, write `python3` in place of `python`. The images are saved in the folder where you run the program. The `results` folder contains the images we made.

## 11. Checking the results

We used the star from the assignment, scaled by 20: (200, 0), (320, 360), (20, 140), (380, 140), (80, 360).

| What should happen | Image | Result |
|---|---|---|
| Even–odd: the central pentagon is empty | `star_evenodd.png` | Correct |
| Non-zero: the central pentagon is filled | `star_nonzero.png` | Correct |
| Both patterns follow the same rule as the solid fill | the four pattern images | Correct |
| Seed fill: the colour stays inside the border | `star_seed.png` | Correct |

## 12. Results

### The star with both rules

| | Solid | Checkerboard | Hatching |
|---|---|---|---|
| **Even–odd** | ![](results/star_evenodd.png) | ![](results/star_evenodd_checkerboard.png) | ![](results/star_evenodd_hatching.png) |
| **Non-zero** | ![](results/star_nonzero.png) | ![](results/star_nonzero_checkerboard.png) | ![](results/star_nonzero_hatching.png) |

The star points down because its first corner, (10, 0), is at the bottom and y increases upwards.

### The seed fill

![The star filled from six seeds](results/star_seed.png)

The lines of the star cross each other and make 6 closed areas: the centre and the 5 points. A seed can't pass through a line, so we use 6 seeds, one for each area.

## 13. Team contributions

| Member | Contribution |
|---|---|
| Mbungai Marie Josette | Scan-line fill |
| Achucho Noel Mokum | Seed fill |

## 14. Conclusion

We filled shapes in two different ways. The scan-line fill calculates where each row enters and leaves a polygon. The seed fill looks at the pixels and spreads until it meets a border.

We learned why an edge table saves work, why a corner must be counted only once, and why two correct rules can fill the same star differently.
