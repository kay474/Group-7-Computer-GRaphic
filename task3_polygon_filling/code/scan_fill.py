import math
from canvas_scan_fill import img, set_pixel, clear



def make_edges(corners):
    edges = []
    n = len(corners)

    for i in range(n):
        x0, y0 = corners[i]
        x1, y1 = corners[(i + 1) % n]

        if y0 == y1:            # flat line: skip it
            continue

        if y0 > y1:  
            direction = -1           # make the first corner the lower one
            x0, y0, x1, y1 = x1, y1, x0, y0
        else:
            direction = 1
        move = (x1 - x0) / (y1 - y0)
        edges.append([y0, y1, x0, move, direction])

    return edges



def find_crossings(edges, row):
    crossings = []

    for edge in edges:
        y0, y1, x0, move, direction = edge     

        if y0 <= row < y1:                      # is this edge active?
            x = x0 + (row - y0) * move          # where is it on this row?
            crossings.append((x, direction))

    crossings.sort()                            # left to right
    return crossings



def find_inside_parts(crossings, rule):
    parts = []
    count = 0
    winding = 0

    for i in range(len(crossings) - 1):
        x, direction = crossings[i]
        next_x = crossings[i + 1][0]

        count = count + 1
        winding = winding + direction

        if rule == "evenodd":
            inside = count % 2 == 1
        else:
            inside = winding != 0

        if inside:
            parts.append((x, next_x))

    return parts

def in_pattern(x, y, pattern):
    if pattern == "checkerboard":
        return (x // 4 + y // 4) % 2 == 0
    elif pattern == "hatching":
        return (x + y) % 8 < 2
    else:
        return True

def fill_polygon(corners, color, rule,pattern):
    edges = make_edges(corners)

    for row in range(row_start, row_end):
        crossings = find_crossings(edges, row)
        parts = find_inside_parts(crossings, rule)

        for start, stop in parts:
            for x in range(math.ceil(start), math.floor(stop) + 1):
                if in_pattern(x, row, pattern):       
                    set_pixel(x, row, color)


corners = [(200, 0), (320, 360), (20, 140), (380, 140), (80, 360)]

ys = []
for x, y in corners:
    ys.append(y)
row_start = min(ys)
row_end = max(ys)

# picture 1: even-odd, the centre is empty

fill_polygon(corners, (0, 0, 255), "evenodd", pattern=None)
img.save("star_evenodd.png")


# picture 2: non-zero, the centre is filled
clear()
fill_polygon(corners, (0, 0, 255), "nonzero", pattern=None)
img.save("star_nonzero.png")


# picture 3: even-odd, the centre is empty and checkerboard pattern
clear()
fill_polygon(corners, (0, 0, 255), "evenodd","checkerboard")
img.save("star_evenodd_checkerboard.png")


# picture 4: non-zero, the centre is filled and checkerboard pattern
clear()
fill_polygon(corners, (0, 0, 255), "nonzero","checkerboard")
img.save("star_nonzero_checkerboard.png")


# picture 5: even-odd, the centre is empty and hatching pattern
clear()
fill_polygon(corners, (0, 0, 255), "evenodd", "hatching")
img.save("star_evenodd_hatching.png")


# picture 6: non-zero, the centre is filled and hatching pattern
clear()
fill_polygon(corners, (0, 0, 255), "nonzero", "hatching")
img.save("star_nonzero_hatching.png")



