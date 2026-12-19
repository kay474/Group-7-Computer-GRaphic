"""Sutherland-Hodgman polygon clipping and window-to-viewport mapping."""

from typing import Callable, Iterable, List, Optional, Tuple

Point = Tuple[float, float]
Polygon = List[Point]


def window_to_viewport(
    x: float,
    y: float,
    xw_min: float,
    yw_min: float,
    xw_max: float,
    yw_max: float,
    xv_min: float,
    yv_min: float,
    xv_max: float,
    yv_max: float,
) -> Point:
    """Map one point from a world window to a pixel viewport."""
    sx = (xv_max - xv_min) / (xw_max - xw_min)
    sy = (yv_max - yv_min) / (yw_max - yw_min)
    xv = xv_min + (x - xw_min) * sx
    yv = yv_min + (y - yw_min) * sy
    return (xv, yv)


def clip_polygon(
    polygon: Iterable[Point],
    xmin: float,
    ymin: float,
    xmax: float,
    ymax: float,
    verbose: bool = False,
) -> Polygon:
    """Clip a polygon with the Sutherland-Hodgman algorithm."""
    output: Polygon = list(polygon)
    if len(output) < 3:
        return []

    clips: List[Tuple[str, Callable[[Point], bool], Callable[[Point, Point], Point]]] = [
        ("LEFT", lambda p: p[0] >= xmin, lambda s, e: (xmin, s[1] + (e[1] - s[1]) * (xmin - s[0]) / (e[0] - s[0]))),
        ("BOTTOM", lambda p: p[1] >= ymin, lambda s, e: (s[0] + (e[0] - s[0]) * (ymin - s[1]) / (e[1] - s[1]), ymin)),
        ("RIGHT", lambda p: p[0] <= xmax, lambda s, e: (xmax, s[1] + (e[1] - s[1]) * (xmax - s[0]) / (e[0] - s[0]))),
        ("TOP", lambda p: p[1] <= ymax, lambda s, e: (s[0] + (e[0] - s[0]) * (ymax - s[1]) / (e[1] - s[1]), ymax)),
    ]

    for edge_name, inside, intersection in clips:
        if not output:
            break

        clipped: Polygon = []
        previous = output[-1]
        previous_inside = inside(previous)

        for current in output:
            current_inside = inside(current)

            if current_inside:
                if not previous_inside:
                    clipped.append(intersection(previous, current))
                clipped.append(current)
            elif previous_inside:
                clipped.append(intersection(previous, current))

            previous = current
            previous_inside = current_inside

        output = clipped
        if verbose:
            print(f"  After {edge_name}: {output}")

    return output
