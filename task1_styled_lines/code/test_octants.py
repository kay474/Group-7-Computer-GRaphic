
from bresenham import bresenham_points

start_x = 10
start_y = 10

# Eight directions around the starting point.
test_cases = [
    (20, 15),  # Octant 1: right, shallow
    (15, 20),  # Octant 2: right, steep
    (5, 20),   # Octant 3: left, steep
    (0, 15),   # Octant 4: left, shallow
    (0, 5),    # Octant 5: left, shallow downward
    (5, 0),    # Octant 6: left, steep downward
    (15, 0),   # Octant 7: right, steep downward
    (20, 5),   # Octant 8: right, shallow downward
]

print("TESTING BRESENHAM IN ALL EIGHT OCTANTS")
print("--------------------------------------")

for number, (end_x, end_y) in enumerate(test_cases, start=1):

    points, decisions = bresenham_points(
        start_x, start_y, end_x, end_y
    )

    expected_count = max(
        abs(end_x - start_x),
        abs(end_y - start_y)
    ) + 1

    # Check first and last pixels.
    correct_start = points[0] == (start_x, start_y)
    correct_end = points[-1] == (end_x, end_y)

    # Check number of pixels.
    correct_count = len(points) == expected_count

    # Check that consecutive pixels are neighbours.
    correct_steps = all(
        abs(points[i + 1][0] - points[i][0]) <= 1
        and abs(points[i + 1][1] - points[i][1]) <= 1
        for i in range(len(points) - 1)
    )

    passed = (
        correct_start
        and correct_end
        and correct_count
        and correct_steps
    )

    print(f"Octant {number}: {'PASS' if passed else 'FAIL'}")
    print("  Start:", points[0])
    print("  End:", points[-1])
    print("  Number of pixels:", len(points))

print("--------------------------------------")
print("Eight-octant tests completed.")
