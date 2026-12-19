from PIL import Image

W, H = 400, 400
WHITE = (255, 255, 255)
img = Image.new("RGB", (W, H), WHITE)

pixels = []
for y in range(H):
    pixels.append([WHITE] * W)

def set_pixel(x, y, color):
    if 0 <= x < W and 0 <= y < H:
        pixels[y][x] = color
        img.putpixel((x, H - 1 - y), color)

def get_pixel(x, y,):
    if 0 <= x < W and 0 <= y < H:
        return pixels[y][x]
    return None

def clear():
    for y in range(H):
        for x in range(W):
            set_pixel(x, y, WHITE)