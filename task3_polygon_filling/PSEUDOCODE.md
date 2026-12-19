# Task 3: Pseudocode

**Team members:** Mbungai Marie Josette (UBa23E0264), Achucho Noel Mokum (UBa23E0203)

## Part A: Scan-line polygon fill (`scan_fill.py`)

### A1. Main algorithm

```
ALGORITHM FillPolygon(corners, colour, rule, pattern)
    edges ← MakeEdges(corners)
    first_row ← smallest y of the corners
    last_row  ← largest y of the corners

    FOR row ← first_row TO last_row - 1 DO
        crossings ← FindCrossings(edges, row)
        parts ← FindInsideParts(crossings, rule)

        FOR EACH (start, stop) IN parts DO
            FOR x ← CEILING(start) TO FLOOR(stop) DO
                IF InPattern(x, row, pattern) THEN
                    SetPixel(x, row, colour)
                END IF
            END FOR
        END FOR
    END FOR
END ALGORITHM
```

### A2. Make the edge table

```
FUNCTION MakeEdges(corners)
    edges ← empty list

    FOR EACH corner (x0, y0) and the next corner (x1, y1) DO
        // after the last corner, the next one is the first corner

        IF y0 = y1 THEN
            skip this edge                  // horizontal edge
        END IF

        IF y0 > y1 THEN
            direction ← -1                  // the edge goes down
            swap (x0, y0) and (x1, y1)      // start from the lower end
        ELSE
            direction ← +1                  // the edge goes up
        END IF

        move ← (x1 - x0) / (y1 - y0)
        add (y0, y1, x0, move, direction) to edges
    END FOR

    RETURN edges
END FUNCTION
```

### A3. Find the crossings on one row

```
FUNCTION FindCrossings(edges, row)
    crossings ← empty list

    FOR EACH (y0, y1, x0, move, direction) IN edges DO
        IF y0 <= row AND row < y1 THEN      // the edge is active on this row
            x ← x0 + (row - y0) * move
            add (x, direction) to crossings
        END IF
    END FOR

    sort crossings by x, from left to right
    RETURN crossings
END FUNCTION
```

### A4. Decide which parts are inside

```
FUNCTION FindInsideParts(crossings, rule)
    parts ← empty list
    count ← 0
    winding ← 0

    FOR EACH crossing (x, direction) that has a next crossing DO
        next_x ← x of the next crossing
        count ← count + 1
        winding ← winding + direction

        IF rule = "even-odd" THEN
            inside ← (count is odd)
        ELSE                                // non-zero winding rule
            inside ← (winding ≠ 0)
        END IF

        IF inside THEN
            add (x, next_x) to parts
        END IF
    END FOR

    RETURN parts
END FUNCTION
```

### A5. Patterns

```
FUNCTION InPattern(x, y, pattern)
    IF pattern = "checkerboard" THEN
        RETURN (x DIV 4 + y DIV 4) is even
    ELSE IF pattern = "hatching" THEN
        RETURN (x + y) MOD 8 < 2
    ELSE
        RETURN true                         // solid colour
    END IF
END FUNCTION
```

## Part B: Span-based seed fill (`seed.py`)

The border is drawn first. Then the fill starts from one pixel inside it.

### B1. Main algorithm

```
ALGORITHM FillFromSeed(x, y, colour)
    empty ← GetPixel(x, y)                  // the colour to replace

    IF (x, y) is outside the image OR empty = colour THEN
        STOP
    END IF

    seeds ← list containing (x, y)

    WHILE seeds is not empty DO
        (x, y) ← remove the last seed from seeds

        IF GetPixel(x, y) ≠ empty THEN
            go to the next seed             // already filled
        END IF

        left ← x
        WHILE GetPixel(left - 1, y) = empty DO
            left ← left - 1
        END WHILE

        right ← x
        WHILE GetPixel(right + 1, y) = empty DO
            right ← right + 1
        END WHILE

        FOR i ← left TO right DO
            SetPixel(i, y, colour)
        END FOR

        SaveSeeds(seeds, left, right, y + 1, empty)     // row above
        SaveSeeds(seeds, left, right, y - 1, empty)     // row below
    END WHILE
END ALGORITHM
```

### B2. Save one seed for each empty run

```
PROCEDURE SaveSeeds(seeds, left, right, y, empty)
    in_run ← false

    FOR x ← left TO right DO
        IF GetPixel(x, y) = empty THEN
            IF NOT in_run THEN
                add (x, y) to seeds         // a new run begins
            END IF
            in_run ← true
        ELSE
            in_run ← false                  // the run has ended
        END IF
    END FOR
END PROCEDURE
```

## Part C: Drawing the border (`seed_fill.py`)

```
PROCEDURE DrawOutline(corners, colour)
    FOR EACH corner and the next corner DO
        // after the last corner, the next one is the first corner
        DrawLine(corner, next corner, colour)
    END FOR
END PROCEDURE

PROCEDURE DrawLine(x0, y0, x1, y1, colour)
    dx ← x1 - x0
    dy ← y1 - y0
    steps ← MAX(|dx|, |dy|)

    IF steps = 0 THEN
        SetPixel(x0, y0, colour)            // both ends are the same point
        STOP
    END IF

    FOR i ← 0 TO steps DO
        x ← x0 + i * dx / steps
        y ← y0 + i * dy / steps
        SetPixel(ROUND(x), ROUND(y), colour)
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
| `DIV` | Divide and remove the decimals |
| `MOD` | The remainder of a division |
| `FOR a TO b` | The last value, `b`, is included |
