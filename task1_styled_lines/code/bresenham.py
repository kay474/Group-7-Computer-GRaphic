
from canvas import Canvas


def sign(value):
    """Return the direction of movement."""
    if value > 0:
        return 1
    elif value < 0:
        return -1
    return 0


def bresenham_points(x1, y1, x2, y2):
    """
    Generate Bresenham line pixels for all eight octants.

    Returns:
        points: List of (x, y) pixel coordinates.
        decisions: Decision parameter at each pixel.
    """

    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    sx = sign(x2 - x1)
    sy = sign(y2 - y1)

    x = x1
    y = y1

    points = []
    decisions = []

    # Case 1: Horizontal-major or diagonal line
    if dx >= dy:

        p = 2 * dy - dx

        for step in range(dx + 1):

            points.append((x, y))
            decisions.append(p)

            if step == dx:
                break

            if p >= 0:
                y += sy
                p += 2 * dy - 2 * dx
            else:
                p += 2 * dy

            x += sx

    # Case 2: Vertical-major line
    else:

        p = 2 * dx - dy

        for step in range(dy + 1):

            points.append((x, y))
            decisions.append(p)

            if step == dy:
                break

            if p >= 0:
                x += sx
                p += 2 * dx - 2 * dy
            else:
                p += 2 * dx

            y += sy

    return points, decisions


def draw_line(canvas, x1, y1, x2, y2,
              colour=(0, 0, 0),
              pattern="11111111",
              width=1):
    """
    Draw a styled Bresenham line.

    pattern controls which pixels are drawn.
    width controls the thickness.
    """

    if not pattern or any(bit not in "01" for bit in pattern):
        raise ValueError("Pattern must contain only 0 and 1.")

    if width < 1:
        raise ValueError("Width must be at least 1.")

    points, decisions = bresenham_points(x1, y1, x2, y2)

    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    # Determine the major axis.
    x_major = dx >= dy

    for index, (x, y) in enumerate(points):

        # Repeat the bit pattern along the line.
        bit = pattern[index % len(pattern)]

        if bit == "1":

            # Draw parallel spans perpendicular to major axis.
            start = -(width // 2)

            for offset in range(width):

                distance = start + offset

                if x_major:
                    canvas.set_pixel(
                        x, y + distance, colour
                    )
                else:
                    canvas.set_pixel(
                        x + distance, y, colour
                    )

    return points, decisions


def create_graph_paper():
    """Create a 20 x 20 dotted graph-paper grid."""

    canvas = Canvas(500, 500, "white")

    margin = 40
    cell_size = 20
    grid_end = margin + (20 * cell_size)

    grey = (190, 190, 190)
    black = (0, 0, 0)

    # Draw 21 vertical dotted grid lines.
    for i in range(21):

        x = margin + i * cell_size

        draw_line(
            canvas,
            x, margin,
            x, grid_end,
            colour=grey,
            pattern="1000",
            width=1
        )

    # Draw 21 horizontal dotted grid lines.
    for i in range(21):

        y = margin + i * cell_size

        draw_line(
            canvas,
            margin, y,
            grid_end, y,
            colour=grey,
            pattern="1000",
            width=1
        )

    # Draw solid 3-pixel-thick x-axis.
    center = margin + 10 * cell_size

    draw_line(
        canvas,
        margin, center,
        grid_end, center,
        colour=black,
        pattern="1",
        width=3
    )

    # Draw solid 3-pixel-thick y-axis.
    draw_line(
        canvas,
        center, margin,
        center, grid_end,
        colour=black,
        pattern="1",
        width=3
    )

    canvas.save("../tests/graph_paper.png")

    print("Graph paper created successfully!")


if __name__ == "__main__":

    # Required lecturer test.
    canvas = Canvas(500, 400, "white")

    points, decisions = bresenham_points(
        5, 5, 17, 12
    )

    print("BRESENHAM LINE TEST")
    print("Start: (5, 5)")
    print("End:   (17, 12)")
    print("Delta X:", abs(17 - 5))
    print("Delta Y:", abs(12 - 5))
    print("Initial decision parameter:", decisions[0])

    print("\nPixels and decision parameters:")

    for point, parameter in zip(points, decisions):
        print(f"{point}  p = {parameter}")

    # Draw the required solid line.
    draw_line(
        canvas,
        5, 5, 17, 12,
        colour=(255, 0, 0),
        pattern="1",
        width=1
    )

    canvas.save("../tests/bresenham_test.png")

    # Create graph paper.
    create_graph_paper()

    print("\nAll tests completed.")
