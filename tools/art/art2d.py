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
        gh, gw = max(2, h * c // max(w, h)), max(2, w * c // max(w, h)); g = np.pad((r.random((gh, gw)) * 255).astype(np.uint8), 3, mode='wrap')  # wraps, so tiled pictures show no joins
        im = Image.fromarray(g).resize((w, h), Image.BICUBIC, box=(3, 3, 3 + gw, 3 + gh))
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
    pal = [(150, 20, 18), (28, 52, 40), (24, 34, 66), (84, 54, 26), (54, 30, 46), (40, 36, 32), (110, 70, 30), (20, 60, 62), (48, 44, 70), (62, 66, 40)]
    words = 'HOROLOGY PENDULA TIDES AUTOMATA OPTICS VIENNA STARS GEARS COMETS LETTERS ATLAS ESSAYS MUSIC ALMANAC POEMS VOYAGES METALS WINTER BIRDS LOGIC SPRINGS CHIMES MERIDIAN ECLIPSE'.split()
    for i in range(cols * rows):
        x, y = (i % cols) * 64, (i // cols) * 240; c = random.choice(pal[1:]); k = random.uniform(.75, 1.2); special = i == cols * rows - 1
        if special: c, k = (168, 20, 20), 1; c = tuple(int(v * k) for v in c)
        d.rectangle((x, y, x + 63, y + 239), fill=c)
        for sx in range(64):                                  # rounded spine shading
            s = .62 + .5 * math.sin(math.pi * (sx + .5) / 64); 
            d.line((x + sx, y, x + sx, y + 239), fill=tuple(min(255, int(v * s)) for v in c))
        gold = (232, 190, 92) if special else random.choice([(196, 158, 84), (170, 134, 70), (205, 180, 120)])
        for by in random.choice([(14, 60, 180, 224), (20, 24, 210, 214), (12, 50, 54, 190, 194, 228), (30, 208)]):
            d.rectangle((x + 3, y + by, x + 60, y + by + 2), fill=gold)
        if random.random() < .35 and not special:
            d.rectangle((x + 4, y + 66, x + 59, y + 170), fill=tuple(int(v * .45) for v in c))
        t = Image.new('L', (150, 40)); td = ImageDraw.Draw(t); w = 'VANE' if special else random.choice(words)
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
    """Victorian ogee wallpaper: a trellis of curved ribbon with a pomegranate in each cell. Seamless."""
    s = size; ss = 2; S = s * ss; m = Image.new('L', (S, S), 0); d = ImageDraw.Draw(m); q = S / 4
    def dot(x, y, r, f):
        for ox in (-S, 0, S):
            for oy in (-S, 0, S):
                if -r <= x + ox <= S + r and -r <= y + oy <= S + r: d.ellipse((x + ox - r, y + oy - r, x + ox + r, y + oy + r), fill=f)
    for r, f in ((17 * ss, 210), (11 * ss, 40), (4.5 * ss, 235)):
        for i in range(2600):
            y = S * i / 2600; c = q * .5 * (1 + math.cos(2 * math.pi * y / S)) ** 1 * .985
            for cx in (0, S / 2):
                for sg in (-1, 1): dot(cx + sg * c * 1.0, y, r, f)
    def poly(cx, cy, pts, f):
        for ox in (-S, 0, S):
            for oy in (-S, 0, S): d.polygon([(cx + ox + x * ss, cy + oy + y * ss) for x, y in pts], fill=f)
    def drop(cx, cy, w, h, f, y0=0): poly(cx, cy, [(w * math.sin(t) * (1 - .32 * math.cos(t)) , y0 - h * math.cos(t)) for t in np.linspace(0, 2 * math.pi, 60)], f)
    def petal(cx, cy, a, r0, r1, w, f, bend=0):
        L = []; R = []
        for t in np.linspace(0, 1, 26):
            r = r0 + (r1 - r0) * t; an = a + bend * t * t; ww = w * math.sin(math.pi * min(1, t * .94 + .06)) ** .7; x, y = r * math.sin(an), -r * math.cos(an); nx, ny = math.cos(an), math.sin(an); L.append((x + nx * ww, y + ny * ww)); R.append((x - nx * ww, y - ny * ww))
        poly(cx, cy, L + R[::-1], f)
    for cx, cy in ((0, S / 2), (S / 2, 0)):          # widest point of each cell
        for cx2, cy2 in ((cx, cy), (cx + S / 4, cy + S / 2 * 0 + 0)):
            pass
    for cx, cy in ((q, S / 2), (3 * q, S / 2), (0, 0), (2 * q, 0)):
        for sg in (-1, 1):
            petal(cx, cy + 40 * ss, sg * 2.35, 20, 150, 15, 225, -sg * 1.25); petal(cx, cy + 40 * ss, sg * 1.55, 40, 118, 12, 225, -sg * .9)
        drop(cx, cy, 62, 92, 230); drop(cx, cy, 50, 78, 30); drop(cx, cy, 40, 64, 215)
        for j in range(-3, 4):
            for i in range(-2, 3):
                x = i * 15 + (7.5 if j % 2 else 0); y = j * 15 + 6
                if (x / 34) ** 2 + (y / 52) ** 2 < 1: poly(cx, cy, [(x, y - 5), (x + 5, y), (x, y + 5), (x - 5, y)], 30)
        for a in (-.42, 0, .42): petal(cx, cy - 86 * ss, a, 0, 52 if a else 66, 9, 230, a * .8)
        poly(cx, cy, [(-4, 90), (4, 90), (3, 170), (-3, 170)], 225)
    m = m.resize((s, s), Image.LANCZOS); m = np.asarray(m, np.float32)[..., None] / 255
    a = np.array(base, np.float32) * (1 - m) + np.array(ink, np.float32) * m
    r = np.random.default_rng(1); a *= 1 + r.normal(0, .03, (s, s, 1)); a *= 1 + .02 * np.sin(np.arange(s) * 2 * math.pi / 8)[None, :, None]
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


def dawnsky(path, w=2048, h=1024):
    """Sunrise over the same rooftops, for the way out."""
    y = np.linspace(0, 1, h)[:, None]; stops = np.array([0, .30, .52, .66, .78, 1]); cols = np.array([(84, 122, 178), (150, 168, 196), (238, 190, 158), (255, 196, 122), (255, 222, 160), (255, 226, 176)], np.float32)
    a = np.stack([np.interp(y[:, 0], stops, cols[:, k]) for k in range(3)], 1)[:, None, :].repeat(w, 1).astype(np.float32)
    cl = noise(w, h, (3, 8, 20, 60), 13); cl = np.clip((cl - .5) * 3.2, 0, 1)[..., None]; a = a * (1 - cl * .5) + np.array([255, 176, 150]) * cl * .5
    mx, my = w // 2, int(h * .70); yy, xx = np.mgrid[0:h, 0:w]; dd = np.hypot(xx - mx, (yy - my) * 1.15)[..., None]; a += np.array([255, 220, 150]) * (np.exp(-dd / 60) * .9 + np.exp(-dd / 330) * .45)
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); random.seed(12)
    for layer, (base, col, lit) in enumerate(((.74, (176, 128, 128), (255, 214, 176)), (.82, (120, 84, 92), (255, 196, 150)), (.92, (66, 46, 56), (246, 176, 128)))):
        x = -40
        while x < w:
            bw = random.randint(70, 170); bh = int(h * (base - random.uniform(0, .07))); rf = random.randint(26, 66)
            d.rectangle((x, bh, x + bw, h), fill=col); d.polygon([(x - 6, bh), (x + bw / 2, bh - rf), (x + bw + 6, bh)], fill=col); d.line([(x - 6, bh), (x + bw / 2, bh - rf), (x + bw + 6, bh)], fill=lit, width=4 + layer)
            x += bw + random.randint(-10, 26)
    im.filter(ImageFilter.GaussianBlur(.8)).save(path); return path


def engraving(path, kind, w=1024, h=640):
    """Framed drawings for the walls: a gear train, an escapement, a night sky chart."""
    im = Image.new('RGB', (w, h), (226, 212, 180)); d = ImageDraw.Draw(im); ink = (44, 28, 16); r = np.random.default_rng(len(kind))
    def gear(cx, cy, R, n, sp=5):
        pts = []
        for i in range(n):
            for k, q in ((-.3, .9), (-.15, 1), (.15, 1), (.3, .9)): a = 2 * math.pi * (i + k) / n; pts.append((cx + R * q * math.cos(a), cy + R * q * math.sin(a)))
        d.polygon(pts, outline=ink, width=6)
        for q in (.76, .72, .2, .07): d.ellipse((cx - R * q, cy - R * q, cx + R * q, cy + R * q), outline=ink, width=4)
        for i in range(sp):
            a = 2 * math.pi * i / sp + .3
            for o in (-.05, .05): d.line((cx + R * .2 * math.cos(a + o * 3), cy + R * .2 * math.sin(a + o * 3), cx + R * .72 * math.cos(a + o), cy + R * .72 * math.sin(a + o)), fill=ink, width=4)
        for i in range(0, 360, 6):
            a = math.radians(i); d.line((cx + R * .77 * math.cos(a), cy + R * .77 * math.sin(a), cx + R * .84 * math.cos(a), cy + R * .84 * math.sin(a)), fill=(120, 96, 70), width=1)
    if kind == 'gears':
        gear(w * .32, h * .5, h * .33, 36); gear(w * .32 + h * .33 * 1.6, h * .36, h * .2, 22, 4); gear(w * .32 + h * .33 * 2.35, h * .62, h * .15, 16, 3)
    elif kind == 'balloon':
        cx, cy, R = w / 2, h * .36, min(w, h) * .29; d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=ink, width=4)
        for k in (.25, .55, .8): d.ellipse((cx - R * k, cy - R, cx + R * k, cy + R), outline=ink, width=2)
        for y in (-.45, 0, .45): q = math.sqrt(1 - y * y) * R; d.arc((cx - q, cy + y * R - 14, cx + q, cy + y * R + 14), 0, 180, fill=ink, width=2)
        for x in (-.7, -.35, 0, .35, .7): d.line((cx + x * R, cy + R * math.sqrt(1 - x * x), cx + x * R * .35, cy + R * 1.75), fill=ink, width=2)
        d.rectangle((cx - R * .3, cy + R * 1.75, cx + R * .3, cy + R * 2.1), outline=ink, width=4)
        for i in range(7): d.line((cx - R * .3 + i * R * .1, cy + R * 1.75, cx - R * .3 + i * R * .1, cy + R * 2.1), fill=ink, width=1)
    for i in range(260): x, y = r.uniform(0, w), r.uniform(0, h); d.point((x, y), fill=(150, 126, 92))
    d.rectangle((22, 22, w - 23, h - 23), outline=ink, width=3); d.rectangle((32, 32, w - 33, h - 33), outline=ink, width=1)
    wear(im, .22, 5, (5, 24, 120)).save(path); return path


def daysky(path, w=2048, h=2048):
    """Late afternoon sky seen straight up through a broken roof."""
    c = noise(w, h, (3, 7, 16, 40, 110), 31); cl = np.clip((c - .47) * 4.2, 0, 1)[..., None]; g = noise(w, h, (2, 4), 5)[..., None]
    a = np.array([84, 140, 196]) * (1 - g * .5) + np.array([160, 190, 206]) * g * .5; lit = np.clip((noise(w, h, (4, 9, 24), 77) - .3) * 1.8, 0, 1)[..., None]
    a = a * (1 - cl) + (np.array([255, 236, 204]) * lit + np.array([190, 178, 176]) * (1 - lit)) * cl
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(path); return path


def jungle(path, w=2048, h=1024, sunset=False):
    """Misty layers of palms and broad leaves, for what lies beyond the walls."""
    y = np.linspace(0, 1, h)[:, None]; top, mid, low = ((92, 84, 142), (255, 158, 92), (255, 214, 140)) if sunset else ((150, 190, 206), (206, 220, 196), (176, 196, 140)); s = np.array([0, .5, 1])
    a = np.stack([np.interp(y[:, 0], s, [c[k] for c in (top, mid, low)]) for k in range(3)], 1)[:, None, :].repeat(w, 1).astype(np.float32)
    n = noise(w, h, (4, 10, 26), 3)[..., None]; a = a * (.86 + .28 * n)
    if sunset:
        yy, xx = np.mgrid[0:h, 0:w]; dd = np.hypot(xx - w * .5, (yy - h * .40) * 1.0)[..., None]; a += np.array([255, 214, 140]) * (np.clip((54 - dd) / 4, 0, 1) * 1.1 + np.exp(-dd / 90) * .5 + np.exp(-dd / 330) * .45)
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); random.seed(44)
    def frond(d, x, y, L, ang, col, droop=.9):
        pts = []; px, py, t = x, y, ang
        for i in range(16): pts.append((px, py, t)); px += math.cos(t) * L / 16; py += math.sin(t) * L / 16; t += droop / 16 * (1 if math.cos(ang) > 0 else -1)
        d.line([(p[0], p[1]) for p in pts], fill=col, width=max(2, int(L / 90)))
        for i, (qx, qy, qt) in enumerate(pts[2:], 2):
            l = L * .30 * math.sin(math.pi * min(1, i / 15.5)) + 6
            for s in (-1, 1): b = qt + s * 1.05; tx, ty = qx + math.cos(b) * l, qy + math.sin(b) * l + l * .25; d.polygon([(qx, qy), (qx + math.cos(qt) * L * .035, qy + math.sin(qt) * L * .035), (tx, ty)], fill=col)
    layers = [((190, 206, 172), .50, 14, 200), ((150, 180, 126), .62, 11, 250), ((100, 140, 82), .76, 9, 300), ((54, 88, 46), .92, 7, 380)] if not sunset else [((226, 142, 104), .66, 12, 90), ((168, 92, 82), .74, 10, 130), ((98, 56, 66), .84, 8, 190), ((36, 25, 38), .97, 6, 260)]
    for k, (col, base, n, L) in enumerate(layers):
        d = ImageDraw.Draw(im)
        if sunset and k == 1:
            for q in range(7): bw = 250 - q * 32; yb = h * .74 - q * 27; d.rectangle((w * .74 - bw, yb - 27, w * .74 + bw, yb + 60), fill=col)
            d.rectangle((w * .74 - 40, h * .74 - 235, w * .74 + 40, h * .74 - 150), fill=col); d.polygon([(w * .74 - 26, h * .74 - 200), (w * .74 + 26, h * .74 - 200), (w * .74 + 74, h * .8), (w * .74 - 74, h * .8)], fill=(150, 82, 76))
        for i in range(60): x = random.uniform(-50, w + 50); r = random.uniform(40, 110) * (1 + k * .25); yy = h * base + random.uniform(10, 90); d.ellipse((x - r, yy - r * .7, x + r, yy + r * 1.6), fill=col)
        d.rectangle((0, min(h, h * base + 80), w, h), fill=col)
        for i in range(n):
            x = w * (i + random.random()) / n; yy = h * (base - random.uniform(.06, .22)); lean = random.uniform(-30, 30); d.line([(x + lean, h), (x, yy)], fill=col, width=7 + k * 4)
            for q in range(9): frond(d, x, yy, L * random.uniform(.7, 1.1), -math.pi * (q + .5) / 9 + random.uniform(-.1, .1), col, random.uniform(.9, 1.5))
        im = im.filter(ImageFilter.GaussianBlur(2.2 - k * .55))
        if k < 3: fog = Image.new('RGB', (w, h), (255, 196, 140) if sunset else (206, 218, 188)); im = Image.blend(im, fog, .13)
    im.save(path); return path


def banners(folder):
    """Four house banners: plain heraldic shapes, nothing that could be mistaken for a clue."""
    W, H = 512, 1040; gold = (206, 158, 66)
    for i, (a, b) in enumerate((((112, 22, 34), (70, 12, 24)), ((22, 48, 112), (12, 28, 72)), ((20, 84, 56), (10, 52, 36)), ((96, 66, 22), (60, 40, 14)))):
        im = Image.new('RGB', (W, H), a); d = ImageDraw.Draw(im)
        if i == 0: [d.polygon([(0, y + 200), (W / 2, y), (W, y + 200), (W, y + 300), (W / 2, y + 100), (0, y + 300)], fill=b) for y in range(-200, H, 220)]
        if i == 1: [d.rectangle([x, 0, x + 64, H], fill=b) for x in range(0, W, 128)]
        if i == 2: [d.polygon([(x, y), (x + 64, y + 90), (x, y + 180), (x - 64, y + 90)], fill=b) for x in range(0, W + 1, 128) for y in range(-20, H, 180)]
        if i == 3: [d.polygon([(k, 0), (k + 90, 0), (k + 90 - H, H), (k - H, H)], fill=b) for k in range(0, W + H, 180)]
        cx, cy = W / 2, H * .42; sh = [(cx - 130, cy - 150), (cx + 130, cy - 150), (cx + 130, cy + 20)] + [(cx + 130 * math.cos(t * math.pi / 20), cy + 20 + 170 * math.sin(t * math.pi / 20)) for t in range(21)] + [(cx - 130, cy - 150)]
        d.polygon(sh, fill=gold); s2 = [(cx + (x - cx) * .90, cy + (y - cy) * .90) for x, y in sh]; d.polygon(s2, fill=b)
        if i == 0: d.polygon([(cx - 117, cy + 60), (cx, cy - 60), (cx + 117, cy + 60), (cx + 100, cy + 110), (cx, cy + 0), (cx - 100, cy + 110)], fill=gold)
        if i == 1: d.rectangle([cx - 117, cy - 78, cx + 117, cy - 34], fill=gold); d.rectangle([cx - 116, cy + 14, cx + 116, cy + 58], fill=gold)
        if i == 2: [d.polygon([(cx + ox, cy + oy - 44), (cx + ox + 30, cy + oy), (cx + ox, cy + oy + 44), (cx + ox - 30, cy + oy)], fill=gold) for ox, oy in ((-52, -60), (52, -60), (0, 50))]
        if i == 3: [d.rectangle([cx - 117 + (k % 2) * 117, cy - 135 + (k // 2) * 110, cx + (k % 2) * 117, cy - 25 + (k // 2) * 110], fill=gold) for k in (0, 3)]
        d.rectangle([14, 14, W - 14, H - 60], outline=gold, width=12)
        for x in range(0, W, 16): d.rectangle([x, H - 46, x + 9, H], fill=gold); d.rectangle([x + 10, H - 46, x + 15, H], fill=tuple(int(v * .4) for v in gold))
        wear(im, .22, 40 + i).save(f'{folder}/banner{i}.png')
