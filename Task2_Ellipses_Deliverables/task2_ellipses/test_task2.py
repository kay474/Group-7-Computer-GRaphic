"""
test_task2.py
Verification suite for Task 2 (Ellipses, Circles, and Atom Illustration).
Validates the exact lecturer test case (rx=8, ry=6) and generates output PNG images.
"""

from canvas_stub import Canvas
from ellipses import generate_ellipse_points, draw_ellipse, draw_circle, draw_atom


def run_exact_test_case():
    print("=" * 68)
    print("TASK 2 TEST CASE: Midpoint Ellipse (rx=8, ry=6, centre=(0,0))")
    print("=" * 68)
    _, log = generate_ellipse_points(0, 0, 8, 6, trace=True)

    p1_init = log["p1_initial"]
    print(f"Initial Region 1 Decision Parameter p1_0 = {p1_init}")
    assert p1_init == -332.0, f"Expected -332.0, got {p1_init}"

    r1_coords = [(s["x"], s["y"]) for s in log["region1"] if s["step"] > 0]
    r2_coords = [(s["x"], s["y"]) for s in log["region2"]]

    print("\n--- Region 1 Steps (Quadrant 1) ---")
    for s in log["region1"]:
        if s["step"] == 0:
            print(f"  Step 0: Start ({s['x']}, {s['y']}), p1_0 = {s['p1']}")
        else:
            print(f"  Step {s['step']}: p1_prev = {s['p1_before']:>6.1f} -> Plot ({s['x']}, {s['y']}), p1_next = {s['p1_after']:>6.1f}")

    print("\n--- Region 2 Steps (Quadrant 1) ---")
    for s in log["region2"]:
        print(f"  Step {s['step']}: p2_prev = {s['p2_before']:>6.1f} -> Plot ({s['x']}, {s['y']}), p2_next = {s['p2_after']:>6.1f}")

    expected_r1 = [(1, 6), (2, 6), (3, 6), (4, 5), (5, 5), (6, 4), (7, 3)]
    expected_r2 = [(8, 2), (8, 1), (8, 0)]

    print("\nRegion 1 Plotted Points:", r1_coords)
    print("Expected Region 1:      ", expected_r1)
    assert r1_coords == expected_r1, f"Mismatch in Region 1: {r1_coords}"

    print("Region 2 Plotted Points:", r2_coords)
    print("Expected Region 2:      ", expected_r2)
    assert r2_coords == expected_r2, f"Mismatch in Region 2: {r2_coords}"
    print("\n[PASS] Exact lecturer test case matched 100%!")


def generate_visual_outputs():
    # 1. Visual verification of scaled test ellipse + circle special case (rx = ry)
    c_shapes = Canvas(width=500, height=500, bg_color=(250, 250, 252))
    draw_ellipse(c_shapes, xc=250, yc=250, rx=160, ry=120, colour=(21, 101, 192))
    draw_circle(c_shapes, xc=250, yc=250, r=120, colour=(46, 125, 50), filled=False)
    c_shapes.save("task2_ellipse_and_circle.png")
    print("Saved task2_ellipse_and_circle.png")

    # 2. Visual verification of the Atom illustration (0, 60, 120 deg orbits + filled nucleus)
    c_atom = Canvas(width=500, height=500, bg_color=(255, 255, 255))
    draw_atom(c_atom, xc=250, yc=250, rx=190, ry=65, nucleus_r=26)
    c_atom.save("task2_atom.png")
    print("Saved task2_atom.png")


if __name__ == "__main__":
    run_exact_test_case()
    generate_visual_outputs()
