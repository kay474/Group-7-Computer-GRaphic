# Task 5 — Clipping and Viewports (COME5101 Group 7)

## Structure
- `part1_cohen_sutherland/` — Line clipping (Cohen–Sutherland), point clipping (`point_clip`), and standalone `y`-up `Canvas`.
- `part2_sutherland_hodgman/` — Polygon clipping (Sutherland–Hodgman), `window_to_viewport`, manual `RasterCanvas`, and interactive dual-viewport Tkinter demo.

## How to Run
From the repository root (`Group-7-Computer-GRaphic/`):

```bash
# Install dependencies (for Part 1's standalone Canvas)
python -m pip install -r task5_clipping/requirements.txt

# 1. Run Part 1 tests (Cohen–Sutherland & Point Clipping)
python task5_clipping/part1_cohen_sutherland/test_part1.py

# 2. Run Part 2 tests (Sutherland–Hodgman, Window-to-Viewport & RasterCanvas)
python task5_clipping/part2_sutherland_hodgman/test_part2.py

# 3. Run interactive two-viewport demo (use Arrow keys to move the zoom window)
python task5_clipping/part2_sutherland_hodgman/interactive_viewports.py
```
