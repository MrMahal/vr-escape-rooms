"""Painted things for the Maharaja's Palace: flower walls, a peacock gate, a painted ceiling, the garden and the lake at night."""
import os, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from art2d import wear, noise
G = os.environ['ASSETS'] + '/gen'
def pol(cx, cy, r, a): return (cx + r * math.cos(a), cy + r * math.sin(a))
def petal(cx, cy, r0, r1, a, w, n=12):
    """A pointed petal lying along angle a."""
    P = []; ca, sa = math.cos(a), math.sin(a)
    for i in range(n + 1): t = i / n; b = w * math.sin(math.pi * t ** .75); P.append((r0 + (r1 - r0) * t, b))
    P += [(x, -y) for x, y in P[::-1]]; return [(cx + x * ca - y * sa, cy + x * sa + y * ca) for x, y in P]
def shade(c, k): return tuple(max(0, min(255, int(v * k))) for v in c)
def flower(d, x, y, s, a, col, leaf, gold):
    """A Mughal flower: stem, paired leaves, a bloom and two buds."""
    ca, sa = math.cos(a), math.sin(a); T = lambda u, v: (x + (u * ca - v * sa) * s, y + (u * sa + v * ca) * s); d.line([T(0, .55), T(.02, .2), T(0, -.12)], fill=leaf, width=max(2, int(s * .022)))
    for q in (-1, 1):
        d.line([T(0, .30), T(q * .16, .10), T(q * .23, -.04)], fill=leaf, width=max(2, int(s * .018)))
        for v, l in ((.44, .26), (.28, .20)): p0 = T(0, v); an = a + math.pi / 2 - q * (math.pi - .75); d.polygon(petal(*p0, 0, l * s, an, l * s * .20), fill=leaf)
        c = T(q * .23, -.07)
        for k in (-.5, 0, .5): d.polygon(petal(*c, 0, .105 * s, a - math.pi / 2 + k, .026 * s), fill=col)
    c = T(0, -.20)
    for k in range(8): d.polygon(petal(*c, .02 * s, .19 * s, a + k * math.pi / 4, .062 * s), fill=shade(col, .82 if k % 2 else 1))
    d.ellipse([c[0] - .045 * s, c[1] - .045 * s, c[0] + .045 * s, c[1] + .045 * s], fill=gold)
def buta(path, base, col, leaf, gold, size=1024, n=4, vein=.35):
    """Rows of small flowers, offset like block-printed cloth. Tiles."""
    q = 2; W = size * q; im = Image.new('RGB', (W, W), base); d = ImageDraw.Draw(im); s = W / n
    for r in range(-1, n + 1):
        for c in range(-1, n + 1): x = (c + .5 + (r % 2) * .5) * s; y = (r + .5) * s; flower(d, x, y, s * .72, 0, col, leaf, gold); [d.ellipse([a - s * .02, b - s * .02, a + s * .02, b + s * .02], fill=gold) for a, b in ((x + s * .5, y - s * .06), )]
    im = im.resize((size, size), Image.LANCZOS); wear(im, vein * .6, 5).save(path)
def ceiling(path, size=2048):
    """Teal and gold, one great lotus in the middle and a border of flowers."""
    W = size; im = Image.new('RGB', (W, W), (14, 62, 70)); d = ImageDraw.Draw(im); gold = (208, 158, 66); c = W / 2; cream = (232, 214, 176); red = (150, 34, 40)
    for r in range(-10, 11):
        for k in range(-10, 11):
            x, y = c + k * W / 14 + (r % 2) * W / 28, c + r * W / 14
            if math.hypot(x - c, y - c) > W * .37 and max(abs(x - c), abs(y - c)) < W * .425:
                for j in range(6): d.polygon(petal(x, y, 4, W * .024, j * math.pi / 3, W * .0060), fill=gold if j % 2 else cream)
                d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=red)
    for r, col in ((.365, gold), (.357, red), (.335, gold), (.329, (10, 44, 52))): d.ellipse([c - W * r, c - W * r, c + W * r, c + W * r], fill=col)
    for ring, (r0, r1, n, w, a, b) in enumerate(((.23, .322, 32, .013, gold, cream), (.15, .245, 24, .017, red, gold), (.075, .165, 16, .017, cream, (40, 116, 120)), (.0, .088, 12, .017, gold, red))):
        for j in range(n): d.polygon(petal(c, c, r0 * W, r1 * W, (j + ring % 2 * .5) * 2 * math.pi / n, w * W), fill=a); d.polygon(petal(c, c, (r0 + .012) * W, (r1 - .018) * W, (j + ring % 2 * .5) * 2 * math.pi / n, w * W * .55), fill=b)
    d.ellipse([c - .026 * W] * 2 + [c + .026 * W] * 2, fill=gold); m = W * .008
    for o, w, col in ((.0, .062, (118, 26, 34)), (.008, .006, gold), (.050, .006, gold)): d.rectangle([W * o, W * o, W - W * o - 1, W - W * o - 1], outline=col, width=int(W * w))
    for k in range(24):
        for (x, y) in ((k, 0), (k, 1), (0, k), (1, k)):
            u, v = ((x + .5) / 24 * W, (.034 if y == 0 else .966) * W) if (y in (0, 1) and (x, y) != (0, k)) else (0, 0)
            if u:
                for j in range(8): d.polygon(petal(u, v, 2, W * .0125, j * math.pi / 4, W * .0032), fill=cream)
                for j in range(8): d.polygon(petal(v, u, 2, W * .0125, j * math.pi / 4, W * .0032), fill=cream)
    wear(im, .22, 7).save(path)
def peacock(path, W=1200, H=2380):
    """The gate: a peacock with his fan up, on deep blue."""
    im = Image.new('RGB', (W, H), (16, 34, 78)); d = ImageDraw.Draw(im); gold = (214, 164, 70); cx, cy = W / 2, H * .60
    for r in range(0, 30):
        for k in range(0, 9): x = (k + (r % 2) * .5) * W / 8; y = r * W / 12; [d.polygon(petal(x, y, 3, 26, j * math.pi / 2, 7), fill=(34, 60, 112)) for j in range(4)]
    for ring, (R, n, w) in enumerate(((1000, 17, 84), (850, 15, 80), (700, 13, 74), (550, 11, 68), (400, 9, 58))):
        for k in range(n):
            a = -math.pi / 2 + (k - (n - 1) / 2) * (2.55 / (n - 1)); d.polygon(petal(cx, cy, 60, R * .56, a, w * .34), fill=shade((22, 104, 74), .8 + .10 * ring)); d.line([pol(cx, cy, 60, a), pol(cx, cy, R * .50, a)], fill=gold, width=4); x, y = pol(cx, cy, R * .52, a)
            for s, c in ((1, (196, 150, 58)), (.80, (28, 128, 92)), (.60, (204, 140, 40)), (.44, (20, 110, 170)), (.24, (18, 20, 74))): e = w * s * .72; x2, y2 = pol(x, y, (1 - s) * 12, a); d.ellipse([x2 - e, y2 - e, x2 + e, y2 + e], fill=c)
    body = (18, 84, 168); d.polygon([(cx - 92, cy + 190), (cx - 104, cy + 60), (cx - 52, cy - 60), (cx - 34, cy - 190), (cx + 34, cy - 190), (cx + 52, cy - 60), (cx + 104, cy + 60), (cx + 92, cy + 190), (cx, cy + 260)], fill=body); d.ellipse([cx - 104, cy + 0, cx + 104, cy + 250], fill=body); d.ellipse([cx - 50, cy - 268, cx + 50, cy - 160], fill=body)
    for r in range(9):
        for k in range(-3, 4):
            x, y = cx + (k + (r % 2) * .5) * 28, cy + 10 + r * 25
            if ((x - cx) / 92) ** 2 + ((y - cy - 125) / 112) ** 2 < 1: d.arc([x - 15, y - 14, x + 15, y + 14], 20, 160, fill=(80, 170, 220), width=4)
    d.polygon([(cx - 14, cy - 196), (cx + 14, cy - 196), (cx, cy - 158)], fill=gold)
    for q in (-1, 1): d.ellipse([cx + q * 22 - 13, cy - 232, cx + q * 22 + 13, cy - 208], fill=(240, 232, 214)); d.ellipse([cx + q * 22 - 6, cy - 226, cx + q * 22 + 6, cy - 213], fill=(10, 10, 20)); d.line([(cx + q * 26, cy + 248), (cx + q * 34, cy + 330)], fill=gold, width=9); [d.line([(cx + q * 34, cy + 330), (cx + q * 34 + z, cy + 350)], fill=gold, width=8) for z in (-26, 0, 26)]
    for k in range(-2, 3): x, y = pol(cx, cy - 262, 82, -math.pi / 2 + k * .25); d.line([(cx, cy - 262), (x, y)], fill=gold, width=5); d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=(28, 128, 92), outline=gold, width=4)
    y0 = int(cy + 352); d.rectangle([0, y0, W, H], fill=(24, 74, 58)); d.rectangle([0, y0, W, y0 + 12], fill=gold)
    for k in range(5): flower(d, W * (.1 + .2 * k), y0 + 210, 300, 0, ((196, 60, 62), (226, 178, 90))[k % 2], (64, 130, 82), gold)
    for o, w, c in ((0, 44, (112, 24, 32)), (12, 7, gold), (36, 8, gold)): d.rectangle([o, o, W - o - 1, H - o - 1], outline=c, width=w)
    d.rectangle([W / 2 - 5, 0, W / 2 + 5, H], fill=(8, 14, 34)); wear(im, .22, 11).save(path)
def stars(d, W, H, n, r, top=1.0):
    for _ in range(n): x, y = r.uniform(0, W), r.uniform(0, H * top); s = r.choice((1, 1, 1.4, 2)); c = r.randint(120, 255); d.ellipse([x - s, y - s, x + s, y + s], fill=(c, c, min(255, c + 10)))
def grad(W, H, stops):
    ys = np.linspace(0, 1, H)[:, None]; t = [s[0] for s in stops]; a = np.concatenate([np.interp(ys, t, [s[1][k] for s in stops]) for k in range(3)], 1); a = a[:, None, :] + np.random.default_rng(1).normal(0, 1.3, (H, W, 1)); return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
def dome(d, x, y, s, col, lit=None, tall=1.0):
    """An onion dome on its drum."""
    P = []
    for i in range(33): t = i / 32; a = math.pi * t; w = math.sin(a) ** .62 * (1.0 if t > .5 else 1.0); P.append((x + math.cos(a) * s * (1 + .10 * math.sin(a)), y - s * tall * (1.10 * math.sin(a) + .42 * max(0, 1 - abs(math.cos(a)) * 1.8) ** 2)))
    d.polygon(P, fill=col); d.rectangle([x - s * .92, y, x + s * .92, y + s * .30], fill=col); d.line([(x, y - s * tall * 1.5), (x, y - s * tall * 1.95)], fill=col, width=max(2, int(s * .06))); d.ellipse([x - s * .07, y - s * tall * 1.80, x + s * .07, y - s * tall * 1.66], fill=col)
def archwin(d, x, y, w, h, col): d.rectangle([x - w / 2, y - h * .6, x + w / 2, y], fill=col); d.pieslice([x - w / 2, y - h, x + w / 2, y - h * .2], 180, 360, fill=col)
def palace(d, x, y, s, r, col, lights):
    """A long lit palace front with domes and corner pavilions."""
    d.rectangle([x - 6 * s, y - 1.5 * s, x + 6 * s, y], fill=col); d.rectangle([x - 3.4 * s, y - 2.6 * s, x + 3.4 * s, y - 1.5 * s], fill=col); d.rectangle([x - 1.3 * s, y - 3.4 * s, x + 1.3 * s, y - 2.6 * s], fill=col); dome(d, x, y - 3.6 * s, 1.05 * s, col)
    for q in (-1, 1): dome(d, x + q * 2.7 * s, y - 2.75 * s, .55 * s, col); dome(d, x + q * 5.4 * s, y - 1.65 * s, .50 * s, col); d.rectangle([x + q * 6.6 * s - .30 * s, y - 3.0 * s, x + q * 6.6 * s + .30 * s, y], fill=col); dome(d, x + q * 6.6 * s, y - 3.1 * s, .38 * s, col)
    for k in range(-14, 15): archwin(d, x + k * .40 * s, y - .30 * s, .20 * s, .62 * s, lights if r.random() < .85 else shade(lights, .4))
    for k in range(-7, 8): archwin(d, x + k * .44 * s, y - 1.72 * s, .22 * s, .56 * s, lights if r.random() < .85 else shade(lights, .4))
    for k in (-1, 0, 1): archwin(d, x + k * .7 * s, y - 2.74 * s, .30 * s, .50 * s, lights)
def palm(d, x, y, h, r, col):
    b = r.uniform(-.12, .12) * h; pts = [(x + b * (t / 10) ** 2, y - h * t / 10) for t in range(11)]; d.line(pts, fill=col, width=max(3, int(h * .028)), joint='curve'); X, Y = pts[-1]
    for k in range(13):
        a = -math.pi / 2 + (k - 6) * .36; L = h * r.uniform(.24, .32); m = pol(X, Y, L * .6, a); e = (m[0] + math.cos(a) * L * .45, m[1] + L * (.10 + .30 * abs(math.cos(a)))); 
        for t in range(12): u = t / 11; q = ((1 - u) ** 2 * X + 2 * u * (1 - u) * m[0] + u * u * e[0], (1 - u) ** 2 * Y + 2 * u * (1 - u) * m[1] + u * u * e[1]); w = L * .16 * (1 - u * .6); d.line([q, (q[0] - w * .4, q[1] + w)], fill=col, width=max(2, int(h * .008))); d.line([q, (q[0] + w * .4, q[1] + w)], fill=col, width=max(2, int(h * .008)))
def garden(path, W=4096, H=1536):
    """The palace garden at dusk, seen through the arches."""
    r = random.Random(4); im = grad(W, H, ((0, (28, 26, 74)), (.30, (86, 52, 116)), (.48, (206, 104, 96)), (.58, (248, 176, 104)), (.62, (252, 206, 140)), (1, (252, 206, 140)))); d = ImageDraw.Draw(im); stars(d, W, H, 160, r, .26); y = H * .64
    for k, (c, a) in enumerate((((150, 82, 108), .10), ((112, 62, 98), .06))): d.polygon([(0, H)] + [(x, y - H * a * (.6 + .5 * math.sin(x * .0021 + k * 2) + .3 * math.sin(x * .0057 + k))) for x in range(0, W + 1, 32)] + [(W, H)], fill=c)
    palace(d, W * .52, y + 10, 78, r, (92, 48, 84), (255, 214, 130)); d.rectangle([0, y, W, H], fill=(30, 40, 46))
    d.polygon([(W * .47, y), (W * .57, y), (W * .66, H), (W * .38, H)], fill=(70, 84, 128))
    for k in range(60): t = r.random(); yy = y + (H - y) * t; w = W * (.05 + .09 * t) * r.uniform(.2, 1); x = W * .52 + r.uniform(-1, 1) * (W * (.05 + .09 * t) - w * .5); d.line([(x - w * .4, yy), (x + w * .4, yy)], fill=r.choice(((214, 128, 110), (120, 112, 160), (246, 190, 120))), width=2 + int(4 * t))
    for k in range(26): x = r.uniform(0, W); [None if abs(x - W * .52) < W * .11 else palm(d, x, y + r.uniform(4, 60), r.uniform(200, 430), r, (22, 24, 40))]
    for k in range(240):
        t = r.random() ** .7; yy = y + 14 + (H - y) * t; x = r.uniform(0, W)
        if abs(x - W * .52) < W * (.065 + .10 * t): continue
        s = 30 + 110 * t; c = shade((38, 66, 52), .55 + .5 * r.random()); d.ellipse([x - s, yy - s * .6, x + s, yy + s], fill=c)
        for j in range(5): a, b = x + r.uniform(-s, s) * .8, yy + r.uniform(-.4, .3) * s; e = 3 + 7 * t; d.ellipse([a - e, b - e, a + e, b + e], fill=r.choice(((214, 92, 104), (236, 166, 86), (226, 206, 190))))
    im = im.filter(ImageFilter.GaussianBlur(1.0)); g = Image.new('RGB', (W, H)); gd = ImageDraw.Draw(g)
    for k in range(34): q = -1 if k % 2 else 1; t = (k // 2) / 17; yy = y + 20 + (H - y) * t ** 1.4; x = W * .52 + q * W * (.060 + .105 * t ** 1.4); e = 5 + 16 * t; gd.ellipse([x - e, yy - e, x + e, yy + e], fill=(255, 176, 84))
    im = Image.fromarray(np.clip(np.asarray(im, np.int32) + np.asarray(g, np.int32) + 2 * np.asarray(g.filter(ImageFilter.GaussianBlur(26)), np.int32), 0, 255).astype(np.uint8)); im.save(path)
def lake(path, W=8192, H=2048):
    """All the way round: night over the lake, the city and its palaces lit up along the shore. The horizon is a quarter of the way up."""
    r = random.Random(9); im = grad(W, H, ((0, (5, 7, 24)), (.35, (12, 18, 52)), (.62, (34, 36, 88)), (.75, (92, 62, 104)), (.76, (92, 62, 104)), (1, (12, 16, 40)))); d = ImageDraw.Draw(im); stars(d, W, H, 1500, r, .62); y = H * .75
    for k, (c, a) in enumerate((((38, 34, 74), .13), ((24, 22, 54), .085))): d.polygon([(0, y)] + [(x, y - H * a * (.55 + .4 * math.sin(x * math.pi * 2 * 5 / W + k * 2) + .22 * math.sin(x * math.pi * 2 * 13 / W + k))) for x in range(0, W + 1, 32)] + [(W, y)], fill=c)
    g = Image.new('RGB', (W, H)); gd = ImageDraw.Draw(g)
    for k in range(420):
        x = r.uniform(0, W); h = r.uniform(8, 46); d.rectangle([x, y - h, x + r.uniform(18, 60), y], fill=(22, 19, 44))
        for j in range(3):
            if r.random() < .6: a, b = x + r.uniform(4, 40), y - r.uniform(5, h); gd.rectangle([a, b, a + 4, b + 5], fill=r.choice(((255, 190, 96), (255, 160, 70), (255, 214, 150))))
    for x, s in ((.50, 44), (.18, 26), (.83, 30), (.03, 20)): palace(d, W * x, y, s, r, (44, 34, 66), (255, 200, 112)); [archwin(gd, W * x + k * .40 * s, y - .30 * s, .20 * s, .62 * s, (255, 190, 100)) for k in range(-14, 15)]
    a = np.asarray(im, np.float32) + np.asarray(g, np.float32) + 1.6 * np.asarray(g.filter(ImageFilter.GaussianBlur(14)), np.float32); Y = int(y); ref = a[Y - (H - Y):Y][::-1].copy(); xs = np.arange(W); out = ref.copy(); rr = np.random.default_rng(3)
    for i in range(H - Y): out[i] = np.roll(ref[i], int(7 * math.sin(i * .9) + rr.normal(0, 1 + i * .02)), 0) * (.62 - .25 * i / (H - Y)) + np.array((6, 9, 22))
    a[Y:] = np.asarray(Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.2)), np.float32); Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(path)
def inlay(path, size=2048):
    """Marble floor with inlaid eight-pointed stars. Tiles."""
    W = size; n = 2; im = Image.new('RGB', (W, W), (206, 192, 170)); d = ImageDraw.Draw(im); s = W / n; dk = (70, 24, 26); gn = (34, 66, 58); go = (176, 128, 58)
    def star(x, y, r, col, rot=0, k=.62):
        P = [pol(x, y, r if i % 2 == 0 else r * k, rot + i * math.pi / 8) for i in range(16)]; d.polygon(P, fill=col)
    for i in range(-1, n + 1):
        for j in range(-1, n + 1):
            x, y = (i + .5) * s, (j + .5) * s; L = max(3, int(s * .012))
            star(x, y, s * .40, go); star(x, y, s * .385, dk); star(x, y, s * .315, go); star(x, y, s * .30, (222, 208, 184)); star(x, y, s * .16, gn); d.ellipse([x - s * .05, y - s * .05, x + s * .05, y + s * .05], fill=go)
            for k in range(8): d.polygon(petal(x, y, s * .17, s * .285, k * math.pi / 4 + math.pi / 8, s * .022), fill=dk)
            a, b = i * s, j * s; star(a, b, s * .20, go, math.pi / 8); star(a, b, s * .188, gn, math.pi / 8); star(a, b, s * .09, (222, 208, 184), math.pi / 8)
            for q in (0, 1): d.line([(a + s * .20 * (1 - q), b + s * .20 * q), (a + s * (.80 if not q else 0), b + s * (.80 if q else 0))], fill=dk, width=L)
    v = noise(W, W, 5, 3) if False else None; im = im.filter(ImageFilter.GaussianBlur(.6)); wear(im, .20, 21).save(path)
def mirrors(folder, size=1536):
    """Sheesh Mahal mosaic: little tilted mirrors set in gilded plaster. Writes colour, normal and gloss maps. Tiles."""
    W = size; r = random.Random(8); D = Image.new('RGB', (W, W), (150, 104, 48)); N = Image.new('RGB', (W, W), (128, 128, 255)); A = Image.new('RGB', (W, W), (255, 120, 60)); d, n, a = ImageDraw.Draw(D), ImageDraw.Draw(N), ImageDraw.Draw(A); k = 4; s = W / k
    tints = ((226, 232, 238), (226, 232, 238), (214, 222, 232), (240, 214, 160)); cols = ((60, 120, 168), (150, 34, 50), (40, 116, 84))
    def piece(P, col, tilt=.16):
        for ox in (-W, 0, W):
            for oy in (-W, 0, W):
                Q = [(x + ox, y + oy) for x, y in P]
                if max(x for x, _ in Q) < 0 or min(x for x, _ in Q) > W or max(y for _, y in Q) < 0 or min(y for _, y in Q) > W: continue
                d.polygon(Q, fill=col); n.polygon(Q, fill=nn); a.polygon(Q, fill=(255, 18, 250))
    def tl(t): u, v = r.uniform(-t, t), r.uniform(-t, t); z = math.sqrt(1 - u * u - v * v); return tuple(int(127.5 + 127.5 * q) for q in (u, v, z))
    for i in range(k):
        for j in range(k):
            x, y = (i + .5) * s, (j + .5) * s
            for q in range(12): nn = tl(.20); piece(petal(x, y, s * .13, s * .40, q * math.pi / 6, s * .055), r.choice(tints) if q % 3 else r.choice(cols))
            for q in range(12): nn = tl(.24); piece(petal(x, y, s * .30, s * .47, (q + .5) * math.pi / 6, s * .036), r.choice(tints))
            nn = tl(.05); piece([pol(x, y, s * .115, q * math.pi / 8) for q in range(16)], tints[0]); a0, b0 = i * s, j * s
            for q in range(8): nn = tl(.24); piece(petal(a0, b0, s * .06, s * .26, q * math.pi / 4, s * .048), r.choice(tints))
            nn = tl(.05); piece([pol(a0, b0, s * .05, q * math.pi / 5) for q in range(10)], cols[(i + j) % 3])
    for im, q in ((D, 'diff'), (N, 'nor'), (A, 'arm')): im.save(f'{folder}/pal_mirror_{q}.jpg', quality=95)
def make(force=False):
    T = os.environ['ASSETS'] + '/tex'
    if force or not os.path.exists(f'{T}/pal_mirror_diff.jpg'): mirrors(T); print('painted mirrors')
    J = {'pal_pink': lambda p: buta(p, (214, 158, 136), (150, 40, 52), (58, 98, 72), (206, 156, 66)), 'pal_ruby': lambda p: buta(p, (92, 16, 28), (206, 152, 62), (150, 100, 44), (232, 190, 104), n=5), 'pal_ceil': ceiling, 'pal_floor': inlay, 'pal_gate': peacock, 'pal_garden': garden, 'pal_lake': lake}
    for n, f in J.items():
        p = f'{G}/{n}.png'
        if force or not os.path.exists(p): f(p); print('painted', n)
if __name__ == '__main__': make(True)
