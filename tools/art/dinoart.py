"""Painted things for Dinosaur Island: fern wallpaper, a map of the island, posters, notices, the station's sign and a rug with an ammonite on it."""
import json, math, os, random, re
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from santart import font
G = os.environ['ASSETS'] + '/gen'; F = os.environ['FONTS']; SH = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../src/rooms/dino/shapes.json')))
CREAM, LEAF, DEEP, TEAL, AMBER, RUST, INK, SAND, SKY = (248, 240, 218), (88, 142, 74), (24, 66, 52), (20, 96, 92), (238, 166, 58), (194, 82, 44), (34, 42, 36), (232, 210, 164), (150, 206, 210)


def fbm(u, v, seed, oct=6):
    """Cloudy noise over a plane, about 0 to 1."""
    T_ = np.random.default_rng(seed).random((256, 256)).astype('f4'); out = np.zeros_like(u, 'f4'); amp = .5; tot = 0
    for k in range(oct):
        i, j = np.floor(u).astype(int), np.floor(v).astype(int); f, g = (u - i).astype('f4'), (v - j).astype('f4'); f = f * f * (3 - 2 * f); g = g * g * (3 - 2 * g); q = lambda a, b: T_[a & 255, b & 255]; out += amp * ((q(i, j) * (1 - f) + q(i + 1, j) * f) * (1 - g) + (q(i, j + 1) * (1 - f) + q(i + 1, j + 1) * f) * g); tot += amp; amp *= .52; u, v = u * 2.03 + 17.3, v * 2.03 + 5.1
    return out / tot


def lerp(a, b, t): return tuple(round(p + (q - p) * t) for p, q in zip(a, b))


def fit(name, s, w, most):
    """The biggest lettering that keeps s inside w."""
    while most > 8 and font(name, most).getlength(s) > w: most -= 1
    return font(name, most)


def path(s, k=1.0, dx=0.0, dy=0.0, flip=False, w=200):
    """The corners of a shape from its drawing instructions."""
    t = re.findall(r'[MCLZ]|-?\d+\.?\d*', s); P = []; i = 0; cmd = ''
    while i < len(t):
        if t[i] in 'MCLZ': cmd = t[i]; i += 1
        if cmd == 'Z': continue
        n = 6 if cmd == 'C' else 2; q = list(map(float, t[i:i + n])); i += n
        if cmd == 'C': a = P[-1]; b, c, d = q[:2], q[2:4], q[4:]; P += [tuple((1 - u) ** 3 * a[j] + 3 * (1 - u) ** 2 * u * b[j] + 3 * (1 - u) * u * u * c[j] + u ** 3 * d[j] for j in (0, 1)) for u in np.linspace(0, 1, 15)[1:]]
        else: P.append(tuple(q))
    return [(dx + k * ((w - x) if flip else x), dy + k * y) for x, y in P]


def beast(im, kind, x, y, w, col, belly=None, spots=None, flip=False, seed=1):
    """One dinosaur, w wide with its feet at x, y (the middle of them), painted flat with a paler underside and a few markings."""
    d = 3; k = w * d / 200; W, H = round(w * d), round(w * d * .6); m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).polygon(path(SH[kind], k, 0, 0, flip), fill=255); a = np.zeros((H, W, 3), 'f4'); yy = np.linspace(0, 1, H)[:, None, None]; a[:] = col; b = np.array(belly or lerp(col, CREAM, .45)); t = np.clip((yy - .55) / .28, 0, 1); a = a * (1 - t * .75) + b * t * .75; a *= (1.10 - .22 * yy); q = Image.fromarray(a.clip(0, 255).astype('u1')); dr = ImageDraw.Draw(q); R = random.Random(seed)
    if spots:
        for i in range(46): u, v = R.uniform(.25, .9) * W, R.uniform(.30, .60) * H; r = R.uniform(.010, .026) * W * (1.2 - abs(u / W - .55)); dr.ellipse((u - r, v - r * .7, u + r, v + r * .7), fill=spots)
    ex, ey = {'long': (26, 22), 'horn': (36, 66), 'plate': (22, 84), 'duck': (34, 38)}[kind]; ex = 200 - ex if flip else ex; r = 2.1 * k; dr.ellipse((ex * k - r, ey * k - r, ex * k + r, ey * k + r), fill=INK); dr.ellipse((ex * k - r * .1, ey * k - r * .7, ex * k + r * .6, ey * k), fill=(255, 255, 255)); q = q.resize((W // d, H // d), Image.LANCZOS); m = m.resize((W // d, H // d), Image.LANCZOS); im.paste(q, (round(x - w / 2), round(y - w * .56)), m)


def frond(d, x, y, a, L, col, n=15, bend=.5, w=.24, rib=None):
    """A fern frond, with a pair of leaves at each step."""
    p = [x, y]; st = L / n; P = []
    for i in range(n + 1):
        t = i / n; P.append((p[0], p[1], a)); p = [p[0] + st * math.cos(a), p[1] - st * math.sin(a)]; a += bend / n
    for i, (u, v, b) in enumerate(P[1:], 1):
        t = i / n; l = L * w * math.sin(math.pi * (.10 + .87 * t)) ** .8
        for s in (-1, 1): c = b + s * 1.05; e = (u + l * math.cos(c), v - l * math.sin(c)); h = l * .17; nx, ny = -math.sin(c) * h, -math.cos(c) * h; m = (u + .42 * l * math.cos(c), v - .42 * l * math.sin(c)); d.polygon([(u, v), (m[0] + nx, m[1] + ny), e, (m[0] - nx, m[1] - ny)], fill=col)
    d.line([q[:2] for q in P], fill=rib or col, width=max(1, round(L * .012)))


def wallpaper():
    """Ferns on cream, the size that repeats every 90 cm."""
    N = 2048; im = Image.new('RGB', (N, N), (240, 231, 206)); d = ImageDraw.Draw(im); R = random.Random(4); A = []
    for j in range(4):
        for i in range(4): A.append(((i + .5 * (j % 2) + .12 * R.uniform(-1, 1)) * N / 4, (j + .75) * N / 4, math.pi / 2 + (.42 if (i + j) % 2 else -.42), R))
    for c, L, o in (((214, 212, 176), 520, 110), ((166, 186, 138), 430, 0)):
        for x, y, a, _ in A:
            x += o; y += o * .8
            for dx in (-N, 0, N):
                for dy in (-N, 0, N):
                    if -L < x + dx < N + L and -L < y + dy < N + L: frond(d, x + dx, y + dy, a if o == 0 else math.pi - a, L, c, 17, .55 if a > math.pi / 2 else -.55, .25, lerp(c, (110, 130, 90), .35))
    for x, y, a, _ in A:
        for k in range(5):
            q, r = k * 1.257 + x, 13 if k else 13; u, v = (x + N / 8 + 22 * math.cos(q)) % N, (y - N / 8 + 22 * math.sin(q)) % N; d.ellipse((u - r, v - r, u + r, v + r), fill=(214, 140, 92))
        d.ellipse(((x + N / 8) % N - 10, (y - N / 8) % N - 10, (x + N / 8) % N + 10, (y - N / 8) % N + 10), fill=(240, 196, 92))
    im = im.filter(ImageFilter.GaussianBlur(.8)); n = np.random.default_rng(1).normal(0, 2.4, (N, N, 1)); Image.fromarray((np.asarray(im, 'f4') + n).clip(0, 255).astype('u1')).save(f'{G}/dino_fern.jpg', quality=94)


def island():
    """The chart on the wall by the way in."""
    W, H = 2048, 1365; y, x = np.mgrid[0:H, 0:W].astype('f4'); u, v = (x - W * .50) / (W * .40), (y - H * .54) / (H * .40); n = fbm(x / 210 + 3, y / 210 + 8, 9, 6) - .5; r = np.hypot(u, v * 1.05) + n * .62 - .10 * np.cos(3 * np.arctan2(v, u) + .6); land = r < .93; h = np.clip(1 - r, 0, 1); vx, vy = W * .62, H * .42; cone = np.clip(1 - np.hypot(x - vx, y - vy) / 250, 0, 1); z = h * .7 + cone * .9 + (fbm(x / 60, y / 60, 5, 5) - .5) * .25; gy, gx = np.gradient(z * 110); sh = np.clip(.80 + (gx * -.5 + gy * -.7) * .55, .45, 1.35)[..., None]; sea = np.array((112, 178, 178), 'f4') + (fbm(x / 120, y / 40, 2, 4)[..., None] - .5) * 26; deep = np.clip((r - .93) / .5, 0, 1)[..., None]; sea = sea * (1 - deep) + np.array((58, 128, 138), 'f4') * deep
    for k in (.965, 1.01, 1.07): sea += (np.abs(r - k) < .006)[..., None] * 40
    c = np.zeros((H, W, 3), 'f4'); c[:] = (196, 190, 120); q = np.clip((h - .06) * 9, 0, 1)[..., None]; c = c * (1 - q) + np.array((120, 156, 84)) * q; q = np.clip((h - .35) * 3.5, 0, 1)[..., None]; c = c * (1 - q) + np.array((72, 118, 66)) * q; q = np.clip((cone - .35) * 3, 0, 1)[..., None]; c = c * (1 - q) + np.array((164, 120, 92)) * q; lake = np.hypot((x - W * .40) / 120, (y - H * .60) / 62) + n * .5 < 1; c[lake] = (92, 168, 176); sh[lake] = 1; a = np.where(land[..., None], c * sh, sea); q = np.hypot((x - W / 2) / W, (y - H / 2) / H)[..., None]; a = a * (1 - np.clip(q - .42, 0, 1) * .9); im = Image.fromarray(a.clip(0, 255).astype('u1')); d = ImageDraw.Draw(im); R = random.Random(2)
    for i in range(1500):
        X, Y = R.randrange(60, W - 60), R.randrange(60, H - 60)
        if .12 < h[Y, X] and cone[Y, X] < .3 and not lake[Y, X] and fbm(np.array([X / 90.]), np.array([Y / 90.]), 7, 3)[0] > .47: s = R.uniform(7, 12); d.ellipse((X - s, Y - s, X + s, Y + s * .8), fill=(44, 92, 52)); d.ellipse((X - s * .7, Y - s, X + s * .5, Y + s * .1), fill=(88, 138, 70))
    P = [(.24, .70), (.30, .64), (.34, .70), (.41, .73), (.50, .69), (.56, .60)]; L = [(W * a_, H * b) for a_, b in P]
    for a_, b in zip(L, L[1:]):
        k = int(math.dist(a_, b) / 26)
        for i in range(k): t0, t1 = i / k, (i + .55) / k; d.line([tuple(p + (q_ - p) * t for p, q_ in zip(a_, b)) for t in (t0, t1)], fill=(250, 236, 200), width=7)
    for kind, a_, b, w, col in (('long', .405, .555, 150, (110, 128, 140)), ('horn', .30, .40, 130, (176, 110, 70)), ('plate', .58, .80, 130, (150, 120, 60)), ('duck', .72, .66, 130, (90, 130, 100))): beast(im, kind, W * a_, H * b, w, col)
    f1, f2, f3 = font('Cinzel', 92), font('Cinzel', 34), font('CormorantGaramond', 46); lab = lambda t, a_, b, f, col=CREAM: [d.text((W * a_ + o, H * b + p), t, font=f, fill=(20, 40, 40) if (o or p) else col, anchor='mm') for o, p in ((3, 3), (-2, 2), (2, -2), (0, 0))]
    lab('FERNHOLLOW ISLAND', .5, .085, f1); lab('SLEEPY PEAK', .62, .245, f2); lab('LONG-NECK LAGOON', .40, .665, f2); lab('THE STATION', .235, .745, f2); lab('TREETOP LODGE', .575, .565, f2); lab('please keep to the path', .5, .945, f3)
    for a_, b in ((.24, .70), (.56, .60)): X, Y = W * a_, H * b; d.ellipse((X - 15, Y - 15, X + 15, Y + 15), fill=RUST, outline=CREAM, width=5)
    X, Y = W * .90, H * .80; [d.polygon([(X, Y), (X + r_ * math.cos(t - .22) * .28, Y + r_ * math.sin(t - .22) * .28), (X + r_ * math.cos(t), Y + r_ * math.sin(t)), (X + r_ * math.cos(t + .22) * .28, Y + r_ * math.sin(t + .22) * .28)], fill=CREAM if i % 2 == 0 else SAND) for i, t in enumerate(np.arange(8) * math.pi / 4) for r_ in ((96,) if i % 2 == 0 else (60,))]; d.text((X, Y - 122), 'N', font=font('Cinzel', 44), fill=CREAM, anchor='mm'); d.rectangle((14, 14, W - 15, H - 15), outline=CREAM, width=6); d.rectangle((28, 28, W - 29, H - 29), outline=CREAM, width=2); im.save(f'{G}/dino_map.jpg', quality=94)


def posters():
    """Three posters side by side, each three across to four down."""
    w, h = 820, 1100; out = Image.new('RGB', (w * 3, h)); S = [('long', 'THE LONG-NECK', 'Eats all day. Never looks down.', (236, 200, 128), (226, 138, 76), (76, 116, 128), (150, 176, 176)), ('horn', 'THE THREE-HORN', 'Gentle, if you let it go first.', (164, 210, 196), (64, 138, 128), (190, 108, 62), (230, 168, 110)), ('plate', 'THE PLATED ONE', 'It is not thinking about anything.', (248, 212, 170), (200, 90, 62), (98, 122, 66), (160, 176, 100))]
    for i, (k, t, s, a, b, c, sp) in enumerate(S):
        yy = np.linspace(0, 1, h)[:, None, None]; im = Image.fromarray((np.array(a) * (1 - yy) + np.array(b) * yy * np.ones((h, w, 3))).clip(0, 255).astype('u1')); d = ImageDraw.Draw(im); R = random.Random(i + 5); d.ellipse((w * .30, h * .16, w * .70, h * .16 + w * .40), fill=lerp(a, (255, 255, 240), .6))
        for q, (f, col) in enumerate(((.50, lerp(b, a, .55)), (.58, lerp(b, a, .25)), (.66, lerp(b, INK, .25)))): d.polygon([(0, h)] + [(x, h * (f + .035 * math.sin(x / (90 + 30 * q) + q * 2 + i) + .014 * math.sin(x / 31 + q))) for x in range(0, w + 20, 20)] + [(w, h)], fill=col)
        for q in range(9): x = R.uniform(0, w); frond(d, x, h * .80, math.pi / 2 + R.uniform(-.9, .9), R.uniform(120, 230), lerp(b, INK, .45), 13, R.uniform(-.8, .8))
        beast(im, k, w * .5, h * .775, w * .84, c, None, sp, i == 1, i); d = ImageDraw.Draw(im)
        for q in range(16): x = w * (q + .5) / 16; frond(d, x, h * .84, math.pi / 2 + R.uniform(-.7, .7), R.uniform(70, 130), lerp(DEEP, LEAF, R.uniform(.1, .7)), 11, R.uniform(-.8, .8))
        d.rectangle((0, h * .825, w, h), fill=DEEP); d.text((w / 2, h * .885), t, font=fit('Cinzel', t, w * .84, 78), fill=CREAM, anchor='mm'); d.text((w / 2, h * .948), s, font=fit('CormorantGaramond', s, w * .84, 46), fill=AMBER, anchor='mm'); d.rectangle((16, 16, w - 17, h - 17), outline=CREAM, width=7); out.paste(im, (w * i, 0))
    a = np.asarray(out.filter(ImageFilter.GaussianBlur(.6)), 'f4') + np.random.default_rng(3).normal(0, 3, (h, w * 3, 1)); Image.fromarray(a.clip(0, 255).astype('u1')).save(f'{G}/dino_posters.jpg', quality=94)


def notices():
    """Six little enamel signs, two across and three down, each 2.5 to 1."""
    w, h = 1000, 400; out = Image.new('RGB', (w * 2, h * 3)); T = [('PLEASE DO NOT', 'SIT ON THE EGGS', TEAL), ('QUIET PLEASE', 'SOMEBODY IS HATCHING', RUST), ('DID YOU SHUT', 'THE GATE?', DEEP), ('TODAY FOR LUNCH', 'LEAVES', (70, 110, 50)), ('DAYS SINCE WE LOST', 'THE LADDER: 0', (40, 84, 120)), ('MIND THE TORTOISE', 'SHE WILL NOT MIND YOU', (150, 92, 34))]
    for i, (a, b, c) in enumerate(T):
        im = Image.new('RGB', (w, h), c); d = ImageDraw.Draw(im); d.rounded_rectangle((18, 18, w - 19, h - 19), 30, outline=CREAM, width=8); d.text((w / 2, h * .33), a, font=fit('Cinzel', a, w * .80, 74), fill=AMBER if c != (150, 92, 34) else CREAM, anchor='mm'); d.text((w / 2, h * .66), b, font=fit('Cinzel', b, w * .84, 104), fill=CREAM, anchor='mm')
        for x in (52, w - 52):
            for y in (52, h - 52): d.ellipse((x - 11, y - 11, x + 11, y + 11), fill=(226, 206, 160))
        out.paste(im, ((i % 2) * w, (i // 2) * h))
    out.save(f'{G}/dino_notices.jpg', quality=94)


def board():
    """The long sign over the gate."""
    W, H = 2048, 384; a = np.zeros((H, W, 3), 'f4'); a[:] = DEEP; y, x = np.mgrid[0:H, 0:W]; a *= (1.25 - .5 * np.hypot((x - W / 2) / W, (y - H / 2) / H * .5))[..., None]; im = Image.fromarray(a.clip(0, 255).astype('u1')); d = ImageDraw.Draw(im); d.rectangle((20, 20, W - 21, H - 21), outline=AMBER, width=9); d.rectangle((38, 38, W - 39, H - 39), outline=AMBER, width=3); d.text((W / 2, H * .42), 'FERNHOLLOW ISLAND', font=fit('Cinzel', 'FERNHOLLOW ISLAND', W * .66, 150), fill=CREAM, anchor='mm'); d.text((W / 2, H * .74), 'FIELD STATION   ·   SINCE A VERY LONG TIME AGO', font=font('Cinzel', 46), fill=AMBER, anchor='mm')
    for s in (-1, 1): beast(im, 'long' if s < 0 else 'horn', W / 2 + s * W * .415, H * .80, 250, (150, 176, 160), None, None, s < 0)
    im.save(f'{G}/dino_sign.jpg', quality=95)


def rug():
    """A round rug with an ammonite woven into it."""
    N = 2048; y, x = np.mgrid[0:N, 0:N].astype('f4'); u, v = (x - N / 2) / (N / 2), (y - N / 2) / (N / 2); r = np.hypot(u, v); t = np.arctan2(v, u); a = np.zeros((N, N, 3), 'f4'); a[:] = (34, 92, 84); ring = lambda lo, hi, c: np.where(((r > lo) & (r < hi))[..., None], np.array(c, 'f4'), a)
    for lo, hi, c in ((.97, 2, (70, 40, 26)), (.90, .97, (226, 168, 84)), (.80, .90, (150, 60, 38)), (.78, .80, (240, 224, 184))): a = ring(lo, hi, c)
    zig = np.abs(((t / (2 * np.pi) * 44) % 1) - .5) * 2; a = np.where(((r > .815) & (r < .885) & (np.abs((r - .85) / .035) < zig))[..., None], np.array((240, 206, 130), 'f4'), a); k = .215; turn = (np.log(np.maximum(r, 1e-3) / .70) / k - t) / (2 * np.pi); arm = turn - np.floor(turn); inside = r < .70 * np.exp(k * ((t % (2 * np.pi)) - 2 * np.pi)) * 1.9; body = (r < .72) & (r > .012); rib = np.abs((((np.log(np.maximum(r, 1e-3)) * 3.2 + t * 6.0)) % 1) - .5) * 2; c = np.array((232, 198, 142), 'f4') * (1 - .34 * (rib > .78))[..., None]; c = c * (1 - .62 * np.clip((np.abs(arm - .5) - .40) * 11, 0, 1))[..., None]; a = np.where(body[..., None], c, a)
    w = 1 + .05 * np.sin(y * math.pi / 2) * np.sin(x * math.pi / 2) + np.random.default_rng(2).normal(0, .035, (N, N)); Image.fromarray((a * w[..., None]).clip(0, 255).astype('u1')).filter(ImageFilter.GaussianBlur(.7)).save(f'{G}/dino_rug.jpg', quality=93)


def bone():
    """Old brown bone, a picture that repeats."""
    N = 1024; x = np.arange(N) / N * 8; g = np.zeros((N, N), 'f4')
    for k, a in ((1, .5), (2, .3), (5, .2)): T = np.random.default_rng(k).random((8 * k, 8 * k)).astype('f4'); g += a * np.asarray(Image.fromarray(np.tile(T, (3, 3))).resize((N * 3, N * 3), Image.BICUBIC))[N:2 * N, N:2 * N]
    a = np.array((222, 198, 156), 'f4') * (.72 + .5 * g)[..., None]; T = np.random.default_rng(9).random((64, 10)).astype('f4'); s = np.asarray(Image.fromarray(np.tile(T, (3, 3))).resize((N * 3, N * 3), Image.BICUBIC))[N:2 * N, N:2 * N]; a *= (1 - .30 * np.clip((.16 - np.abs(s - .5) * 2) * 6, 0, 1) * (g > .47))[..., None]; Image.fromarray((a + np.random.default_rng(3).normal(0, 3, (N, N, 1))).clip(0, 255).astype('u1')).save(f'{G}/dino_bone.jpg', quality=92)


LAYERS = ((196, 150, 96), (138, 88, 62), (214, 184, 136), (110, 118, 112), (182, 104, 66), (160, 150, 118), (86, 78, 84), (224, 160, 84))


def cliff():
    """A wall of rock in bands, with things asleep in it. 2.9 m across and 2.7 m high."""
    W, H = 2048, 1907; y, x = np.mgrid[0:H, 0:W].astype('f4'); wob = (fbm(x / 420, y / 900, 11, 5) - .5) * 190 + (fbm(x / 90, y / 200, 12, 4) - .5) * 34; v = y + wob; edges_ = np.cumsum([0, 210, 170, 250, 130, 260, 220, 190, 260, 400]); a = np.zeros((H, W, 3), 'f4'); g = fbm(x / 26, y / 14, 13, 5); f = fbm(x / 7, y / 5, 14, 3)
    for i, c in enumerate(LAYERS + (LAYERS[0],)): m = v > edges_[i] if i else np.ones_like(v, bool); a = np.where(m[..., None], np.array(c, 'f4') * (.68 + .42 * g + .22 * f)[..., None], a)
    for e in edges_[1:]: d = np.abs(v - e); a *= (1 - .45 * np.exp(-(d / 5) ** 2))[..., None]
    a *= (1 - .25 * np.clip((fbm(x / 160, y / 16, 15, 4) - .60) * 8, 0, 1))[..., None]; im = Image.fromarray(a.clip(0, 255).astype('u1')); lay = Image.new('L', (W, H), 0); d = ImageDraw.Draw(lay); R = random.Random(12)
    def snail(X, Y, r, t0): P = [(X + r * math.exp(-.20 * q) * math.cos(q + t0), Y + r * math.exp(-.20 * q) * math.sin(q + t0)) for q in np.linspace(0, 16, 200)]; [d.line([P[i], P[i + 1]], fill=230, width=max(2, round(r * .11 * math.exp(-.08 * i * .08)))) for i in range(199)]; [d.line([P[i], (X + (P[i][0] - X) * .60, Y + (P[i][1] - Y) * .60)], fill=170, width=3) for i in range(0, 130, 5)]
    for X, Y, r in ((330, 470, 84), (1620, 1010, 110), (760, 1480, 70), (1250, 250, 60), (1840, 1640, 90), (210, 1240, 64)): snail(X, Y, r, R.uniform(0, 6))
    def fish(X, Y, L, s):
        d.line([(X, Y), (X + s * L, Y)], fill=230, width=7); [d.line([(X + s * L * t, Y), (X + s * L * (t + .05), Y + q * L * .19 * math.sin(math.pi * (t + .12)))], fill=200, width=4) for t in np.linspace(.12, .86, 15) for q in (-1, 1)]; d.polygon([(X, Y - L * .07), (X - s * L * .20, Y), (X, Y + L * .07)], fill=230); d.polygon([(X + s * L, Y), (X + s * L * 1.16, Y - L * .14), (X + s * L * 1.10, Y), (X + s * L * 1.16, Y + L * .14)], fill=210)
    fish(1300, 700, 330, 1); fish(620, 860, 250, -1); fish(1020, 1700, 300, 1); k = Image.new('RGB', (W, H), (238, 222, 184)); s = lay.filter(ImageFilter.GaussianBlur(1.3)); dark = Image.new('RGB', (W, H), (60, 40, 28)); sh = Image.new('L', (W, H), 0); sh.paste(lay, (5, 7)); im.paste(dark, (0, 0), sh.filter(ImageFilter.GaussianBlur(5)).point(lambda q: q * .75)); im.paste(k, (0, 0), s.point(lambda q: q * .88)); im.save(f'{G}/dino_cliff.jpg', quality=92)


def egg():
    """Speckled shell, once round and pole to pole."""
    W, H = 1024, 512; y, x = np.mgrid[0:H, 0:W].astype('f4'); a = np.zeros((H, W, 3), 'f4'); a[:] = (236, 224, 196); a *= (.94 + .10 * fbm(x / 90, y / 90, 3, 4))[..., None]; im = Image.fromarray(a.clip(0, 255).astype('u1')); d = ImageDraw.Draw(im); R = random.Random(8)
    for i in range(620):
        X, Y = R.uniform(0, W), R.uniform(0, H); r = R.choice((3, 4, 5, 7, 12)) * R.uniform(.7, 1.2); c = R.choice(((72, 138, 134), (54, 104, 110), (112, 160, 148), (166, 118, 78))); st = 1 / max(.28, math.sin(math.pi * Y / H))
        for dx in (-W, 0, W): d.ellipse((X + dx - r * st, Y - r, X + dx + r * st, Y + r), fill=c)
    im.filter(ImageFilter.GaussianBlur(.9)).save(f'{G}/dino_egg.jpg', quality=93)


if __name__ == '__main__':
    import sys
    for f in (wallpaper, island, posters, notices, board, rug, bone, cliff, egg):
        if len(sys.argv) < 2 or f.__name__ in sys.argv[1:]: f(); print(f.__name__, flush=True)
