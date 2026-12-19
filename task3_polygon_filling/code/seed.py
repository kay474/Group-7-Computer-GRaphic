from canvas_seed_fill import img, set_pixel, get_pixel, clear
from seed_fill import draw_outline

BLACK = (0, 0, 0)
BLUE = (0, 0, 255)

def save_seeds(seeds, left, right, y, empty):
    in_run = False
    for x in range(left, right + 1):
        if get_pixel(x, y) == empty:
            if not in_run:
                seeds.append((x, y))
            in_run = True
        else:
            in_run = False

def fill_from_seed(x, y, color):
    empty = get_pixel(x, y)
    if empty is None or empty == color:
        return

    seeds = [(x, y)]

    while len(seeds) > 0:
        x, y = seeds.pop()

        if get_pixel(x, y) != empty:
            continue

        left = x
        while get_pixel(left - 1, y) == empty:
            left = left - 1

        right = x
        while get_pixel(right + 1, y) == empty:
            right = right + 1

        for i in range(left, right + 1):
            set_pixel(i, y, color)

        save_seeds(seeds, left, right, y + 1, empty)
        save_seeds(seeds, left, right, y - 1, empty)

# picture 2: the star
clear()
star = [(200, 0), (320, 360), (20, 140), (380, 140), (80, 360)]
draw_outline(star, BLACK)

star_seeds = [(200, 180), (200, 80), (320, 160),
              (80, 160), (290, 300), (110, 300)]

for x, y in star_seeds:
    fill_from_seed(x, y, BLUE)

img.save("star_seed.png")
print("star done")