# Task 5: Pseudocode

**Team members:** Njita Russel, Aliyu Aruna

## Part A: Point and line clipping (`part1_cohen_sutherland/line_point_clipping.py`)

### A1. Point clipping (for markers)

```text
FUNCTION PointClip(x, y, xmin, ymin, xmax, ymax)
    IF xmin <= x AND x <= xmax AND ymin <= y AND y <= ymax THEN
        RETURN (x, y)
    ELSE
        RETURN NONE
    END IF
END FUNCTION
```

### A2. Give each endpoint a 4-bit region code

The 4 bits follow **TBRL** order: Top (`1000`), Bottom (`0100`), Right (`0010`), Left (`0001`).

```text
FUNCTION ComputeOutcode(x, y, xmin, ymin, xmax, ymax)
    code ← 0000

    IF x < xmin THEN
        code ← code OR 0001                 // Left
    ELSE IF x > xmax THEN
        code ← code OR 0010                 // Right
    END IF

    IF y < ymin THEN
        code ← code OR 0100                 // Bottom
    ELSE IF y > ymax THEN
        code ← code OR 1000                 // Top
    END IF

    RETURN code
END FUNCTION
```

### A3. Cohen–Sutherland line clipping

```text
ALGORITHM CohenSutherland(p1_x, p1_y, p2_x, p2_y, xmin, ymin, xmax, ymax)
    p1_code ← ComputeOutcode(p1_x, p1_y, xmin, ymin, xmax, ymax)
    p2_code ← ComputeOutcode(p2_x, p2_y, xmin, ymin, xmax, ymax)

    LOOP FOREVER
        IF (p1_code AND p2_code) ≠ 0000 THEN
            RETURN NONE                     // both ends are on the same outside side
        END IF

        IF (p1_code OR p2_code) = 0000 THEN
            RETURN (p1_x, p1_y, p2_x, p2_y) // both ends are inside the box
        END IF

        // Pick one endpoint that is still outside
        IF p1_code ≠ 0000 THEN
            outside_code ← p1_code
        ELSE
            outside_code ← p2_code
        END IF

        IF (outside_code AND 1000) ≠ 0000 THEN          // Top edge
            x ← p1_x + (p2_x - p1_x) * (ymax - p1_y) / (p2_y - p1_y)
            y ← ymax
        ELSE IF (outside_code AND 0100) ≠ 0000 THEN     // Bottom edge
            x ← p1_x + (p2_x - p1_x) * (ymin - p1_y) / (p2_y - p1_y)
            y ← ymin
        ELSE IF (outside_code AND 0010) ≠ 0000 THEN     // Right edge
            y ← p1_y + (p2_y - p1_y) * (xmax - p1_x) / (p2_x - p1_x)
            x ← xmax
        ELSE                                            // Left edge
            y ← p1_y + (p2_y - p1_y) * (xmin - p1_x) / (p2_x - p1_x)
            x ← xmin
        END IF

        IF outside_code = p1_code THEN
            p1_x ← x
            p1_y ← y
            p1_code ← ComputeOutcode(p1_x, p1_y, xmin, ymin, xmax, ymax)
        ELSE
            p2_x ← x
            p2_y ← y
            p2_code ← ComputeOutcode(p2_x, p2_y, xmin, ymin, xmax, ymax)
        END IF
    END LOOP
END ALGORITHM
```

## Part B: Polygon clipping and viewports (`part2_sutherland_hodgman/polygon_viewports.py`)

### B1. Clip a polygon against one wall

```text
FUNCTION ClipAgainstEdge(vertices, IsInside, Intersection)
    IF vertices is empty THEN
        RETURN empty list
    END IF

    clipped ← empty list
    previous ← last vertex of vertices

    FOR EACH current IN vertices DO
        IF IsInside(current) THEN
            IF NOT IsInside(previous) THEN
                // Entering the window: add the border crossing first
                add Intersection(previous, current) to clipped
            END IF
            // Inside -> Inside or Outside -> Inside: always keep current
            add current to clipped
        ELSE IF IsInside(previous) THEN
            // Leaving the window: add only the border crossing
            add Intersection(previous, current) to clipped
        END IF

        previous ← current
    END FOR

    RETURN clipped
END FUNCTION
```

### B2. Sutherland–Hodgman polygon clipping (all four walls)

```text
ALGORITHM ClipPolygon(polygon, xmin, ymin, xmax, ymax)
    IF length(polygon) < 3 THEN
        RETURN empty list
    END IF

    output ← polygon

    FOR EACH wall IN [LEFT (x >= xmin), BOTTOM (y >= ymin), RIGHT (x <= xmax), TOP (y <= ymax)] DO
        output ← ClipAgainstEdge(output, wall.IsInside, wall.Intersection)
    END FOR

    RETURN output
END ALGORITHM
```

### B3. Window-to-viewport mapping

```text
FUNCTION WindowToViewport(x, y, xw_min, yw_min, xw_max, yw_max, xv_min, yv_min, xv_max, yv_max)
    sx ← (xv_max - xv_min) / (xw_max - xw_min)
    sy ← (yv_max - yv_min) / (yw_max - yw_min)

    xv ← xv_min + (x - xw_min) * sx
    yv ← yv_min + (y - yw_min) * sy

    RETURN (xv, yv)
END FUNCTION
```

## Part C: Dual-viewport scene (`part2_sutherland_hodgman/interactive_viewports.py`)

```text
PROCEDURE DrawViewportScene(canvas, viewport, world_window)
    clipped_poly ← ClipPolygon(TRIANGLE, world_window)
    mapped_poly  ← WindowToViewport(each corner of clipped_poly, world_window, viewport)
    DrawFilledPolygon(canvas, mapped_poly, RED)

    clipped_line ← CohenSutherland(LINE, world_window)
    IF clipped_line ≠ NONE THEN
        p0, p1 ← WindowToViewport(both ends of clipped_line, world_window, viewport)
        DrawLine(canvas, p0, p1, BLUE)
    END IF

    FOR EACH point IN POINTS DO
        IF PointClip(point, world_window) ≠ NONE THEN
            px, py ← WindowToViewport(point, world_window, viewport)
            DrawFilledCircle(canvas, px, py, 3, GREEN)
        END IF
    END FOR
END PROCEDURE
```

## Signs used

| Sign | Meaning |
|---|---|
| `←` | Store the value on the right in the name on the left |
| `=` | Is equal to |
| `≠` | Is not equal to |
| `//` | A comment |
| `AND`, `OR` | Bitwise AND / OR on 4-bit region codes |
