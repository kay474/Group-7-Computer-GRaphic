from PIL import Image

W, H = 400, 400
img = Image.new("RGB", (W, H), (255, 255, 255))

def set_pixel(x, y, color):
    if 0 <= x < W and 0 <= y < H:
        img.putpixel((x, H - 1 - y), color)

def clear():
    for y in range(H):
        for x in range(W):
            set_pixel(x, y, (255, 255, 255))


