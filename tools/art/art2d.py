"""Flat artwork drawn with PIL: book spines, wallpaper, clock faces, skies."""
import os, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
A = os.environ['ASSETS']; F = os.environ['FONTS']; D = f'{A}/gen'
os.makedirs(D, exist_ok=True)
ROM = ['XII', 'I', 'II', 'III', 'IIII', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI']


def font(n, s, wght=None):
    f = ImageFont.truetype(f'{F}/{n}.ttf', s)
    if wght:
        try: f.set_variation_by_axes([wght])
        except Exception: pass
    return f


def noise(w, h, cells, seed=0):
    r = np.random.default_rng(seed); out = np.zeros((h, w), np.float32); amp = 1; tot = 0
    for c in cells:
        im = Image.fromarray((r.random((max(2, h * c // max(w, h)), max(2, w * c // max(w, h)))) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
        out += np.asarray(im, np.float32) / 255 * amp; tot += amp; amp *= .55
    return out / tot


def wear(im, amount=.25, seed=0, cells=(6, 20, 70, 200)):
    a = np.asarray(im.convert('RGB'), np.float32)
    n = noise(im.width, im.height, cells, seed)[..., None]
    return Image.fromarray(np.clip(a * (1 - amount + 2 * amount * n), 0, 255).astype(np.uint8))


def books(path=f'{D}/books.png', cols=16, rows=4):
    """64 spines (64x256 each) plus a bottom strip: cloth colours and page edges."""
    random.seed(7); W, H = cols * 64, rows * 240 + 64
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    pal = [(92, 24, 20), (28, 52, 40), (24, 34, 66), (84, 54, 26), (54, 30, 46), (40, 36, 32), (110, 70, 30), (20, 60, 62), (74, 20, 34), (62, 66, 40)]
    words = 'HOROLOGY PENDULA TIDES AUTOMATA OPTICS VIENNA STARS GEARS COMETS LETTERS ATLAS ESSAYS MUSIC ALMANAC POEMS VOYAGES METALS WINTER BIRDS LOGIC SPRINGS CHIMES MERIDIAN ECLIPSE'.split()
    for i in range(cols * rows):
        x, y = (i % cols) * 64, (i // cols) * 240; c = random.choice(pal); k = random.uniform(.75, 1.2); c = tuple(int(v * k) for v in c)
        d.rectangle((x, y, x + 63, y + 239), fill=c)
        for sx in range(64):                                  # rounded spine shading
            s = .62 + .5 * math.sin(math.pi * (sx + .5) / 64); 
            d.line((x + sx, y, x + sx, y + 239), fill=tuple(min(255, int(v * s)) for v in c))
        gold = random.choice([(196, 158, 84), (170, 134, 70), (205, 180, 120)])
        for by in random.choice([(14, 60, 180, 224), (20, 24, 210, 214), (12, 50, 54, 190, 194, 228), (30, 208)]):
            d.rectangle((x + 3, y + by, x + 60, y + by + 2), fill=gold)
        if random.random() < .35:
            d.rectangle((x + 4, y + 66, x + 59, y + 170), fill=tuple(int(v * .45) for v in c))
        t = Image.new('L', (150, 40)); td = ImageDraw.Draw(t); w = random.choice(words)
        s = 30
        while td.textlength(w, font=font('Cinzel', s, 700)) > 118: s -= 2
        td.text((75, 20), w, font=font('Cinzel', s, 700), fill=255, anchor='mm')
        t = t.rotate(-90, expand=True); im.paste(Image.new('RGB', t.size, gold), (x + 12, y + 44), t)
    y = rows * 240
    for i, c in enumerate(pal[:8]):
        d.rectangle((i * 64, y, i * 64 + 63, H), fill=c)
    d.rectangle((512, y, W, H), fill=(196, 178, 140))
    for lx in range(512, W, 2):
        v = random.randint(-26, 12); d.line((lx, y, lx, H), fill=(196 + v, 178 + v, 140 + v))
    wear(im, .22, 3).save(path); return path, W, H


def damask(path, base, ink, size=1024):
    """Victorian damask wallpaper, seamless."""
    s = size; m = Image.new('L', (s, s), 0); d = ImageDraw.Draw(m)
    def motif(cx, cy, k):
        def P(pts, f=255): d.polygon([(cx + x * k, cy + y * k) for x, y in pts], fill=f)
        def leaf(a, r0, r1, w, f=255):
            pts = []
            for t in np.linspace(0, 1, 18): pts.append((r0 + (r1 - r0) * t, w * math.sin(math.pi * t) ** .8 * (1 - .35 * t)))
            pts += [(x, -y) for x, y in reversed(pts)]
            P([(x * math.sin(a) + y * math.cos(a), -x * math.cos(a) + y * math.sin(a)) for x, y in pts], f)
        for a, r1, w in ((0, 190, 34), (.55, 150, 26), (-.55, 150, 26), (1.1, 120, 22), (-1.1, 120, 22), (math.pi, 170, 30), (math.pi - .5, 130, 22), (math.pi + .5, 130, 22), (1.75, 100, 18), (-1.75, 100, 18)):
            leaf(a, 24, r1, w); leaf(a, 40, r1 * .8, w * .35, 0)
        for r, f in ((26, 255), (17, 0), (9, 255)): d.ellipse((cx - r * k, cy - r * k, cx + r * k, cy + r * k), fill=f)
        for sg in (-1, 1):
            for j in range(26):
                t = j / 25; a = t * 4.2; r = 46 * (1 - t * .75)
                x = sg * (118 + r * math.cos(a)); y = 120 - r * math.sin(a); q = 7 * (1 - t * .5)
                d.ellipse((cx + (x - q) * k, cy + (y - q) * k, cx + (x + q) * k, cy + (y + q) * k), fill=255)
    for cx, cy in ((s / 4, s / 4), (3 * s / 4, 3 * s / 4)):
        for ox in (-s, 0, s):
            for oy in (-s, 0, s): motif(cx + ox, cy + oy, s / 1024 * 1.12)
    m = np.asarray(m.filter(ImageFilter.GaussianBlur(1)), np.float32)[..., None] / 255
    a = np.array(base, np.float32) * (1 - m) + np.array(ink, np.float32) * m
    r = np.random.default_rng(1); a *= 1 + r.normal(0, .035, (s, s, 1))
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(path); return path


def clockface(path, size=1024, bg=(236, 226, 200), ink=(36, 26, 20), ring=(150, 112, 52), hollow=False):
    im = Image.new('RGB', (size, size), bg); d = ImageDraw.Draw(im); c = size / 2
    for r, w, col in ((.495, .02, ring), (.455, .004, ink), (.425, .004, ink), (.27, .004, ink), (.255, .002, ink)):
        d.ellipse((c - r * size, c - r * size, c + r * size, c + r * size), outline=col, width=max(2, int(w * size)))
    for i in range(60):
        a = math.radians(i * 6); r0, r1 = (.425, .455)
        d.line([(c + size * r * math.sin(a), c - size * r * math.cos(a)) for r in (r0, r1)], fill=ink, width=int(size * (.012 if i % 5 == 0 else .003)))
    f = font('Cinzel', int(size * .098), 700)
    for i, n in enumerate(ROM):
        t = Image.new('L', (int(size * .24),) * 2); ImageDraw.Draw(t).text((t.width / 2, t.height / 2), n, font=f, fill=255, anchor='mm')
        t = t.rotate(-30 * i, Image.BICUBIC); a = math.radians(30 * i); r = .348 * size
        im.paste(Image.new('RGB', t.size, ink), (int(c + r * math.sin(a) - t.width / 2), int(c - r * math.cos(a) - t.height / 2)), t)
    wear(im, .12, 5).save(path); return path


def nightsky(path, w=2048, h=1024):
    """Moonlit snowy rooftops, used outside windows."""
    r = np.random.default_rng(4); y = np.linspace(0, 1, h)[:, None, None]
    a = np.array([10, 16, 40]) * (1 - y) + np.array([58, 78, 124]) * y; a = np.repeat(a, w, 1).astype(np.float32)
    for _ in range(900):
        x, yy = r.integers(w), int(h * .7 * r.random() ** 1.3); a[yy, x] += r.uniform(60, 230)
    cl = noise(w, h, (4, 9, 22, 60, 140), 9); cl = np.clip((cl - .5) * 3, 0, 1)[..., None]; a = a * (1 - cl * .55) + np.array([92, 108, 148]) * cl * .55
    mx, my = int(w * .60), int(h * .27); yy, xx = np.mgrid[0:h, 0:w]; dist = np.hypot(xx - mx, yy - my)[..., None]
    a += np.array([170, 185, 215]) * np.exp(-dist / 150) * .8
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    d.ellipse((mx - 58, my - 58, mx + 58, my + 58), fill=(250, 246, 226))
    for cx, cy, q in ((-18, -12, 13), (16, 10, 18), (-6, 26, 9), (24, -22, 8)): d.ellipse((mx + cx - q, my + cy - q, mx + cx + q, my + cy + q), fill=(226, 222, 204))
    random.seed(12)
    for layer, (base, col, snow) in enumerate(((.66, (44, 56, 90), (104, 122, 164)), (.76, (26, 34, 58), (128, 146, 188)), (.88, (12, 16, 30), (156, 172, 210)))):
        x = -40
        while x < w:
            bw = random.randint(70, 170); bh = int(h * (base - random.uniform(0, .1))); rf = random.randint(30, 80); 
            d.rectangle((x, bh, x + bw, h), fill=col); d.polygon([(x - 6, bh), (x + bw / 2, bh - rf), (x + bw + 6, bh)], fill=col)
            d.line([(x - 6, bh), (x + bw / 2, bh - rf), (x + bw + 6, bh)], fill=snow, width=5 + layer * 2)
            if random.random() < .5: d.rectangle((x + bw * .7, bh - rf, x + bw * .8, bh), fill=col)
            for wx in range(int(x + 14), int(x + bw - 14), 26):
                for wy in range(bh + 18, h, 40):
                    if random.random() < .22: d.rectangle((wx, wy, wx + 9, wy + 15), fill=(255, 196, 106))
            x += bw + random.randint(-10, 26)
        if layer == 1:
            for sx in (w * .27, w * .8): d.polygon([(sx - 26, h), (sx - 26, h * .56), (sx, h * .36), (sx + 26, h * .56), (sx + 26, h)], fill=col)
    im.filter(ImageFilter.GaussianBlur(.8)).save(path); return path
