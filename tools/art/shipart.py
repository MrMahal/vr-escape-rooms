"""Painted things for the Pirate Galleon: the cove all the way round the ship, by night and at sunrise, and the night sky over the hatch."""
from palart import *; from palart import stars, grad, palm, shade
from PIL import Image, ImageDraw, ImageFilter
G = f"{os.environ['ASSETS']}/gen"
def _ship(d, x, y, s, c):
    """A little two-master at anchor, sails furled."""
    d.polygon([(x - 34 * s, y - 9 * s), (x + 30 * s, y - 7 * s), (x + 44 * s, y - 13 * s), (x + 30 * s, y + 3 * s), (x - 28 * s, y + 3 * s), (x - 36 * s, y - 16 * s)], fill=c)
    for mx, h in ((-14, 64), (12, 56)):
        d.line([(x + mx * s, y - 6 * s), (x + mx * s, y - h * s)], fill=c, width=max(2, int(1.7 * s)))
        for t, w in ((.52, 17), (.80, 12)): d.line([(x + (mx - w) * s, y - h * t * s), (x + (mx + w) * s, y - h * t * s)], fill=c, width=max(2, int(2.4 * s)))
        for q in (-1, 1): d.line([(x + mx * s, y - h * .9 * s), (x + (mx + q * 20) * s, y - 7 * s)], fill=c, width=1)
    d.line([(x + 40 * s, y - 12 * s), (x + 62 * s, y - 24 * s)], fill=c, width=max(2, int(1.6 * s)))
def cove(path, dawn=False, W=8192, H=2048):
    """Horizon 62% of the way down. The middle is astern, three quarters along is where the moon stands, a quarter along is the beach with the crew's fire."""
    r = random.Random(17); y = int(H * .62); rn = np.random.default_rng(8)
    if dawn: im = grad(W, H, ((0, (70, 112, 176)), (.26, (142, 164, 200)), (.42, (232, 186, 170)), (.53, (255, 196, 128)), (.62, (255, 226, 164)), (1, (255, 226, 164))))
    else: im = grad(W, H, ((0, (7, 11, 34)), (.30, (15, 25, 66)), (.50, (32, 52, 104)), (.62, (74, 98, 146)), (1, (74, 98, 146))))
    d = ImageDraw.Draw(im); lx, ly, lr = (W * .5, y - H * .045, 74) if dawn else (W * .735, H * .27, 62)
    if not dawn: stars(d, W, H, 2300, r, .52)
    a = np.asarray(im, np.float32).copy(); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); dd = np.hypot(xx - lx, (yy - ly) * (1.2 if dawn else 1))[..., None]
    from art2d import noise
    n = noise(W, H, (5, 11, 26, 60, 130), 31).astype(np.float32); n = np.clip((n - (.50 if not dawn else .47)) * 3.4, 0, 1) * np.clip((yy / y - .05) * 1.6, 0, 1) * (yy < y); n = n[..., None]
    lit = np.exp(-dd / 520); a = a * (1 - n * .62) + n * .62 * ((np.array([44, 58, 104]) + lit * np.array([150, 160, 170])) if not dawn else (np.array([206, 150, 160]) + lit * np.array([60, 60, 0])))
    a += (np.array([255, 214, 140]) * (np.exp(-dd / 70) * .9 + np.exp(-dd / 560) * .42)) if dawn else (np.array([176, 194, 226]) * (np.exp(-dd / 110) * .62 + np.exp(-dd / 620) * .20))
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    if dawn: d.ellipse([lx - lr, ly - lr, lx + lr, ly + lr], fill=(255, 250, 222))
    else:
        d.ellipse([lx - lr, ly - lr, lx + lr, ly + lr], fill=(250, 247, 230))
        for cx, cy, q in ((-20, -14, 14), (17, 12, 19), (-8, 28, 10), (26, -22, 9), (-34, 10, 8)): d.ellipse([lx + cx - q, ly + cy - q, lx + cx + q, ly + cy + q], fill=(226, 224, 210))
    # headlands closing in the cove, open water under the moon and a gap astern
    L = (((58, 82, 130), .100, 3), ((36, 54, 96), .150, 5), ((17, 29, 56), .105, 9)) if not dawn else (((206, 156, 158), .100, 3), ((158, 112, 128), .150, 5), ((92, 66, 84), .105, 9))
    def gap(x, c, w): t = abs(((x / W - c + .5) % 1) - .5) / w; return min(1, max(0, t - .35) * 1.7) ** 1.3
    for k, (c, h, f) in enumerate(L):
        P = [(0, y + 4)]; tip = []
        for x in range(0, W + 1, 12): u = x * math.pi * 2 / W; v = .62 + .26 * math.sin(u * f + k * 2.1) + .16 * math.sin(u * f * 3 + k) + .05 * math.sin(u * f * 11 + 2 * k); g = gap(x, .735, .20 - .03 * k) * gap(x, .5, .13 - .02 * k); P.append((x, y + 4 - H * h * v * g)); tip.append((x, P[-1][1], g))
        d.polygon(P + [(W, y + 4)], fill=c)
        rim = shade(c, 1.55 if not dawn else 1.22); d.line([(x, q) for x, q, g in tip], fill=rim, width=3)
        if k == 2:
            for x, q, g in tip[::7]:
                if g > .5 and r.random() < .5: palm(d, x + r.uniform(-20, 20), q + 12, r.uniform(60, 128), r, shade(c, .72))
            for x, q, g in tip[::2]: e = r.uniform(10, 26) * min(1, g * 1.5); d.ellipse([x - e, q - e * .6, x + e, q + e], fill=shade(c, r.uniform(.8, 1.12)))
    # the beach with a fire, and two friends at anchor
    bx = W * .25; sand = (146, 142, 140) if not dawn else (246, 206, 160); d.polygon([(bx - 950, y + 5)] + [(bx + x, y - 13 * math.cos(x / 950 * math.pi / 2) - 4 * math.sin(x * .013)) for x in range(-950, 951, 25)] + [(bx + 950, y + 5)], fill=sand)
    dark = (12, 18, 36) if not dawn else (84, 58, 70); _ship(d, W * .665, y + 3, 1.9, dark); _ship(d, W * .345, y + 4, 2.7, dark); _ship(d, W * .565, y + 2, 1.2, shade(L[1][0], .8))
    for k in range(3): x = bx + (-150, 140, 235)[k]; s = (46, 40, 52)[k]; d.polygon([(x - s, y - 6), (x, y - 6 - s * 1.1), (x + s, y - 6)], fill=((92, 88, 96), (74, 72, 84), (84, 82, 92))[k] if not dawn else (232, 200, 176))
    for k in range(9): x = bx - 74 + k * 17 + r.uniform(-4, 4); h = r.uniform(15, 21); [d.ellipse([x - 4, y - 8 - h, x + 4, y - h], fill=dark), d.rectangle([x - 5, y - h, x + 5, y - 5], fill=dark)] if k not in (4, 5) else None
    im = im.filter(ImageFilter.GaussianBlur(.9)); g = Image.new('RGB', (W, H)); gd = ImageDraw.Draw(g)
    if not dawn:
        gd.polygon([(bx - 13, y - 7), (bx - 4, y - 44), (bx + 4, y - 26), (bx + 9, y - 40), (bx + 15, y - 7)], fill=(255, 176, 72))
        for x, q, s in ((W * .665, 1.9, 1), (W * .345, 2.7, 1)): [gd.ellipse([x + k * q - 4, y - 14 * q - 4, x + k * q + 4, y - 14 * q + 4], fill=(255, 190, 96)) for k in (-33, 27)]
        for k in range(16): x = W * (.93 + .012 * k) % W; e = 3; [gd.rectangle([x + j * 13, y - 14 - 9 * (j % 3), x + j * 13 + 5, y - 9 - 9 * (j % 3)], fill=(255, 196, 110)) for j in range(r.randint(1, 4))]
    a = np.asarray(im, np.float32) + np.asarray(g, np.float32) + 1.7 * np.asarray(g.filter(ImageFilter.GaussianBlur(20)), np.float32) + .8 * np.asarray(g.filter(ImageFilter.GaussianBlur(70)), np.float32)
    # still water: the picture upside down, softened, with glints under the light
    n = H - y; ref = a[y - n:y][::-1].copy() if n <= y else a[:y][::-1].copy(); out = np.zeros((n, W, 3), np.float32); deep = np.array((9, 20, 44) if not dawn else (120, 104, 128), np.float32)
    for i in range(n):
        t = i / n; j = min(len(ref) - 1, int(i * .92 + 3 * math.sin(i * .55))); out[i] = np.roll(ref[j], int(5 * math.sin(i * .9) + rn.normal(0, 1.5 + i * .03)), 0) * (.66 - .34 * t) + deep * (.34 + .5 * t)
    out = np.asarray(Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.6)), np.float32).copy(); q = Image.new('L', (W, n)); qd = ImageDraw.Draw(q)
    for k in range(2600):
        t = r.random() ** 1.5; w = (30 + 430 * t) * (1.5 if dawn else 1); x = lx + r.gauss(0, 1) * w * .5; e = 5 + 34 * t * r.random(); i = t * n; qd.line([(x - e, i), (x + e, i)], fill=int(255 * r.uniform(.35, 1) * math.exp(-((x - lx) / w) ** 2)), width=1 + int(3 * t))
    for k in range(5200): t = r.random() ** 1.3; x = r.uniform(0, W); e = 6 + 46 * t * r.random(); i = t * n; qd.line([(x - e, i), (x + e, i)], fill=int(r.uniform(12, 46)), width=1 + int(2 * t))
    q = np.asarray(q.filter(ImageFilter.GaussianBlur(1.0)), np.float32)[..., None] / 255; out += q * np.array((214, 226, 246) if not dawn else (255, 226, 170), np.float32) * .92
    a[y:] = out; Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(path)
def overhead(path, N=1024):
    """Straight up through the hatch: stars, a wisp of cloud and the rigging."""
    r = random.Random(5); im = grad(N, N, ((0, (16, 26, 66)), (1, (24, 40, 88)))); d = ImageDraw.Draw(im); stars(d, N, N, 420, r, 1.0)
    from art2d import noise
    n = np.clip((noise(N, N, (3, 7, 18, 44), 3) - .52) * 3, 0, 1)[..., None]; a = np.asarray(im, np.float32); im = Image.fromarray(np.clip(a * (1 - n * .5) + n * .5 * np.array((92, 112, 160)), 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    for q in (-1, 1):
        P = [(N * .5 + q * N * (.44 - .30 * t), N * (1.02 - .86 * t)) for t in (0, 1)]; [d.line([(P[0][0] + k * 26, P[0][1]), (P[1][0] + k * 7, P[1][1])], fill=(8, 10, 20), width=5) for k in range(4)]
        for j in range(15): t = j / 15; x = P[0][0] + (P[1][0] - P[0][0]) * t; w = 78 - 57 * t; d.line([(x, P[0][1] + (P[1][1] - P[0][1]) * t), (x + w, P[0][1] + (P[1][1] - P[0][1]) * t)], fill=(8, 10, 20), width=3)
    d.line([(N * .12, N * .40), (N * .88, N * .34)], fill=(8, 10, 20), width=22); d.line([(N * .14, N * .425), (N * .86, N * .365)], fill=(120, 128, 150), width=16); im.filter(ImageFilter.GaussianBlur(1)).save(path)
def make(force=False):
    os.makedirs(G, exist_ok=True)
    for f, fn in (('ship_vista_night.jpg', lambda p: cove(p)), ('ship_vista_dawn.jpg', lambda p: cove(p, True)), ('ship_up.png', overhead)):
        p = f'{G}/{f}'; (force or not os.path.exists(p)) and fn(p)
if __name__ == '__main__': make(True)
