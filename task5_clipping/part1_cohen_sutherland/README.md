# Task 5 (Part 1) — Cohen–Sutherland Line Clipping, Point Clipping & Canvas

## Files
- `canvas.py`: Standalone `y`-up `Canvas` (`set_pixel(x, y, colour)`) matching Task 1's shared canvas interface.
- `line_point_clipping.py`: `compute_outcode`, `format_outcode`, `point_clip`, and `cohen_sutherland` (4-bit TBRL outcodes).
- `test_part1.py`: Automated tests matching the COME5101 PDF test cases (prints region codes and clipping steps).

## How to Run & Test
From the repository root (`Group-7-Computer-GRaphic/`):
```bash
python -m pip install -r task5_clipping/requirements.txt
python task5_clipping/part1_cohen_sutherland/test_part1.py
```

The standalone canvas module also uses NumPy and Pillow to store and save images.

Expected result:
- Prints region codes (`0001`, `1010`, `0101`, `1001`) and clipping steps for the PDF test segments.
- Ends with `ALL PART 1 TESTS PASSED!`.
