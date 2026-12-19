# COME5101 Computer Graphics Systems — Task 2: Ellipses & Circles

**University of Bamenda — National Higher Polytechnic Institute (NAHPI)**  
**Department of Computer Engineering (Level 500 / Year 4)**  
**Course:** COME5101 Computer Graphics Systems  
**Instructor:** Kunde N. Godfrey  
**Group Members (Task 2):** Mbuh Blaise and Nuru Mohammed  

---

## 1. Overview
This folder contains the first-principles pixel-level implementation of **Task 2 (Ellipses)** for the 2D Graphics Toolkit:
- **`ellipses.py`**: Implements the Midpoint Ellipse Algorithm (two-region decision logic + 4-way symmetry), Circle drawing as a special case ($r_x = r_y$), and the Atom illustration (three orbital ellipses rotated by $0^\circ, 60^\circ, 120^\circ$ around a filled circular nucleus).
- **`test_task2.py`**: Runs the exact numerical verification test case ($r_x = 8, r_y = 6$, center $(0,0)$) and generates output PNG images.
- **`canvas_stub.py`**: Standalone y-up integer pixel buffer (`set_pixel(x, y, colour)`) matching Task 1's shared canvas interface so Task 2 can run standalone or drop directly into the integrated toolkit.
- **`transforms_stub.py`**: $3 	imes 3$ homogeneous transformation matrices matching Task 4's interface (`T(xc, yc) · R(θ) · T(-xc, -yc)`) for rotating plotted ellipse points.

---

## 2. Requirements & Setup
- Python 3.8+
- `numpy` and `pillow` (used strictly for the blank pixel array and saving PNG output—no built-in shape drawing functions are used).

Install dependencies:
```bash
pip install numpy pillow
```

---

## 3. How to Run
Navigate to the `task2_ellipses` directory and execute the test script:
```bash
cd task2_ellipses
python test_task2.py
```

### Expected Output
1. **Console Verification:** Prints step-by-step decision parameters confirming $p_{1,0} = -332$, Region 1 points `(1,6), (2,6), (3,6), (4,5), (5,5), (6,4), (7,3)`, and Region 2 points `(8,2), (8,1), (8,0)`.
2. **Generated Images:**
   - `task2_ellipse_and_circle.png`: Demonstrates an ellipse ($r_x=160, r_y=120$) alongside a circle special case ($r_x=r_y=120$).
   - `task2_atom.png`: Renders the three rotated orbital ellipses ($0^\circ, 60^\circ, 120^\circ$) and filled nucleus.
