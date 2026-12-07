"""Part 1: Point Clipping and Cohen-Sutherland Line Clipping.

Implements from first principles:
1. 4-bit TBRL region outcodes (Top, Bottom, Right, Left).
2. Point clipping (for chart markers).
3. Cohen-Sutherland line clipping.
"""

from typing import Optional, Tuple

Point = Tuple[float, float]
Segment = Tuple[float, float, float, float]

# 4-bit TBRL region outcodes (Top, Bottom, Right, Left)
INSIDE = 0b0000  # 0
LEFT = 0b0001    # 1
RIGHT = 0b0010   # 2
BOTTOM = 0b0100  # 4
TOP = 0b1000     # 8


def format_outcode(code: int) -> str:
    """Format a 4-bit outcode as a 4-character binary string (e.g. '0101')."""
    return f"{code:04b}"


def compute_outcode(
    x: float,
    y: float,
    xmin: float,
    ymin: float,
    xmax: float,
    ymax: float,
) -> int:
    """Compute the 4-bit TBRL region code of point (x, y) against the window."""
    code = INSIDE
    if x < xmin:
        code |= LEFT
    elif x > xmax:
        code |= RIGHT
    if y < ymin:
        code |= BOTTOM
    elif y > ymax:
        code |= TOP
    return code


def point_clip(
    x: float,
    y: float,
    xmin: float,
    ymin: float,
    xmax: float,
    ymax: float,
) -> Optional[Point]:
    """Clip a single point (e.g., a marker) against [xmin, xmax] x [ymin, ymax].

    Returns (x, y) if inside or on the boundary, otherwise None.
    """
    if xmin <= x <= xmax and ymin <= y <= ymax:
        return (x, y)
    return None


def cohen_sutherland(
    p1_x: float,
    p1_y: float,
    p2_x: float,
    p2_y: float,
    xmin: float,
    ymin: float,
    xmax: float,
    ymax: float,
    verbose: bool = False,
) -> Optional[Segment]:
    """Clip line segment P1(p1_x, p1_y)-P2(p2_x, p2_y) using Cohen-Sutherland.

    Sequence per iteration:
      1. AND check: (p1_code & p2_code) != 0 -> both share an outside side -> REJECT.
      2. OR check:  (p1_code | p2_code) == 0 -> both inside -> ACCEPT.
      3. Otherwise: clip one outside endpoint (P1 or P2) to a window edge and repeat.
    """
    p1_code = compute_outcode(p1_x, p1_y, xmin, ymin, xmax, ymax)
    p2_code = compute_outcode(p2_x, p2_y, xmin, ymin, xmax, ymax)

    if verbose:
        print(
            f"  Initial: P1=({p1_x}, {p1_y}) code={format_outcode(p1_code)}, "
            f"P2=({p2_x}, {p2_y}) code={format_outcode(p2_code)}"
        )

    while True:
        if (p1_code & p2_code) != 0:
            # Both endpoints share at least one outside region -> Trivial Reject
            if verbose:
                print(
                    f"  -> Trivial REJECT: AND={format_outcode(p1_code & p2_code)}"
                )
            return None

        if (p1_code | p2_code) == 0:
            # Both endpoints are inside (0000) -> Trivial Accept
            if verbose:
                print(
                    f"  -> Trivial ACCEPT: ({p1_x:g}, {p1_y:g}) to ({p2_x:g}, {p2_y:g})"
                )
            return (p1_x, p1_y, p2_x, p2_y)

        # At least one endpoint is outside; pick an outside endpoint
        outside_code = p1_code if p1_code != 0 else p2_code

        if outside_code & TOP:
            x = p1_x + (p2_x - p1_x) * (ymax - p1_y) / (p2_y - p1_y)
            y = ymax
            edge = "TOP"
        elif outside_code & BOTTOM:
            x = p1_x + (p2_x - p1_x) * (ymin - p1_y) / (p2_y - p1_y)
            y = ymin
            edge = "BOTTOM"
        elif outside_code & RIGHT:
            y = p1_y + (p2_y - p1_y) * (xmax - p1_x) / (p2_x - p1_x)
            x = xmax
            edge = "RIGHT"
        else:
            y = p1_y + (p2_y - p1_y) * (xmin - p1_x) / (p2_x - p1_x)
            x = xmin
            edge = "LEFT"

        if outside_code == p1_code:
            p1_x, p1_y = x, y
            p1_code = compute_outcode(p1_x, p1_y, xmin, ymin, xmax, ymax)
            if verbose:
                print(
                    f"  Clip P1 against {edge}: P1=({p1_x:g}, {p1_y:g}) "
                    f"code={format_outcode(p1_code)}"
                )
        else:
            p2_x, p2_y = x, y
            p2_code = compute_outcode(p2_x, p2_y, xmin, ymin, xmax, ymax)
            if verbose:
                print(
                    f"  Clip P2 against {edge}: P2=({p2_x:g}, {p2_y:g}) "
                    f"code={format_outcode(p2_code)}"
                )
