# Task 5: Clipping and Multiple Viewports

- **Course:** COME5101 – Computer Graphics Systems
- **Project:** Building a 2D Graphics Toolkit
- **Language:** Python 3
- **Team members:**
  - Njita Russel
  - Aliyu Aruna

## 1. About this project

How does a computer show only the part of a drawing that fits inside a window?

When we look through a camera frame, we naturally ignore everything outside the frame. The computer doesn't. It has the coordinates of every dot, line, and shape in the scene, so it needs a method to cut away what is outside and map what is inside onto the screen.

In this task we wrote all the clipping and viewport methods ourselves:

| Method | What we give it | How it works |
|---|---|---|
| **Point clipping** | A marker point `(x, y)` | Keeps the point only if it lies inside the window |
| **Cohen–Sutherland** | Two ends of a line `P1` and `P2` | Tags both ends with 4-bit codes, quickly accepts/rejects, and cuts crossing lines |
| **Sutherland–Hodgman** | The corners of a polygon | Cuts the shape against all 4 walls one by one so it stays closed |
| **Window-to-viewport** | World coordinates and a screen box | Scales and shifts the clipped scene into any box on the screen |

Our program can:

- Clip marker points, straight lines, and closed polygons against any rectangular window.
- Print the 4-bit region codes and every intermediate polygon step so the math can be checked.
- Display the same scene in **two viewports side by side**: a full overview and a zoomed window moved interactively with the arrow keys.

## 2. Main parts

| Part | What it does |
|---|---|
| Canvas | Creates the pixel grid, colours one pixel at a time, and flips `y` upwards |
| Point clipping | Keeps or hides marker dots based on window bounds |
| Cohen–Sutherland | Clips straight lines using 4-bit `TBRL` region codes |
| Sutherland–Hodgman | Clips polygons cleanly against Left, Bottom, Right, and Top walls |
| Window-to-viewport | Maps world coordinates into the Overview and Zoom viewports |
| Interactive viewer | Draws both viewports and pans the zoom window with the arrow keys |

## 3. Tools

- **Python 3:** all the clipping, mapping, and raster-drawing algorithms.
- **Pillow (PIL) & NumPy:** only to store/save the pixel buffer in Part 1's standalone canvas.
- **Tkinter:** only to display the finished pixel image and listen for arrow-key presses.

No built-in library draws, fills, transforms, or clips anything for us. Our own code chooses every pixel.

## 4. The canvas

Each part includes a pixel canvas using mathematical coordinates where **`y` increases upwards** from the bottom-left corner:

| File | Used by | What it can do |
|---|---|---|
| `part1_cohen_sutherland/canvas.py` | Part 1 | Colour a pixel, draw Bresenham lines, save PNG |
| `part2_sutherland_hodgman/raster_canvas.py` | Part 2 | Colour a pixel, draw Bresenham lines, scan-line fill polygons, export PPM |

```python
set_pixel(x, y, colour)    # colour one pixel with y increasing upwards
```

**Direction of `y`.** In our course, `y` increases upwards. In image arrays, row `0` is at the top. So `set_pixel` converts the row: `height - 1 - y`.

## 5. Point and line clipping (Cohen–Sutherland)

### 5.1 Point clipping

A marker `(x, y)` is kept if and only if it sits inside or on the border of the window:

```text
xmin <= x <= xmax  AND  ymin <= y <= ymax
```

### 5.2 The 4-bit region codes (`TBRL`)

Cohen–Sutherland divides space into 9 regions around the window `[xmin, xmax] × [ymin, ymax]` and gives each endpoint a 4-bit code:

| Bit | Position | Meaning | Condition |
|---|---|---|---|
| Bit 3 | `1000` (8) | **T**op | `y > ymax` |
| Bit 2 | `0100` (4) | **B**ottom | `y < ymin` |
| Bit 1 | `0010` (2) | **R**ight | `x > xmax` |
| Bit 0 | `0001` (1) | **L**eft | `x < xmin` |

A point inside the window has code `0000`.

### 5.3 The three-step loop

1. **AND check (`(p1_code & p2_code) != 0`):** Both ends share an outside side $\rightarrow$ **reject immediately**.
2. **OR check (`(p1_code | p2_code) == 0`):** Both ends are `0000` (inside) $\rightarrow$ **accept and draw**.
3. **Cut & repeat:** Pick an outside endpoint, find where the line crosses that boundary, replace the endpoint, recompute its 4-bit code, and repeat Steps 1–2.

**Example (window `10 <= x <= 30`, `10 <= y <= 25`):**
- Segment `(5, 15)–(35, 30)` has codes `0001` (Left) and `1010` (Top + Right).
- `AND = 0000`, `OR = 1011` $\rightarrow$ clip `P1` at `x = 10` to `(10, 17.5)` (`0000`), then clip `P2` at `y = 25` to `(25, 25)` (`0000`) $\rightarrow$ **accepted**.
- Segment `(0, 0)–(8, 30)` has codes `0101` and `1001`. `AND = 0001 != 0` $\rightarrow$ **rejected immediately**.

## 6. Polygon clipping (Sutherland–Hodgman)

Instead of clipping a shape against all four sides at once, Sutherland–Hodgman passes the polygon through **four walls in order**:

1. **Left** (`x >= xmin`)
2. **Bottom** (`y >= ymin`)
3. **Right** (`x <= xmax`)
4. **Top** (`y <= ymax`)

For each wall, we walk around the polygon edge by edge from **previous (`S`)** to **current (`P`)** and follow four rules:

| Edge (`S -> P`) | Meaning | What we keep |
|---|---|---|
| **Inside $\rightarrow$ Inside** | Both ends are inside | Keep `P` |
| **Inside $\rightarrow$ Outside** | Leaving the window | Keep only the border crossing `I` |
| **Outside $\rightarrow$ Outside** | Both ends are outside | Keep nothing |
| **Outside $\rightarrow$ Inside** | Entering the window | Keep crossing `I`, then `P` |

Because crossing points `I` are added in order, the clipped polygon **stays closed** along the window border so it can still be filled cleanly.

**Example:** Clipping the triangle `(15, 5), (35, 20), (20, 30)` against `10 <= x <= 30, 10 <= y <= 25` turns it into the 6-vertex hexagon `(19, 25), (16, 10), (21.67, 10), (30, 16.25), (30, 23.33), (27.5, 25)`.

## 7. Window-to-viewport and multiple viewports

Once shapes are clipped to a world window `[xw_min, xw_max] × [yw_min, yw_max]`, `window_to_viewport` maps each surviving point `(x, y)` into a pixel box `[xv_min, xv_max] × [yv_min, yv_max]` on screen:

```text
xv = xv_min + (x - xw_min) * (xv_max - xv_min) / (xw_max - xw_min)
yv = yv_min + (y - yw_min) * (yv_max - yw_min) / (yw_max - yw_min)
```

Our interactive demo uses this twice on the same canvas:
- **Left viewport (Overview):** Maps the full world `[10, 30] × [10, 25]` and draws a green rectangle showing the current zoom window.
- **Right viewport (Zoom):** Clips the same scene to the smaller zoom window and stretches it to fill the right box. Pressing the **Arrow keys** moves the zoom window and redraws live.

## 8. Project folder

```text
task5_clipping/
├── PSEUDOCODE.md
├── README.md
├── requirements.txt
├── Task5_Clipping_Report.docx
├── part1_cohen_sutherland/
│   ├── README.md
│   ├── canvas.py
│   ├── line_point_clipping.py
│   └── test_part1.py
├── part2_sutherland_hodgman/
│   ├── README.md
│   ├── polygon_viewports.py
│   ├── raster_canvas.py
│   ├── interactive_viewports.py
│   ├── test_part2.py
│   └── task5_part2_preview.ppm
└── results/
    ├── dual_viewports_default.png
    └── dual_viewports_panned.png
```

| File | Purpose |
|---|---|
| `PSEUDOCODE.md` | Complete pseudocode for Part 1, Part 2, and the dual-viewport loop |
| `part1_cohen_sutherland/canvas.py` | Standalone `y`-up canvas with `set_pixel` and local Bresenham helper |
| `part1_cohen_sutherland/line_point_clipping.py` | `compute_outcode`, `point_clip`, and `cohen_sutherland` |
| `part1_cohen_sutherland/test_part1.py` | Verifies the PDF line-clipping and point-clipping test cases |
| `part2_sutherland_hodgman/polygon_viewports.py` | `clip_polygon` (Sutherland–Hodgman) and `window_to_viewport` |
| `part2_sutherland_hodgman/raster_canvas.py` | Manual raster canvas (Bresenham lines, scan-line fill, circles, PPM) |
| `part2_sutherland_hodgman/interactive_viewports.py` | Arrow-key-controlled dual-viewport Tkinter demo |
| `part2_sutherland_hodgman/test_part2.py` | Verifies the PDF triangle-to-hexagon test and manual raster pixels |

## 9. How to run the program

Install dependencies (for Part 1's standalone canvas):

```powershell
python -m pip install -r task5_clipping/requirements.txt
```

From the repository root (`Group-7-Computer-GRaphic/`), run the tests and interactive demo:

```powershell
python task5_clipping/part1_cohen_sutherland/test_part1.py
python task5_clipping/part2_sutherland_hodgman/test_part2.py
python task5_clipping/part2_sutherland_hodgman/interactive_viewports.py
```

On Linux, write `python3` in place of `python`. Use the **Arrow keys (`↑`, `↓`, `←`, `→`)** in the interactive window to move the zoomed viewport.

## 10. Checking the results

We tested against the exact window `10 <= x <= 30, 10 <= y <= 25` from the assignment PDF:

| What should happen | Test / Output | Result |
|---|---|---|
| Segment `(5, 15)–(35, 30)`: codes `0001` and `1010` $\rightarrow$ `(10, 17.5)–(25, 25)` | `test_part1.py` | Correct |
| Segment `(0, 0)–(8, 30)`: codes `0101` and `1001`, `AND = 0001` $\rightarrow$ rejected | `test_part1.py` | Correct |
| Point markers: `(15, 20)` kept; `(9, 20)` and `(20, 26)` rejected | `test_part1.py` | Correct |
| Triangle `(15, 5), (35, 20), (20, 30)` $\rightarrow$ 6-vertex hexagon | `test_part2.py` | Correct |
| Window-to-viewport: `(20, 17.5)` maps to `(200, 150)` | `test_part2.py` | Correct |

## 11. Results

### Dual viewports (default zoom window `[12, 28] × [12, 23]`)

![Default dual viewports](results/dual_viewports_default.png)

- **Left box (Overview):** Shows the full `[10, 30] × [10, 25]` scene (red clipped hexagon, blue line, green dot `(15, 20)`) and the green zoom-window box.
- **Right box (Zoom Viewport):** Shows only what lies inside that green box, re-clipped and scaled to fill the viewport.

### Dual viewports after panning with arrow keys (`[14, 30] × [14, 25]`)

![Panned dual viewports](results/dual_viewports_panned.png)

Moving the zoom window right and up shifts the green box on the left and updates the clipped red hexagon, blue line, and green dot on the right in real time.

## 12. Team contributions

| Member | Contribution |
|---|---|
| Njita Russel | Part 1: `y`-up Canvas, Cohen–Sutherland line clipping, Point clipping, Part 1 tests |
| Aliyu Aruna | Part 2: Sutherland–Hodgman polygon clipping, Window-to-Viewport, `RasterCanvas`, Interactive dual-viewport demo, Part 2 tests |

## 13. Conclusion

We built a complete 2D clipping and viewport pipeline from first principles. Point clipping filters markers, Cohen–Sutherland trims lines using fast bitwise `AND`/`OR` region checks, Sutherland–Hodgman clips polygons sequentially while keeping them closed for filling, and Window-to-Viewport maps the same scene cleanly into multiple interactive viewports.
