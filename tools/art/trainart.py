"""Painted things for the Midnight Express: a snowed-in mountain halt all the way round the train, at midnight and at first light."""
from palart import *; from palart import stars, grad, shade
from PIL import Image, ImageDraw, ImageFilter
from art2d import noise
G = f"{os.environ['ASSETS']}/gen"


def ridge(n, W, k, rough=.55, seed=1):
    """A mountain skyline that joins up with itself."""
    q = np.random.default_rng(seed); x = np.arange(W) / W * 2 * np.pi; h = np.zeros(W)
    for o in range(9):
        f = k * 2 ** o; a = rough ** o; p = q.uniform(0, 2 * np.pi); h += a * (1 - 2 * np.abs(((f * x + p + .6 * np.sin(2 * x + p)) / (2 * np.pi)) % 1 - .5) * 2) if o < 5 else a * np.sin(f * x + p)
    h -= h.min(); return h / h.max()


def peaks(a, y, H, W, top, k, seed, rock, snow, dark, light, haze, hz, gap=None):
    """One range: rock with snow lying on the side away from the wind, lit from `light` (in picture widths)."""
    s = ridge(9, W, k, .54, seed); 
    if gap: u = np.abs(((np.arange(W) / W - gap[0] + .5) % 1) - .5) / gap[1]; s = s * np.clip(u, .12, 1) ** .8
    sky = y - H * top * (.18 + .82 * s); yy = np.arange(H)[:, None]; dep = (yy - sky[None]) / (H * top); mask = np.clip(yy - sky[None] + .5, 0, 1) * (yy < y + 3)
    n1 = noise(W, H, (24, 60, 150, 340), seed + 40).astype(np.float32); n2 = noise(W, H, (90, 220, 520), seed + 80).astype(np.float32); slope = np.gradient(ndblur(sky, 9)); fold = ndblur2(n1, 3); gx = np.roll(fold, -6, 1) - np.roll(fold, 6, 1)
    side = np.sign(light * W - np.arange(W)); face = np.clip(.5 + (slope * -side)[None] * .9 * np.exp(-dep * 5) + gx * -side[None] * 5.5, 0, 1); cover = np.clip((.86 - dep * .75 + (n1 - .5) * 1.5 - (n2 - .5) * .7) * 3.2, 0, 1)
    col = (np.array(rock) * (.55 + .8 * face[..., None])) * (1 - cover[..., None]) + (np.array(dark) * (1 - face[..., None]) + np.array(snow) * face[..., None]) * cover[..., None]; t = np.clip(hz + .35 * np.clip(dep, 0, 1), 0, 1)[..., None]; col = col * (1 - t) + np.array(haze) * t
    return a * (1 - mask[..., None]) + col * mask[..., None]


def ndblur(v, k): q = np.ones(k) / k; return np.convolve(np.concatenate([v[-k:], v, v[:k]]), q, 'same')[k:-k]
def ndblur2(m, r): return np.asarray(Image.fromarray(np.clip(m * 255, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32) / 255


def pine(d, x, y, h, r, dark, snow, lit):
    """A fir with snow lying on its boughs, brighter on the lit side."""
    n = max(5, int(h / 13)); w = h * .21; d.rectangle([x - h * .012, y - h * .08, x + h * .012, y + 2], fill=dark)
    for i in range(n):
        t = i / n; yy = y - h * (.05 + .90 * t); q = w * (1 - t) ** .92 * r.uniform(.86, 1.12) + h * .012; e = h * .95 / n * 1.7
        P = [(x, yy - e)] + [(x + q * k, yy + e * (.10 * math.sin(k * 9 + i) + .16 * abs(k))) for k in (1, .72, .42, .12, -.2, -.5, -.76, -1)]; d.polygon(P, fill=dark)
        S = [(x, yy - e * .98)] + [(x + q * k * .94, yy + e * (-.16 + .10 * abs(k) + .05 * math.sin(k * 11 + i))) for k in (.95, .5, .1, -.4, -.92)]; d.polygon(S, fill=snow)
        d.polygon([(x, yy - e * .98), (x + lit * q * .92, yy - e * .06), (x + lit * q * .35, yy - e * .20)], fill=shade(snow, 1.16))


def halt(path, dawn=False, W=8192, H=2048):
    """Horizon 60% of the way down. The middle is straight ahead of the engine; the moon stands to the north, three quarters along; the station house is to the south, a quarter along."""
    r = random.Random(23); y = int(H * .60); rn = np.random.default_rng(4)
    im = grad(W, H, ((0, (60, 96, 164)), (.24, (132, 152, 196)), (.40, (228, 176, 178)), (.52, (255, 196, 142)), (.60, (255, 224, 176)), (1, (255, 224, 176)))) if dawn else grad(W, H, ((0, (5, 9, 30)), (.28, (12, 22, 60)), (.48, (27, 48, 100)), (.60, (62, 88, 142)), (1, (62, 88, 142))))
    d = ImageDraw.Draw(im); lx, ly, lr = (W * .5, y - H * .085, 66) if dawn else (W * .735, H * .20, 58)
    if not dawn: stars(d, W, H, 2600, r, .50)
    a = np.asarray(im, np.float32).copy(); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); dd = np.hypot(xx - lx, yy - ly)[..., None]; n = np.clip((noise(W, H, (4, 9, 22, 54, 120), 12).astype(np.float32) - .53) * 3.0, 0, 1)[..., None] * np.clip(1.25 - yy / y, .1, 1)[..., None]; glow = np.exp(-dd / 620)
    a = a * (1 - n * .55) + n * .55 * ((np.array([232, 164, 168]) + glow * np.array([40, 60, 10])) if dawn else (np.array([36, 52, 96]) + glow * np.array([150, 160, 170]))); a += (np.array([255, 206, 130]) * (np.exp(-dd / 90) * .8 + np.exp(-dd / 700) * .45)) if dawn else (np.array([176, 194, 226]) * (np.exp(-dd / 100) * .62 + np.exp(-dd / 620) * .22))
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); d.ellipse([lx - lr, ly - lr, lx + lr, ly + lr], fill=(255, 250, 224) if dawn else (250, 247, 230))
    if not dawn: [d.ellipse([lx + cx - q, ly + cy - q, lx + cx + q, ly + cy + q], fill=(226, 224, 210)) for cx, cy, q in ((-18, -13, 13), (16, 11, 17), (-8, 26, 9), (24, -20, 8), (-31, 9, 7))]
    a = np.asarray(im, np.float32); L = .5 if dawn else .735
    if dawn:
        a = peaks(a, y, H, W, .40, 5, 3, (120, 98, 128), (255, 206, 178), (168, 146, 186), L, (255, 208, 170), .34, (.5, .17)); a = peaks(a, y, H, W, .27, 9, 11, (92, 76, 104), (255, 214, 186), (150, 134, 176), L, (240, 190, 170), .16, (.5, .13))
    else:
        a = peaks(a, y, H, W, .40, 5, 3, (24, 34, 64), (150, 176, 220), (44, 62, 112), L, (58, 82, 134), .36, (.5, .17)); a = peaks(a, y, H, W, .27, 9, 11, (16, 24, 48), (142, 168, 214), (36, 52, 98), L, (46, 68, 118), .16, (.5, .13))
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); sn = ((116, 142, 194), (104, 130, 184), (128, 154, 204)) if not dawn else ((226, 196, 206), (214, 182, 198), (244, 212, 208)); dk = ((26, 40, 72), (17, 28, 54), (11, 20, 40)) if not dawn else ((116, 104, 136), (86, 80, 110), (62, 62, 88))
    gap = lambda x: min(1, max(0, abs(((x / W - .5 + .5) % 1) - .5) / .050 - .35)) # the line ahead stays clear
    for k, (h, m, up) in enumerate(((46, 1500, 26), (92, 620, 14), (176, 230, 0))):
        T = [(r.uniform(0, W), r.uniform(.62, 1.25)) for _ in range(m)]
        for x, q in sorted(T, key=lambda t: t[1]):
            if gap(x) < .3 or k == 2 and (abs(x / W - .25) < .052 or abs(x / W - .75) < .02 and q > 1): continue
            for o in (-W, 0, W):
                if -200 < x + o < W + 200: pine(d, x + o, y - up * (.4 + .6 * math.sin(x * .004) ** 2) + 5, h * q, r, dk[k], sn[k], 1 if x + o < lx else -1)
    # the station house, its lamps lit, smoke going straight up
    bx = W * .25; g = Image.new('RGB', (W, H)); gd = ImageDraw.Draw(g); wall, roof, tr = ((58, 44, 48), (150, 174, 216), (30, 26, 36)) if not dawn else ((150, 110, 104), (255, 226, 214), (92, 72, 82)); by = y + 6
    d.rectangle([bx - 210, by - 104, bx + 210, by], fill=wall); d.polygon([(bx - 244, by - 100), (bx - 180, by - 172), (bx + 180, by - 172), (bx + 244, by - 100)], fill=roof); d.polygon([(bx - 60, by - 100), (bx, by - 196), (bx + 60, by - 100)], fill=wall); d.line([(bx - 72, by - 92), (bx, by - 204), (bx + 72, by - 92)], fill=roof, width=17); d.rectangle([bx + 108, by - 214, bx + 138, by - 160], fill=tr); d.rectangle([bx + 102, by - 224, bx + 144, by - 212], fill=roof)
    for i in range(-3, 4):
        x = bx + i * 58; W_ = (255, 190, 98); (gd.rectangle([x - 15, by - 74, x + 15, by - 30], fill=W_) if i else gd.rectangle([x - 17, by - 78, x + 17, by], fill=(236, 158, 74))); d.rectangle([x - 18, by - 77, x + 18, by - 27], outline=tr, width=4)
    d.rectangle([bx - 330, by - 60, bx - 326, by + 4], fill=tr); d.rectangle([bx + 330, by - 60, bx + 334, by + 4], fill=tr); [gd.ellipse([bx + q - 8, by - 76, bx + q + 8, by - 60], fill=(255, 206, 120)) for q in (-328, 332)]
    im = im.filter(ImageFilter.GaussianBlur(.8)); d = ImageDraw.Draw(im); a = np.asarray(im, np.float32)
    s = np.zeros((H, W), np.float32)
    for k in range(60): t = k / 60; x, yy0, q = bx + 123 + 26 * math.sin(t * 5) * t + 60 * t * t, by - 224 - 330 * t, 10 + 34 * t; m = Image.new('L', (W // 4, H // 4)); ImageDraw.Draw(m).ellipse([(x - q) / 4, (yy0 - q) / 4, (x + q) / 4, (yy0 + q) / 4], fill=int(46 * (1 - t))); s = np.maximum(s, np.asarray(m.resize((W, H)).filter(ImageFilter.GaussianBlur(6)), np.float32) / 255) if k % 3 == 0 else s
    a = a * (1 - s[..., None]) + s[..., None] * np.array((190, 200, 224) if not dawn else (255, 232, 222), np.float32); k_ = .45 if dawn else 1; a += k_ * (np.asarray(g, np.float32) * .95 + 1.6 * np.asarray(g.filter(ImageFilter.GaussianBlur(18)), np.float32) + 1.0 * np.asarray(g.filter(ImageFilter.GaussianBlur(70)), np.float32))
    # deep snow from the trees up to the train, with drifts, a trodden path to the lamps and light spilling from the windows
    n = H - y; v = np.linspace(0, 1, n)[:, None]; base = np.array((126, 150, 200) if not dawn else (236, 200, 204), np.float32); near = np.array((92, 116, 170) if not dawn else (206, 178, 202), np.float32); f = noise(W, n, (7, 16, 40), 61).astype(np.float32); f2 = ndblur2(noise(W, n, (30, 90, 260), 62).astype(np.float32), 2); gx = np.roll(f, -9, 1) - np.roll(f, 9, 1); side = np.sign(L * W - np.arange(W))[None]
    sh = 1 + np.clip(gx * -side * 9, -.32, .38) + (f2 - .5) * .22; S = (base * (1 - v[..., None]) + near * v[..., None]) * sh[..., None]; ax = (np.arange(W) - lx)[None] / W; S += np.exp(-(ax / .10) ** 2)[..., None] * (np.array((60, 70, 84)) if not dawn else np.array((40, 40, -6))) * (1 - .6 * v[..., None]); wx = (np.arange(W) - bx)[None] / W; S += k_ * np.exp(-(wx / .036) ** 2)[..., None] * np.exp(-v * 5)[..., None] * np.array((150, 92, 30)); q = Image.new('L', (W, n)); qd = ImageDraw.Draw(q)
    for i in range(240): t = i / 240; x = bx + 60 * math.sin(t * 5) + 300 * t * t; qd.ellipse([x - 5 - 14 * t, t * n - 3 - 4 * t, x + 5 + 14 * t, t * n + 3 + 4 * t], fill=120) if i % 3 else None
    S *= 1 - .30 * np.asarray(q.filter(ImageFilter.GaussianBlur(2)), np.float32)[..., None] / 255; cx = W * .5; m = Image.new('L', (W, n)); md = ImageDraw.Draw(m); [md.line([(cx + q * 3, 0), (cx + q * 520, n)], fill=255, width=9) for q in (-1, 1)]; [md.line([(cx - 5 - 700 * t ** 1.6, n * t ** 1.6), (cx + 5 + 700 * t ** 1.6, n * t ** 1.6)], fill=130, width=2 + int(16 * t ** 1.6)) for t in [k / 26 for k in range(1, 26)]]
    M = np.asarray(m.filter(ImageFilter.GaussianBlur(1.4)), np.float32)[..., None] / 255; S = S * (1 - M * .62) + M * .62 * np.array((34, 42, 66) if not dawn else (112, 88, 104), np.float32); a[y:] = S; Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(path, quality=93)


def rug(path, S=1024):
    """A length of carpet: deep red with a gold and green border, and snow crystals. Repeats along its length."""
    im = Image.new('RGB', (S, S), (92, 18, 22)); d = ImageDraw.Draw(im); go, gn, cr = (196, 146, 66), (22, 60, 48), (226, 206, 160)
    for a, b, c in ((0, 26, gn), (26, 36, go), (36, 104, gn), (104, 114, go), (128, 134, go)): d.rectangle([0, a, S, b], fill=c); d.rectangle([0, S - b, S, S - a], fill=c)
    for i in range(16):
        x = (i + .5) * S / 16
        for y in (70, S - 70): d.polygon([(x - 24, y), (x, y - 22), (x + 24, y), (x, y + 22)], fill=go); d.polygon([(x - 14, y), (x, y - 13), (x + 14, y), (x, y + 13)], fill=(120, 26, 28))
    def flake(x, y, q, c, w):
        for k in range(6):
            a = k * math.pi / 3; X, Y = x + q * math.cos(a), y + q * math.sin(a); d.line([(x, y), (X, Y)], fill=c, width=w)
            for t, l in ((.45, .28), (.70, .22)): [d.line([(x + q * t * math.cos(a), y + q * t * math.sin(a)), (x + q * t * math.cos(a) + q * l * math.cos(a + e), y + q * t * math.sin(a) + q * l * math.sin(a + e))], fill=c, width=w) for e in (-1.0, 1.0)]
        d.ellipse([x - q * .16, y - q * .16, x + q * .16, y + q * .16], fill=go)
    for i in range(3):
        for j in range(3): x, y = (i + (j % 2) * .5 + .25) * S / 3 % S, S * (.26 + .24 * j); [flake(x + o, y, 92, cr if (i + j) % 2 else go, 9) for o in (-S, 0, S)]; [d.ellipse([x + S / 6 + o - 12, y - 12, x + S / 6 + o + 12, y + 12], fill=go) for o in (-S, 0)]
    im = im.filter(ImageFilter.GaussianBlur(1.0)); a = np.asarray(im, np.float32); n = np.random.default_rng(3).normal(0, 1, (S, S))[..., None]; a = a * (1 + .055 * n + .05 * np.sin(np.arange(S) * math.pi / 2)[:, None, None]); Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(path)


def make(force=False):
    os.makedirs(G, exist_ok=True)
    for f, fn in (('train_vista_night.jpg', lambda p: halt(p)), ('train_vista_dawn.jpg', lambda p: halt(p, True)), ('train_rug.png', rug)):
        p = f'{G}/{f}'; (force or not os.path.exists(p)) and fn(p)
if __name__ == '__main__': make(True)
