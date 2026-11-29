#!/usr/bin/env python3
"""Generates all ORIGINAL pixel-art textures of Crystalvoid (requires Pillow). Already run; PNGs are committed."""
import math, random, os
from PIL import Image

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "main", "resources", "assets", "crystalvoid", "textures")
for d in ("block", "item", "entity"):
    os.makedirs(os.path.join(ROOT, d), exist_ok=True)

def save(img, sub, name):
    img.save(os.path.join(ROOT, sub, name))

def noisy(palette, size=16, seed=1, weights=None):
    r = random.Random(seed)
    img = Image.new("RGBA", (size, size))
    px = img.load()
    for y in range(size):
        for x in range(size):
            px[x, y] = r.choices(palette, weights=weights)[0] + (255,)
    return img

STONE = [(42, 33, 74), (50, 40, 88), (36, 28, 64), (58, 46, 100)]
SOIL = [(66, 44, 92), (78, 54, 108), (56, 38, 80), (90, 62, 120)]
GRASS = [(58, 120, 214), (72, 140, 230), (96, 90, 220), (44, 100, 190)]

def stone(seed=11):
    img = noisy(STONE, seed=seed, weights=[4, 3, 3, 2])
    px = img.load(); r = random.Random(seed + 1)
    for _ in range(4):  # lighter cracks
        x, y = r.randrange(16), r.randrange(16)
        for _ in range(r.randrange(3, 6)):
            px[x % 16, y % 16] = (84, 68, 134, 255)
            x += r.choice((-1, 0, 1, 1)); y += r.choice((0, 1))
    return img

def soil():
    img = noisy(SOIL, seed=21, weights=[4, 3, 3, 2])
    px = img.load(); r = random.Random(22)
    for _ in range(14):
        px[r.randrange(16), r.randrange(16)] = (40, 28, 60, 255)
    for _ in range(8):
        px[r.randrange(16), r.randrange(16)] = (132, 92, 172, 255)
    return img

def grass_top():
    img = noisy(GRASS, seed=31, weights=[4, 3, 2, 3])
    px = img.load(); r = random.Random(32)
    for _ in range(10):
        px[r.randrange(16), r.randrange(16)] = (170, 240, 255, 255)
    return img

def grass_side():
    img = soil(); px = img.load(); r = random.Random(41)
    top = grass_top().load()
    for x in range(16):
        depth = 3 + r.choice((0, 1, 2))
        for y in range(depth):
            px[x, y] = top[x, y]
    return img

def ore():
    img = stone(seed=51); px = img.load()
    dark, mid, light, hi = (80, 20, 150, 255), (130, 50, 220, 255), (190, 110, 255, 255), (240, 215, 255, 255)
    for cx, cy in ((4, 4), (11, 3), (7, 9), (12, 12), (3, 12)):
        for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
            px[(cx + dx) % 16, (cy + dy) % 16] = mid
        px[cx % 16, cy % 16] = light
        px[(cx - 1) % 16, (cy - 1) % 16] = hi
        px[(cx + 1) % 16, (cy + 1) % 16] = dark
        px[cx % 16, (cy + 2) % 16] = dark
    return img

def log_side():
    img = Image.new("RGBA", (16, 16)); px = img.load(); r = random.Random(61)
    cols = [(45, 42, 110), (59, 53, 144), (30, 27, 82), (70, 62, 170)]
    col_c = [r.choice(cols) for _ in range(16)]
    for x in range(16):
        for y in range(16):
            c = col_c[x] if r.random() < 0.75 else r.choice(cols)
            px[x, y] = c + (255,)
    for x in (0, 5, 10):
        for y in range(16):
            px[x, y] = (24, 20, 66, 255)
    return img

def log_top():
    img = Image.new("RGBA", (16, 16)); px = img.load()
    for y in range(16):
        for x in range(16):
            d = max(abs(x - 7.5), abs(y - 7.5))
            if d > 6.5: c = (45, 42, 110)
            elif int(d) % 2 == 0: c = (110, 120, 220)
            else: c = (86, 92, 190)
            if d < 1.5: c = (150, 170, 255)
            px[x, y] = c + (255,)
    return img

def planks():
    img = Image.new("RGBA", (16, 16)); px = img.load(); r = random.Random(71)
    cols = [(88, 100, 200), (96, 110, 215), (80, 90, 188)]
    for y in range(16):
        for x in range(16):
            px[x, y] = r.choice(cols) + (255,)
    for y in (3, 7, 11, 15):
        for x in range(16):
            px[x, y] = (46, 52, 120, 255)
    for y, x in ((1, 3), (5, 12), (9, 5), (13, 10)):
        px[x, y] = (150, 170, 255, 255)
    return img

def leaves():
    img = Image.new("RGBA", (16, 16)); px = img.load(); r = random.Random(81)
    cols = [(106, 79, 211), (140, 107, 255), (74, 59, 176), (55, 70, 200)]
    for y in range(16):
        for x in range(16):
            if r.random() < 0.82:
                px[x, y] = r.choice(cols) + (255,)
            else:
                px[x, y] = (0, 0, 0, 0)
    for _ in range(6):
        px[r.randrange(16), r.randrange(16)] = (90, 230, 255, 255)
    return img

def sapling():
    img = Image.new("RGBA", (16, 16), (0, 0, 0, 0)); px = img.load(); r = random.Random(91)
    for y in range(9, 16):
        px[7, y] = (80, 56, 140, 255); px[8, y] = (100, 72, 170, 255)
    cols = [(106, 79, 211), (140, 107, 255), (74, 59, 176), (90, 200, 255)]
    for y in range(2, 11):
        for x in range(3, 13):
            if (x - 7.5) ** 2 / 20 + (y - 6) ** 2 / 14 < 1 and r.random() < 0.9:
                px[x, y] = r.choice(cols) + (255,)
    return img

def frame():
    img = noisy([(30, 24, 60), (36, 28, 72), (26, 20, 52)], seed=101); px = img.load()
    for i in range(16):
        for p in ((i, 0), (i, 15), (0, i), (15, i)):
            px[p] = (110, 70, 200, 255)
        for p in ((i, 1), (i, 14), (1, i), (14, i)):
            px[p] = (60, 40, 120, 255)
    for y in range(5, 11):
        for x in range(5, 11):
            px[x, y] = (150, 80, 235, 255)
    for y in range(6, 10):
        for x in range(6, 10):
            px[x, y] = (200, 130, 255, 255)
    px[6, 6] = (250, 230, 255, 255); px[7, 6] = (240, 215, 255, 255)
    for p in ((3, 3), (12, 3), (3, 12), (12, 12)):
        px[p] = (190, 120, 255, 255)
    return img

def crystal_item():
    img = Image.new("RGBA", (16, 16), (0, 0, 0, 0)); px = img.load()
    spans = {1: (7, 8), 2: (6, 9), 3: (5, 10), 4: (5, 10), 5: (5, 10), 6: (5, 10), 7: (5, 10),
             8: (5, 10), 9: (6, 9), 10: (6, 9), 11: (7, 8), 12: (7, 8), 13: (7, 8)}
    for y, (x0, x1) in spans.items():
        for x in range(x0, x1 + 1):
            t = (x - x0) / max(1, x1 - x0)
            px[x, y] = (150, 70, 230, 255) if t < 0.34 else ((200, 130, 255, 255) if t < 0.67 else (110, 50, 190, 255))
    for p in ((7, 2), (6, 3), (6, 4), (7, 3)):
        px[p] = (245, 225, 255, 255)
    for p in ((3, 10), (3, 11), (12, 9), (12, 10), (13, 10)):  # small shards
        px[p] = (170, 90, 240, 255)
    out = img.copy(); opx = out.load()
    for y in range(16):
        for x in range(16):
            if px[x, y][3] == 0:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < 16 and 0 <= ny < 16 and px[nx, ny][3] == 255:
                        opx[x, y] = (55, 18, 115, 255); break
    return out

def portal():
    n = 32
    img = Image.new("RGBA", (16, 16 * n)); px = img.load()
    for t in range(n):
        for y in range(16):
            for x in range(16):
                a = 2 * math.pi * t / n
                v = (math.sin(2 * math.pi * x / 16 + a) + math.sin(2 * math.pi * y / 16 - a)
                     + math.sin(2 * math.pi * (x + y) / 16 + 2 * a)) / 3.0
                k = (v + 1) / 2
                r_ = int(70 + 130 * k); g_ = int(40 + 90 * k * k); b_ = int(190 + 65 * k)
                px[x, t * 16 + y] = (r_, g_, min(255, b_), 190)
    return img

def silverfish():
    img = Image.new("RGBA", (64, 32), (0, 0, 0, 0)); px = img.load(); r = random.Random(121)
    cols = [(120, 70, 190), (140, 90, 210), (100, 55, 170), (156, 104, 224)]
    for y in range(32):
        for x in range(64):
            c = r.choice(cols)
            if x % 5 == 0: c = (78, 40, 138)
            if y % 8 == 7: c = (70, 36, 124)
            px[x, y] = c + (255,)
    return img

if __name__ == "__main__":
    save(stone(), "block", "void_stone.png")
    save(soil(), "block", "void_soil.png")
    save(grass_top(), "block", "void_grass_top.png")
    save(grass_side(), "block", "void_grass_side.png")
    save(ore(), "block", "void_crystal_ore.png")
    save(log_side(), "block", "void_log.png")
    save(log_top(), "block", "void_log_top.png")
    save(planks(), "block", "void_planks.png")
    save(leaves(), "block", "void_leaves.png")
    save(sapling(), "block", "void_sapling.png")
    save(frame(), "block", "void_crystal_frame.png")
    save(portal(), "block", "void_portal.png")
    save(crystal_item(), "item", "void_crystal.png")
    save(silverfish(), "entity", "purple_silverfish.png")
    icon = crystal_item().resize((128, 128), Image.NEAREST)
    bg = Image.new("RGBA", (128, 128), (28, 20, 60, 255)); bg.alpha_composite(icon)
    bg.save(os.path.join(ROOT, "..", "icon.png"))
    print("textures generated")
