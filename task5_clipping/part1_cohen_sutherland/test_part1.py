"""Part 1 tests: Cohen-Sutherland line clipping & Point clipping (PDF cases)."""

from line_point_clipping import (
    cohen_sutherland,
    compute_outcode,
    format_outcode,
    point_clip,
)


def assert_close(actual: float, expected: float, tol: float = 1e-2) -> None:
    assert abs(actual - expected) <= tol, f"Expected {expected}, got {actual}"


def test_part1() -> None:
    xmin, ymin, xmax, ymax = 10, 10, 30, 25

    print("=== PART 1 TEST 1: Cohen-Sutherland Segment (5, 15)-(35, 30) ===")
    c1 = compute_outcode(5, 15, xmin, ymin, xmax, ymax)
    c2 = compute_outcode(35, 30, xmin, ymin, xmax, ymax)
    assert format_outcode(c1) == "0001"
    assert format_outcode(c2) == "1010"
    res1 = cohen_sutherland(5, 15, 35, 30, xmin, ymin, xmax, ymax, verbose=True)
    assert res1 is not None
    assert_close(res1[0], 10.0)
    assert_close(res1[1], 17.5)
    assert_close(res1[2], 25.0)
    assert_close(res1[3], 25.0)

    print("\n=== PART 1 TEST 2: Cohen-Sutherland Segment (0, 0)-(8, 30) ===")
    c3 = compute_outcode(0, 0, xmin, ymin, xmax, ymax)
    c4 = compute_outcode(8, 30, xmin, ymin, xmax, ymax)
    assert format_outcode(c3) == "0101"
    assert format_outcode(c4) == "1001"
    assert format_outcode(c3 & c4) == "0001"
    res2 = cohen_sutherland(0, 0, 8, 30, xmin, ymin, xmax, ymax, verbose=True)
    assert res2 is None

    print("\n=== PART 1 TEST 3: Point Clipping (Markers) ===")
    assert point_clip(15, 20, xmin, ymin, xmax, ymax) == (15, 20)
    assert point_clip(10, 10, xmin, ymin, xmax, ymax) == (10, 10)
    assert point_clip(9, 20, xmin, ymin, xmax, ymax) is None
    assert point_clip(20, 26, xmin, ymin, xmax, ymax) is None
    print("  Point clipping assertions passed.")

    print("\nALL PART 1 TESTS PASSED!")


if __name__ == "__main__":
    test_part1()
