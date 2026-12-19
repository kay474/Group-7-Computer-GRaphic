from canvas import Canvas

canvas = Canvas(500, 400)

canvas.set_pixel(50, 50, (255, 0, 0))
canvas.set_pixel(100, 100, (0, 0, 255))
canvas.set_pixel(200, 150, (0, 255, 0))

canvas.save("canvas_test.png")
canvas.display()

print("Canvas created successfully!")
