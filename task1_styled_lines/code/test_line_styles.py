
from canvas import Canvas
from bresenham import draw_line

# Create a white canvas.
canvas = Canvas(500, 400, "white")

# 1. Solid line
draw_line(
    canvas, 30, 330, 450, 330,
    colour=(255, 0, 0),
    pattern="1",
    width=1
)

# 2. Dashed line
draw_line(
    canvas, 30, 270, 450, 270,
    colour=(0, 0, 255),
    pattern="11110000",
    width=1
)

# 3. Dotted line
draw_line(
    canvas, 30, 210, 450, 210,
    colour=(0, 150, 0),
    pattern="10001000",
    width=1
)

# 4. Thick line (5 pixels)
draw_line(
    canvas, 30, 130, 450, 130,
    colour=(0, 0, 0),
    pattern="1",
    width=5
)

# 5. Thick dashed line
draw_line(
    canvas, 30, 60, 450, 60,
    colour=(150, 0, 150),
    pattern="11110000",
    width=5
)

# Save the output.
canvas.save("../tests/line_styles_test.png")

print("Line styles test completed!")
print("Solid line: width 1")
print("Dashed line: pattern 11110000")
print("Dotted line: pattern 10001000")
print("Thick line: width 5")
print("Thick dashed line: width 5")
