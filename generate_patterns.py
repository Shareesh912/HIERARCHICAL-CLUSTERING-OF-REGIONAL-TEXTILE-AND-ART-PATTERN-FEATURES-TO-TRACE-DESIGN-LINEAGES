import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from pathlib import Path

def apply_weave(arr, strength=0.07):
    h, w, _ = arr.shape
    y, x = np.mgrid[0:h, 0:w]
    warp = np.sin(x * 1.5) * strength
    weft = np.cos(y * 1.5) * strength
    grain = np.random.normal(0, strength * 0.5, (h, w)).astype(np.float32)
    mask = np.clip(1.0 + warp + weft + grain, 0.8, 1.2)[:, :, np.newaxis]
    return np.clip(arr.astype(np.float32) * mask, 0, 255).astype(np.uint8)

def gen_ajrakh(size=256, seed=42):
    np.random.seed(seed)
    img = Image.new("RGB", (size, size), (22, 38, 76))
    draw = ImageDraw.Draw(img)
    tile = size // 4
    for r in range(4):
        for c in range(4):
            x, y = c * tile, r * tile
            draw.rectangle([x, y, x + tile, y + tile], fill=(142, 35, 35) if (r + c) % 2 == 0 else (22, 38, 76), outline=(26, 24, 23))
            cx, cy = x + tile // 2, y + tile // 2
            rad = tile // 2 - 4
            pts = []
            for i in range(16):
                ang = i * math.pi / 8
                r_cur = rad if i % 2 == 0 else rad * 0.45
                pts.append((cx + r_cur * math.cos(ang), cy + r_cur * math.sin(ang)))
            draw.polygon(pts, fill=(238, 232, 220), outline=(26, 24, 23))
            draw.circle((cx, cy), int(rad * 0.35), fill=(186, 110, 52), outline=(22, 38, 76))
    return Image.fromarray(apply_weave(np.array(img)))

def gen_bandhani(size=256, seed=42):
    np.random.seed(seed)
    img = Image.new("RGB", (size, size), (210, 32, 38))
    draw = ImageDraw.Draw(img)
    for cx, cy in [(size//2, size//2), (size//4, size//4), (3*size//4, size//4), (size//4, 3*size//4), (3*size//4, 3*size//4)]:
        for d in range(8, size // 4, 12):
            steps = max(6, int(d * 0.6))
            for s in range(steps):
                t = s / steps
                if t < 0.25: bx, by = cx + d * (t / 0.25), cy - d * (1 - t / 0.25)
                elif t < 0.5: bx, by = cx + d * (1 - (t-0.25)/0.25), cy + d * ((t-0.25)/0.25)
                elif t < 0.75: bx, by = cx - d * ((t-0.5)/0.25), cy + d * (1 - (t-0.5)/0.25)
                else: bx, by = cx - d * (1 - (t-0.75)/0.25), cy - d * ((t-0.75)/0.25)
                draw.ellipse([bx - 3, by - 3, bx + 3, by + 3], fill=(250, 248, 240))
                draw.ellipse([bx - 1.5, by - 1.5, bx + 1.5, by + 1.5], fill=(245, 195, 34))
    return Image.fromarray(apply_weave(np.array(img)))

def gen_kalamkari(size=256, seed=42):
    np.random.seed(seed)
    img = Image.new("RGB", (size, size), (242, 235, 215))
    draw = ImageDraw.Draw(img)
    cx, cy = size // 2, size // 2
    pts = []
    for i in range(80):
        th = i * 2 * math.pi / 80
        r = 55 * (1 - 0.6 * math.cos(th))
        pts.append((cx + r * math.sin(th) + 10 * math.sin(2 * th), cy - r * math.cos(th) - 20 * (th / (2 * math.pi)) ** 2 * 30))
    draw.polygon(pts, fill=(158, 54, 42), outline=(40, 34, 30), width=2)
    for a in range(0, 360, 60):
        rad = math.radians(a)
        fx, fy = cx + 80 * math.cos(rad), cy + 80 * math.sin(rad)
        draw.circle((fx, fy), 12, fill=(218, 165, 52), outline=(40, 34, 30), width=2)
        draw.line([(cx, cy), (fx, fy)], fill=(35, 58, 92), width=3)
    return Image.fromarray(apply_weave(np.array(img)))

def gen_madhubani(size=256, seed=42):
    np.random.seed(seed)
    img = Image.new("RGB", (size, size), (248, 240, 225))
    draw = ImageDraw.Draw(img)
    cx, cy = size // 2, size // 2
    draw.circle((cx, cy), 35, fill=(238, 185, 30), outline=(25, 25, 25), width=2)
    draw.circle((cx, cy), 31, outline=(25, 25, 25), width=1)
    for i in range(12):
        ang = i * 2 * math.pi / 12
        p1 = (cx + 35 * math.cos(ang - 0.2), cy + 35 * math.sin(ang - 0.2))
        p2 = (cx + 70 * math.cos(ang), cy + 70 * math.sin(ang))
        p3 = (cx + 35 * math.cos(ang + 0.2), cy + 35 * math.sin(ang + 0.2))
        draw.polygon([p1, p2, p3], fill=(195, 42, 45) if i % 2 == 0 else (48, 128, 70), outline=(25, 25, 25), width=2)
    for f in [(50, 50), (size-50, 50), (50, size-50), (size-50, size-50)]:
        draw.ellipse([f[0]-25, f[1]-12, f[0]+25, f[1]+12], fill=(238, 185, 30), outline=(25, 25, 25), width=2)
    return Image.fromarray(apply_weave(np.array(img)))

def gen_warli(size=256, seed=42):
    np.random.seed(seed)
    img = Image.new("RGB", (size, size), (125, 52, 38))
    draw = ImageDraw.Draw(img)
    c_white = (245, 245, 240)
    def person(x, y, h=24):
        w = h * 0.45
        draw.polygon([(x - w, y - h/2), (x + w, y - h/2), (x, y)], fill=c_white)
        draw.polygon([(x - w, y + h/2), (x + w, y + h/2), (x, y)], fill=c_white)
        draw.circle((x, y - h/2 - 4), 3, fill=c_white)
        draw.line([(x-w, y-h/2), (x-w*1.5, y), (x-w*1.8, y-h/4)], fill=c_white, width=2)
        draw.line([(x+w, y-h/2), (x+w*1.5, y), (x+w*1.8, y-h/4)], fill=c_white, width=2)
        draw.line([(x-w*0.8, y+h/2), (x-w*1.2, y+h/2+6)], fill=c_white, width=2)
        draw.line([(x+w*0.8, y+h/2), (x+w*1.2, y+h/2+6)], fill=c_white, width=2)
    cx, cy = size // 2, size // 2
    person(cx, cy, 30)
    for r in [50, 90]:
        n = int(r * 2 * math.pi / 22)
        for i in range(n):
            a = i * 2 * math.pi / n
            person(cx + r * math.cos(a), cy + r * math.sin(a), 20)
    return Image.fromarray(apply_weave(np.array(img)))

def gen_ikat(size=256, seed=42):
    np.random.seed(seed)
    img = Image.new("RGB", (size, size), (25, 45, 110))
    draw = ImageDraw.Draw(img)
    step_sz = size // 4
    for r in range(5):
        for c in range(5):
            px, py = c * step_sz, r * step_sz
            for radius, col in [(step_sz//2 - 2, (180, 22, 45)), (step_sz//3, (240, 185, 30)), (step_sz//6, (20, 110, 80))]:
                steps = 10
                dy = radius / steps
                for s in range(-steps, steps):
                    factor = 1.0 - abs(s) / steps
                    hw = radius * factor
                    y_cur = py + s * dy
                    feather = np.random.uniform(-2, 2)
                    draw.line([(px - hw + feather, y_cur), (px + hw + feather, y_cur)], fill=col, width=int(dy)+1)
    arr = np.array(Image.fromarray(np.array(img)).filter(ImageFilter.GaussianBlur(radius=0.6)))
    return Image.fromarray(apply_weave(arr))

def gen_phulkari(size=256, seed=42):
    np.random.seed(seed)
    img = Image.new("RGB", (size, size), (115, 40, 32))
    draw = ImageDraw.Draw(img)
    colors = [(248, 196, 28), (235, 85, 35), (195, 30, 95), (25, 130, 120), (245, 245, 235)]
    sz = 32
    for r in range(size // sz + 1):
        for c in range(size // sz + 1):
            lx, ly = c * sz, r * sz
            col = colors[(r * 2 + c) % len(colors)]
            draw.polygon([(lx + sz//2, ly), (lx + sz, ly + sz//2), (lx + sz//2, ly + sz), (lx, ly + sz//2)], fill=col, outline=(40, 20, 15))
            for d in range(4, sz, 4):
                draw.line([(lx + d//2, ly + sz//2 - d//2), (lx + sz//2 + d//2, ly + d//2)], fill=(255, 255, 255, 50), width=1)
    return Image.fromarray(apply_weave(np.array(img)))

generators = {
    "ajrakh_kutch.png": gen_ajrakh,
    "bandhani_rajasthan.png": gen_bandhani,
    "kalamkari_andhra.png": gen_kalamkari,
    "madhubani_bihar.png": gen_madhubani,
    "warli_maharashtra.png": gen_warli,
    "ikat_telangana.png": gen_ikat,
    "phulkari_punjab.png": gen_phulkari
}

dest_dirs = [
    Path(r"C:\Users\shari\OneDrive\Desktop\SIH26064_HTML\dataset\sample_patterns"),
    Path(r"C:\Users\shari\OneDrive\Desktop\SIH26064_HTML\static\images")
]

for d in dest_dirs:
    d.mkdir(parents=True, exist_ok=True)
    for fname, fn in generators.items():
        im = fn(size=256)
        im.save(d / fname)
        print(f"Saved {fname} to {d}")
