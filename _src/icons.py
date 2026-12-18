from PIL import Image, ImageDraw
import math
# PNG-иконки из SVG-знака (рисуем арку с градиентом и крестом средствами PIL)
root = r"C:\Users\seyud\Projects\st-maron\assets\img"
def draw(size):
    S = size * 8
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    mask = Image.new("L", (S, S), 0)
    d = ImageDraw.Draw(mask)
    # viewBox 40x56 -> вписываем в квадрат с полями
    scale = S * 0.82 / 56
    w, h = 40 * scale, 56 * scale
    x0, y0 = (S - w) / 2, (S - h) / 2
    r = w / 2
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], radius=0, fill=0)
    d.pieslice([x0, y0, x0 + w, y0 + w], 180, 360, fill=255)
    d.rectangle([x0, y0 + r, x0 + w, y0 + h], fill=255)
    grad = Image.new("RGBA", (S, S))
    gd = ImageDraw.Draw(grad)
    top, mid, bot = (27, 42, 74), (79, 139, 199), (217, 164, 65)
    for y in range(S):
        t = (y - y0) / h
        if t < 0.52:
            k = max(0, t) / 0.52; c = tuple(int(top[i] + (mid[i] - top[i]) * k) for i in range(3))
        else:
            k = min(1, (t - 0.52) / 0.48); c = tuple(int(mid[i] + (bot[i] - mid[i]) * k) for i in range(3))
        gd.line([(0, y), (S, y)], fill=c + (255,))
    im.paste(grad, (0, 0), mask)
    d2 = ImageDraw.Draw(im)
    cw = 2.6 * scale
    d2.line([(x0 + w / 2, y0 + 9.5 * scale), (x0 + w / 2, y0 + 21.5 * scale)], fill=(245, 247, 249, 255), width=int(cw))
    d2.line([(x0 + 14 * scale, y0 + 14.5 * scale), (x0 + 26 * scale, y0 + 14.5 * scale)], fill=(245, 247, 249, 255), width=int(cw))
    bg = Image.new("RGBA", (S, S), (245, 247, 249, 255))
    bg.alpha_composite(im)
    return bg.resize((size, size), Image.LANCZOS)
for s in (32, 180, 192, 512):
    draw(s).save(rf"{root}\icon-{s}.png")
print("icons ok")
