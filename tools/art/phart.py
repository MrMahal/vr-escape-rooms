"""Painted things for the Pharaoh's Pyramid: the river frieze, a lapis ceiling, column bands, woven borders, the star wheel and sunrise over the desert."""
import os, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from musart import arr, save, noise, star, glyph, stone, worn, RED, BLUE, OCH, GRN, INK
from palart import grad, palm, shade
G = f"{os.environ['ASSETS']}/gen"; CRM, TEAL, SKY, GOLD = (236, 222, 184), (38, 132, 130), (92, 158, 186), (226, 176, 72)
def P_(x, y, s, f, *q): return [(x + f * a * s, y + b * s) for a, b in q]
def duck(D, x, y, s, f=1):
    """A duck taking off, wings up."""
    p = lambda *q: P_(x, y, s, f, *q); D.polygon(p((-.50, .06), (-.30, -.06), (.05, -.12), (.26, -.10), (.42, -.24), (.50, -.20), (.36, .02), (.12, .14), (-.22, .15)), fill=CRM); D.polygon(p((-.50, .06), (-.30, -.06), (-.18, .02), (-.24, .13)), fill=OCH)
    for k, (c, w) in enumerate(((BLUE, 1), (TEAL, .74), (CRM, .48))): D.polygon(p((.10, -.10), (-.02 - .10 * w, -.12 - .60 * w), (-.16 - .16 * w, -.10 - .50 * w), (-.20, -.05)), fill=c)
    D.ellipse([x + f * .50 * s - .085 * s, y - .30 * s, x + f * .50 * s + .085 * s, y - .13 * s], fill=GRN); D.polygon(p((.56, -.24), (.74, -.18), (.56, -.16)), fill=OCH); D.ellipse([x + f * .52 * s - 3, y - .235 * s - 3, x + f * .52 * s + 3, y - .235 * s + 3], fill=INK)
def fish(D, x, y, s, f=1, c=OCH):
    p = lambda *q: P_(x, y, s, f, *q); D.polygon(p((.5, 0), (.30, -.17), (0, -.23), (-.26, -.12), (-.5, -.24), (-.42, 0), (-.5, .24), (-.26, .12), (0, .23), (.30, .17)), fill=c); D.polygon(p((.08, -.22), (-.10, -.34), (-.18, -.17)), fill=RED); [D.arc([x + f * a * s - .09 * s, y - .13 * s, x + f * a * s + .09 * s, y + .13 * s], 90 if f > 0 else 270, 270 if f > 0 else 90, fill=INK, width=max(2, int(s * .02))) for a in (.12, -.02, -.16)]; D.ellipse([x + f * .33 * s - .03 * s, y - .06 * s, x + f * .33 * s + .03 * s, y], fill=INK)
def papyrus(D, x, y, h, lean=0, c=GRN):
    """A papyrus stem with its open fan on top; y is the foot."""
    tx, ty = x + lean * h, y - h; D.line([(x, y), (x + lean * h * .35, y - h * .55), (tx, ty)], fill=c, width=max(4, int(h * .026)), joint='curve'); w = h * .19
    for k in range(9): a = math.radians(-90 + (k - 4) * 15 + lean * 60); D.polygon([(tx - 4, ty + 6), (tx + 4, ty + 6), (tx + w * 1.25 * math.cos(a + .06), ty + w * 1.25 * math.sin(a + .06)), (tx + w * 1.25 * math.cos(a - .06), ty + w * 1.25 * math.sin(a - .06))], fill=shade(c, 1.12 if k % 2 else .86))
    D.pieslice([tx - w * .52, ty - w * .40, tx + w * .52, ty + w * .64], 200, 340, fill=OCH); D.polygon([(tx - w * .20, ty + w * .34), (tx + w * .20, ty + w * .34), (tx, ty - w * .10)], fill=RED)
def lotus(D, x, y, s, c=(120, 164, 206)):
    for a, r, q in ((-62, .92, .8), (62, .92, .8), (-34, 1, .92), (34, 1, .92), (0, 1.06, 1)): t = math.radians(a - 90); u = t + math.pi / 2; D.polygon([(x, y), (x + s * .5 * r * math.cos(t) + s * .13 * math.cos(u), y + s * .5 * r * math.sin(t) + s * .13 * math.sin(u)), (x + s * r * math.cos(t), y + s * r * math.sin(t)), (x + s * .5 * r * math.cos(t) - s * .13 * math.cos(u), y + s * .5 * r * math.sin(t) - s * .13 * math.sin(u))], fill=shade(c, q)); 
    D.pieslice([x - s * .34, y - s * .36, x + s * .34, y + s * .20], 10, 170, fill=GRN)
def hippo(D, x, y, s, f=1):
    """The blue hippo of the river, lotus flowers painted on its side. y is the ground."""
    c = (70, 150, 176); p = lambda *q: P_(x, y, s, f, *q)
    for a in (-.52, -.30, .22, .42): D.rounded_rectangle([x + f * a * s - .09 * s, y - .34 * s, x + f * a * s + .09 * s, y], int(.05 * s), fill=shade(c, .82))
    D.ellipse([x - .74 * s, y - .86 * s, x + .60 * s, y - .16 * s], fill=c); D.ellipse([x + f * .62 * s - .34 * s, y - .86 * s, x + f * .62 * s + .34 * s, y - .34 * s], fill=c); D.ellipse([x + f * .84 * s - .20 * s, y - .72 * s, x + f * .84 * s + .20 * s, y - .32 * s], fill=shade(c, 1.10)); [D.ellipse([x + f * a * s - .06 * s, y - .97 * s, x + f * a * s + .06 * s, y - .80 * s], fill=shade(c, .86)) for a in (.46, .62)]
    D.ellipse([x + f * .66 * s - .035 * s, y - .74 * s, x + f * .66 * s + .035 * s, y - .67 * s], fill=INK); D.ellipse([x + f * .94 * s - .025 * s, y - .62 * s, x + f * .94 * s + .025 * s, y - .56 * s], fill=INK); D.line(p((.70, -.44), (.86, -.40), (1.0, -.45)), fill=INK, width=max(2, int(s * .018))); lotus(D, x - f * .14 * s, y - .36 * s, .30 * s, (24, 60, 96)); lotus(D, x - f * .50 * s, y - .44 * s, .18 * s, (24, 60, 96)); lotus(D, x + f * .22 * s, y - .52 * s, .16 * s, (24, 60, 96))
def bands(D, W, y0, rows):
    y = y0
    for h, c in rows: D.rectangle([0, y, W, y + h], fill=c + (255,)); y += h
    return y
def nile(p, W=8192, H=1024):
    """The river wall: reeds, lotus, ducks and fish, and one or two hippos. Runs on without a join."""
    R = random.Random(5); im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); D = ImageDraw.Draw(im); T = bands(D, W, 0, ((18, INK), (26, RED), (22, CRM), (30, BLUE), (22, CRM), (10, INK)))
    for i in range(W // 64): D.rectangle([i * 64, 46, i * 64 + 30, 64], fill=RED + (255,)); D.polygon([(i * 64 + 8, 120), (i * 64 + 32, 98), (i * 64 + 56, 120)], fill=RED + (255,))
    wy = int(H * .70); D.rectangle([0, wy, W, H - 74], fill=SKY + (255,))
    for r in range(7):
        y = wy + 26 + r * 32; D.line([(x, y + (11 if (x // 32) % 2 else -11)) for x in range(-32, W + 33, 32)], fill=BLUE + (255,), width=6)
    for x0 in range(0, W, 1024):
        for k in range(15): x = x0 + 40 + k * 26 + R.uniform(-10, 10); papyrus(D, x, wy + 6, R.uniform(300, 500), R.uniform(-.10, .10), shade(GRN, R.uniform(.85, 1.25)))
        for k in range(5): x = x0 + 470 + k * 74 + R.uniform(-16, 16); s = R.uniform(54, 74); D.line([(x, wy + 20), (x + R.uniform(-8, 8), wy - 40 - s * .2)], fill=GRN + (255,), width=7); lotus(D, x, wy - 40, s, ((126, 170, 210), (226, 160, 170))[k % 2])
        q = (x0 // 1024) % 4; s = R.uniform(118, 140)
        if q == 1: hippo(D, x0 + 690, wy + 34, 210, 1)
        elif q == 3: hippo(D, x0 + 700, wy + 34, 190, -1)
        else: [duck(D, x0 + 480 + k * 190, 300 + (k % 2) * 110, s, 1 if q else -1) for k in range(3)]
        if q in (1, 3): [duck(D, x0 + 560 + k * 230, 270 + 60 * k, s * .86, 1 if q == 1 else -1) for k in range(2)]
        for k in range(3): fish(D, x0 + 210 + k * 330 + R.uniform(-40, 40), wy + 128 + 56 * (k % 2), 104, R.choice((-1, 1)), (OCH, (206, 120, 84), CRM)[k])
    bands(D, W, H - 74, ((10, INK), (24, CRM), (24, BLUE), (16, RED))); [D.rectangle([i * 48, H - 62, i * 48 + 22, H - 42], fill=OCH + (255,)) for i in range(W // 48 + 1)]
    save(worn(im, W, H, 41, (214, 184, 136), .955), p)
def lapis(p, N=2048):
    """Rows of small gold stars on deep blue. Tiles."""
    im = Image.new('RGB', (N, N), (16, 34, 92)); D = ImageDraw.Draw(im); n = 14; s = N / n
    for r in range(n):
        for c in range(n + 1): star(D, (c + (.5 if r % 2 else 0)) * s, (r + .5) * s, s * .25, (236, 190, 92))
    a = arr(im); k = noise(N, N, 9, 2) * .6 + noise(N, N, 46, 3) * .4; a *= (1 + (k - k.mean()) * .55)[:, :, None]; save(a, p)
def reedband(p, W=1024, H=2048):
    """Papyrus stems bound together, with coloured bands: for the round columns. Tiles sideways."""
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); D = ImageDraw.Draw(im); n = 12; s = W / n
    for i in range(n): x = i * s; D.rectangle([x, 0, x + s, H], fill=(70, 142, 120, 255)); D.rectangle([x + s * .34, 0, x + s * .58, H], fill=(112, 178, 146, 255)); D.rectangle([x, 0, x + s * .09, H], fill=(28, 74, 72, 255))
    def belt(y, rows): bands(D, W, y, rows)
    belt(0, ((20, INK), (44, OCH), (44, BLUE), (44, RED), (44, OCH), (14, INK))); belt(H - 330, ((14, INK), (44, OCH), (44, BLUE), (44, RED), (44, OCH), (140, CRM)))
    for i in range(16): x = i * W / 16; D.polygon([(x + 4, H), (x + 32, H - 132), (x + 60, H)], fill=(GRN if i % 2 else BLUE) + (255,))
    y = int(H * .40); belt(y, ((14, INK), (36, OCH), (330, CRM), (36, OCH), (14, INK)))
    for i in range(6): glyph(D, (1, 6, 0, 5, 9, 4)[i], i * W / 6 + 12, y + 118, 146)
    save(worn(im, W, H, 51, (210, 180, 134), .90), p)
def mat_(p, N=1024):
    """A woven-mat pattern of diamonds, the way Egyptian painters did a dado. Tiles."""
    im = Image.new('RGBA', (N, N), CRM + (255,)); D = ImageDraw.Draw(im); n = 6; s = N / n
    for r in range(-1, n + 1):
        for c in range(-1, n + 1):
            for q, (ox, oy) in enumerate(((0, 0), (.5, .5))): x, y = (c + .5 + ox) * s, (r + .5 + oy) * s; [D.polygon([(x, y - s * k), (x + s * k, y), (x, y + s * k), (x - s * k, y)], fill=col + (255,)) for k, col in ((.47, INK), (.43, (RED, TEAL)[q]), (.30, CRM), (.22, (BLUE, OCH)[q]), (.09, CRM))]
    save(worn(im, N, N, 61, (212, 182, 136), .92), p)
def wheel(p, N=2048):
    """The star wheel for the ceiling: gold figures in the night, a ring of signs and a ring of rays."""
    q = 1; W = N * q; c = W / 2; im = Image.new('RGB', (W, W), (12, 26, 74)); D = ImageDraw.Draw(im, 'RGBA'); R = random.Random(9); pol = lambda r, a: (c + r * W * math.cos(a), c + r * W * math.sin(a))
    for i in range(700): r, a = .5 * math.sqrt(R.random()), R.uniform(0, 6.28); x, y = pol(r, a); s = R.uniform(1, 3.4); D.ellipse([x - s, y - s, x + s, y + s], fill=(250, 226, 160, R.randint(90, 230)))
    for k in range(72): a = k * math.pi / 36; D.polygon([pol(.452, a - .034), pol(.452, a + .034), pol(.492, a)], fill=GOLD if k % 2 else (190, 74, 44))
    for r, w, col in ((.452, 10, GOLD), (.352, 8, GOLD), (.120, 10, GOLD), (.344, 3, GOLD)): D.ellipse([c - r * W, c - r * W, c + r * W, c + r * W], outline=col, width=w)
    for k in range(24):
        a = k * math.pi / 12; g = Image.new('RGBA', (170, 170), (0, 0, 0, 0)); gd = ImageDraw.Draw(g); glyph(gd, (0, 1, 5, 6, 9, 4, 7, 8)[k % 8], 15, 15, 140, GOLD); al = g.getchannel('A'); g = Image.new('RGBA', (170, 170), GOLD + (0,)); g.putalpha(al); g = g.rotate(-math.degrees(a) - 90, resample=Image.BICUBIC); x, y = pol(.402, a); im.paste(g, (int(x - 85), int(y - 85)), g)
    D = ImageDraw.Draw(im, 'RGBA'); F = [[(0, 0), (.3, .2), (.55, .1), (.8, .4), (.6, .7), (.3, .6), (.3, .2)], [(0, .5), (.3, .3), (.6, .45), (.9, .2), (.9, .6), (.6, .45)], [(.1, .8), (.3, .4), (.5, .1), (.7, .4), (.9, .8), (.5, .6), (.1, .8)], [(0, .2), (.35, .3), (.5, .7), (.8, .8), (.35, .3), (.7, .05)], [(.1, .1), (.1, .7), (.5, .9), (.8, .6), (.8, .1), (.5, .3), (.1, .1)], [(0, .6), (.25, .2), (.5, .6), (.75, .2), (1, .6)], [(.2, 0), (.5, .4), (.8, 0), (.5, .4), (.5, .9), (.2, .7), (.5, .9), (.8, .7)]]
    for k, f in enumerate(F):
        a = k * 2 * math.pi / 7; ox, oy = pol(.238, a); s = W * .125; Q = [(ox + (u - .5) * s * math.cos(a + 1.57) - (v - .5) * s * math.sin(a + 1.57), oy + (u - .5) * s * math.sin(a + 1.57) + (v - .5) * s * math.cos(a + 1.57)) for u, v in f]; D.line(Q, fill=(240, 206, 128, 210), width=5); [star(D, x, y, 17, (255, 232, 166)) for x, y in Q]
    for k in range(16): a = k * math.pi / 8; D.polygon([pol(.050, a - .15), pol(.050, a + .15), pol(.110, a)], fill=GOLD if k % 2 else (214, 96, 52))
    D.ellipse([c - .056 * W, c - .056 * W, c + .056 * W, c + .056 * W], fill=(240, 190, 84)); a = arr(im); n = noise(W, W, 9, 12) * .6 + noise(W, W, 50, 13) * .4; a *= (1 + (n - n.mean()) * .40)[:, :, None]; save(a, p)
def desert(path, W=8192, H=2048):
    """Sunrise from high up on a pyramid: the river, palm groves and three more pyramids. Horizon 56% down; the sun is in the middle, which is west in the game."""
    r = random.Random(23); y = int(H * .56); im = grad(W, H, ((0, (62, 104, 172)), (.20, (120, 150, 196)), (.36, (226, 176, 164)), (.47, (255, 190, 120)), (.56, (255, 226, 160)), (1, (255, 226, 160)))); lx, ly, lr = W * .5, y - H * .050, 80; a = np.asarray(im, np.float32).copy(); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); dd = np.hypot(xx - lx, (yy - ly) * 1.2)[..., None]
    n = sum(noise(W, H, c, 60 + c).astype(np.float32) * w for c, w in ((5, .3), (12, .28), (28, .22), (66, .20))); n = np.clip((n - .50) * 3.6, 0, 1) * np.clip((yy / y - .05) * 1.6, 0, 1) * np.clip((y - yy) / (H * .12), 0, 1); n = n[..., None]; lit = np.exp(-dd / 700); a = a * (1 - n * .60) + n * .60 * (np.array([214, 156, 160]) + lit * np.array([50, 60, 10])); a += np.array([255, 214, 140]) * (np.exp(-dd / 80) * .9 + np.exp(-dd / 620) * .42)
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); d.ellipse([lx - lr, ly - lr, lx + lr, ly + lr], fill=(255, 251, 226))
    for k, (c, h, f) in enumerate((((214, 160, 150), .040, 4), ((190, 130, 122), .026, 7))): d.polygon([(0, y + 6)] + [(x, y + 4 - H * h * (.5 + .3 * math.sin(x * 6.283 / W * f + k) + .2 * math.sin(x * 6.283 / W * f * 3 + 2 * k))) for x in range(0, W + 1, 16)] + [(W, y + 6)], fill=c)
    for px, s, c in ((.385, 300, (176, 116, 104)), (.440, 190, (196, 138, 122)), (.615, 370, (166, 106, 98)), (.905, 260, (190, 132, 118)), (.12, 340, (180, 122, 110))):
        x = W * px; t = y + 10; to = 1 if x < lx else -1; ap = (x + to * s * .10, t - s * .92); d.polygon([(x - s, t), ap, (x + s, t)], fill=c); d.polygon([(x + to * s * .42, t), ap, (x + to * s, t)], fill=shade(c, 1.30))
        for q in range(1, 16): z = q / 16; d.line([(x - s * (1 - z) + to * s * .10 * z, t - s * .92 * z), (x + s * (1 - z) + to * s * .10 * z, t - s * .92 * z)], fill=shade(c, .92), width=2)
    g = np.asarray(grad(W, H - y, ((0, (236, 184, 130)), (.10, (222, 168, 118)), (.45, (190, 134, 96)), (1, (138, 94, 74)))), np.float32).copy(); m = noise(W, H - y, 30, 77).astype(np.float32) * .5 + noise(W, H - y, 120, 78).astype(np.float32) * .5; g *= (1 + (m - m.mean()) * .28)[..., None]; im.paste(Image.fromarray(np.clip(g, 0, 255).astype(np.uint8)), (0, y)); d = ImageDraw.Draw(im)
    # fields and the river winding away towards the sun
    R0, R1 = [], []; F0, F1 = [], []
    for i in range(61):
        t = i / 60; q = t ** 1.6; z = y + 5 + (H - y) * q; cx = lx + W * .012 + W * .085 * math.sin(t * 5.2) * (.25 + 1.5 * q); w = 9 + 520 * q; R0.append((cx - w, z)); R1.append((cx + w * 1.1, z)); F0.append((cx - w * 2.3 - 60, z)); F1.append((cx + w * 2.2 + 70, z))
    d.polygon(F0 + F1[::-1], fill=(126, 134, 78)); fr = Image.new('RGB', (W, H)); 
    for i in range(0, 60, 2): d.line([F0[i], F1[i]], fill=(150, 152, 88), width=2 + i // 10)
    d.polygon(R0 + R1[::-1], fill=(214, 178, 170))
    for k in range(2600): t = r.random(); i = min(59, int(60 * t ** .7)); z = R0[i][1] + r.random() * (R0[i + 1][1] - R0[i][1]); x = r.uniform(R0[i][0], R1[i][0]); e = 3 + 46 * (i / 60) ** 1.5; w = math.exp(-((x - lx) / (120 + 7 * i)) ** 2); c = tuple(int(u + (v - u) * min(1, w + r.random() * .35)) for u, v in zip((170, 150, 172), (255, 236, 190))); d.line([(max(R0[i][0], x - e), z), (min(R1[i][0], x + e), z)], fill=c, width=1 + i // 16)
    for k in range(230):
        i = int(59 * r.random() ** .55); side = r.random() < .5; bx, z = (R0 if side else R1)[i]; far = (F0 if side else F1)[i][0]; x = bx + (far - bx) * r.uniform(.05, .95); h = 13 + 150 * (i / 60) ** 1.5; palm(d, x, z + 2, h * r.uniform(.8, 1.2), r, shade((84, 88, 56), .7 + .3 * (1 - i / 60))) if h > 24 else d.ellipse([x - h * .4, z - h * .8, x + h * .4, z], fill=(100, 104, 66))
    for i, s in ((14, .5), (26, 1.0), (37, 1.9)): x, z = (R0[i][0] * .4 + R1[i][0] * .6), R0[i][1]; k = 26 * s; d.polygon([(x - k, z), (x - k * 1.3, z - k * .34), (x - k * .8, z - k * .12), (x + k * .8, z - k * .12), (x + k * 1.3, z - k * .34), (x + k, z)], fill=(74, 44, 40)); d.line([(x, z), (x, z - k * 2.2)], fill=(74, 44, 40), width=max(2, int(2 * s))); d.polygon([(x + 2, z - k * 2.2), (x + k * 1.2, z - k * .8), (x + 2, z - k * .4)], fill=(250, 236, 206))
    im = im.filter(ImageFilter.GaussianBlur(.8)); a = np.asarray(im, np.float32); hz = np.exp(-np.abs(yy - y) / (H * .035))[..., None] * .42; a = a * (1 - hz) + hz * (np.array([250, 206, 160]) + np.exp(-dd / 900) * np.array([5, 40, 30])); save(a, path)
def make(force=False):
    for n, f in (('pha_nile.png', nile), ('pha_lapis.png', lapis), ('pha_reed.png', reedband), ('pha_mat.png', mat_), ('pha_wheel.png', wheel), ('pha_desert.jpg', desert)):
        if force or not os.path.exists(f'{G}/{n}'): f(f'{G}/{n}')
if __name__ == '__main__': make(True)
