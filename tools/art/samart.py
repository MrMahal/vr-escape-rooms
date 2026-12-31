"""Painted things for the Samurai Castle, all made here: gold-leaf screens, straw mats, raked sand, wave and hemp-leaf cloth, and a mountain at dusk."""
import math, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
A = os.environ['ASSETS']; G = f'{A}/gen'; os.makedirs(G, exist_ok=True); S2 = 2
rng = np.random.default_rng(12)


def noise(w, h, cell, seed=0, wrap=False):
    r = np.random.default_rng(seed); a = r.random((max(2, h // cell + 2), max(2, w // cell + 2)))
    if wrap: a = r.random((max(2, h // cell), max(2, w // cell))); a = np.pad(a, 2, mode='wrap')
    im = Image.fromarray((a * 255).astype('uint8')); k = a.shape
    if wrap: big = im.resize((int(w * k[1] / (k[1] - 4)), int(h * k[0] / (k[0] - 4))), Image.BICUBIC); x = (big.width - w) // 2; y = (big.height - h) // 2; return np.asarray(big.crop((x, y, x + w, y + h)), 'f4') / 255
    return np.asarray(im.resize((w, h), Image.BICUBIC), 'f4') / 255


def cloudy(w, h, cells, seed=0, wrap=False): return sum(noise(w, h, c, seed + i, wrap) * .5 ** i for i, c in enumerate(cells)) / sum(.5 ** i for i in range(len(cells)))
def rgb(a): return Image.fromarray(np.clip(a * 255, 0, 255).astype('uint8'))
def lerp(a, b, t): return a + (b - a) * t


def goldleaf(w, h, seed=0, s=170):
    """Squares of gold leaf, each a little different, with paler overlaps."""
    r = np.random.default_rng(seed); a = np.zeros((h, w, 3), 'f4'); a[:] = (.80, .60, .235)
    for y in range(0, h, s):
        for x in range(0, w, s): a[y:y + s, x:x + s] *= .93 + .13 * r.random()
    for y in range(0, h, s): a[y:y + 4] *= 1.10
    for x in range(0, w, s): a[:, x:x + 4] *= 1.10
    return a * (.90 + .20 * cloudy(w, h, (190, 60, 17), seed + 5))[..., None]


def crane(d, x, y, s, flip=1, col=(246, 243, 234), up=True):
    """A flying crane: neck stretched out in front, legs trailing, both wings up."""
    T = lambda px, py: (x + flip * px * s, y + py * s); P = lambda pts: [T(*q) for q in pts]; dark = (34, 34, 42)
    q2 = lambda a, c, b, n=16: [((1 - t) ** 2 * a[0] + 2 * t * (1 - t) * c[0] + t * t * b[0], (1 - t) ** 2 * a[1] + 2 * t * (1 - t) * c[1] + t * t * b[1]) for t in [i / n for i in range(n + 1)]]
    def wing(root, c1, tip, c2, back, shade):
        lead, trail = q2(root, c1, tip), q2(tip, c2, back); d.polygon(P(lead + trail), fill=shade); m = len(trail) - 1
        for k in range(m):       # long feathers along the trailing edge, black towards the tip
            a, b = trail[k], trail[k + 1]; dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1; nx, ny = dy / L, -dx / L; mid = (back[0] - .2, back[1] - .2); g = 1 if (nx * (a[0] - root[0]) + ny * (a[1] - root[1])) > 0 else -1; f = .16 * (1 - .4 * k / m); c = dark if k < m * .55 else shade
            d.polygon(P([a, b, (b[0] + g * nx * f - .035, b[1] + g * ny * f + .02), (a[0] + g * nx * f * 1.05 - .035, a[1] + g * ny * f * 1.05 + .02)]), fill=c)
    wing((.24, -.08), (.30, -.62), (.78, -.86), (.36, -.44), (.10, -.04), tuple(int(c * .88) for c in col))
    for q in (0, .030): d.line(P([(-.16, .02 + q), (-.72, .10 + q)]), fill=(66, 58, 58), width=max(2, int(.020 * s)))
    d.polygon(P(q2((-.26, .00), (.02, -.20), (.34, -.09)) + q2((.34, -.09), (.12, .17), (-.26, .00))), fill=col); d.line(P(q2((.30, -.08), (.50, -.05), (.66, -.17), 10) + q2((.66, -.17), (.78, -.25), (.92, -.24), 8)), fill=dark, width=max(3, int(.055 * s)), joint='curve')
    hx, hy = T(.93, -.25); r = .046 * s; d.ellipse([hx - r, hy - r, hx + r, hy + r], fill=col); d.pieslice([hx - r, hy - r, hx + r, hy + r], 180, 360, fill=(196, 44, 36)); d.polygon(P([(.96, -.27), (1.14, -.235), (.96, -.225)]), fill=(128, 116, 74))
    wing((.20, -.07), (-.02, -.62), (-.34, -.98), (-.30, -.42), (-.12, -.01), col)


def pine(d, x, y, s, seed=0):
    """An old pine in the painted-screen manner: a twisting trunk and flat green clouds of needles."""
    r = random.Random(seed); px, py, w = x, y, .13 * s; pts = [(px, py)]; pads = []
    for i in range(7): px += s * r.uniform(.05, .20) * (1 if i % 2 else -1); py -= s * .17; pts.append((px, py)); pads.append((px, py)) if i > 1 else None
    for i in range(len(pts) - 1): k = max(3, int(w * (1 - i / 8))); d.line([pts[i], pts[i + 1]], fill=(70, 44, 27), width=k); d.ellipse([pts[i + 1][0] - k / 2, pts[i + 1][1] - k / 2, pts[i + 1][0] + k / 2, pts[i + 1][1] + k / 2], fill=(70, 44, 27))
    for px, py in pads[:]:
        q = r.choice((-1, 1)); ex, ey = px + q * s * r.uniform(.30, .52), py - s * r.uniform(-.02, .10); d.line([(px, py), (ex, ey)], fill=(70, 44, 27), width=max(3, int(w * .38))); pads.append((ex, ey))
    for px, py in sorted(pads, key=lambda p: p[1]):
        L = s * r.uniform(.24, .36)
        for col, dy, k in (((26, 62, 44), .03, 1.0), ((44, 98, 62), 0, .93), ((86, 140, 84), -.018, .72)):
            for j in range(5): cx = px + (j - 2) * L * .40 * k; h = L * (.26 if j in (0, 4) else .36) * k; d.ellipse([cx - L * .34 * k, py + dy * s - h, cx + L * .34 * k, py + dy * s + h * .55], fill=col)
        for j in range(26): a = px + L * r.uniform(-.9, .9); b = py - L * r.uniform(-.05, .30); d.line([(a, b), (a + r.uniform(-5, 5), b - 13)], fill=(150, 186, 112), width=2)


def seigaiha(w, h, r, inks, back):
    """Overlapping waves."""
    im = Image.new('RGB', (w, h), back); d = ImageDraw.Draw(im); rows = int(h / (r / 2)) + 4
    for j in range(rows):
        y = j * r / 2
        for i in range(-1, int(w / (2 * r)) + 2):
            x = i * 2 * r + (r if j % 2 else 0)
            for k, c in enumerate(inks): q = r * (1 - k * .225); d.ellipse([x - q, y - q, x + q, y + q], fill=c)
    return im


def asanoha(w, h, s, ink, back, lw):
    """The hemp-leaf star pattern."""
    im = Image.new('RGB', (w, h), back); d = ImageDraw.Draw(im); H = s * math.sqrt(3) / 2; n = int(h / H) + 3; m = int(w / s) + 3
    for j in range(-1, n):
        for i in range(-1, m):
            x = i * s + (s / 2 if j % 2 else 0); y = j * H; T = [((x, y), (x + s, y), (x + s / 2, y + H)), ((x + s, y), (x + 1.5 * s, y + H), (x + s / 2, y + H))]
            for t in T:
                c = (sum(p[0] for p in t) / 3, sum(p[1] for p in t) / 3)
                for p in t: d.line([p, c], fill=ink, width=lw)
                d.line([*t, t[0]], fill=ink, width=lw)
    return im


def mon(d, x, y, r, ink, back, petals=5):
    """A family crest: blossom in a ring."""
    d.ellipse([x - r, y - r, x + r, y + r], fill=ink); d.ellipse([x - r * .88, y - r * .88, x + r * .88, y + r * .88], fill=back)
    for k in range(petals): a = 2 * math.pi * k / petals - math.pi / 2; q = r * .30; cx, cy = x + r * .44 * math.cos(a), y + r * .44 * math.sin(a); d.ellipse([cx - q, cy - q, cx + q, cy + q], fill=ink); t = r * .82; d.line([(x + r * .30 * math.cos(a), y + r * .30 * math.sin(a)), (x + r * .60 * math.cos(a), y + r * .60 * math.sin(a))], fill=back, width=max(2, int(r * .035)))
    d.ellipse([x - r * .17, y - r * .17, x + r * .17, y + r * .17], fill=back); d.ellipse([x - r * .11, y - r * .11, x + r * .11, y + r * .11], fill=ink)


def sky(w=4096, h=2048):
    """All the way round: a clear dusk, a snowy mountain in the middle, hills fading into mist, and a few lights in the town below. The middle of the picture is due west."""
    yy = np.linspace(90, -90, h)[:, None] * np.ones((1, w)); xx = np.linspace(-180, 180, w)[None, :] * np.ones((h, 1)); a = np.zeros((h, w, 3), 'f4')
    stops = [(-90, (.30, .24, .30)), (-6, (.62, .44, .44)), (0, (1.0, .72, .50)), (7, (1.0, .66, .52)), (18, (.93, .58, .60)), (34, (.62, .50, .68)), (58, (.33, .36, .60)), (90, (.17, .22, .45))]
    for c in range(3): a[..., c] = np.interp(yy, [s[0] for s in stops], [s[1][c] for s in stops])
    glow = np.exp(-((xx + 34) / 34) ** 2 - ((yy - 2) / 14) ** 2); a += glow[..., None] * np.array((.22, .15, .04)); c = cloudy(w, h, (420, 210, 90, 40), 3, True); st = cloudy(w, h, (900, 300, 120), 8, True); band = np.exp(-((yy - 15) / 11) ** 2) + .55 * np.exp(-((yy - 38) / 12) ** 2)
    m = np.clip((c * .5 + st * .5 - .47) * 5, 0, 1) * np.clip(band, 0, 1); a = lerp(a, np.array((1.0, .80, .70)), (m * .55)[..., None])
    stars = np.random.default_rng(4).random((h, w)) > .99985; stars = np.asarray(Image.fromarray((stars * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.1)), 'f4') / 255 * 4; a += (stars * np.clip((yy - 34) / 30, 0, 1))[..., None] * .7
    X = xx[0]; Y = yy[:, 0]
    def ridge(top, col, soft=.10, mist=0.0):
        nonlocal a; t = np.clip((top[None, :] - yy) / soft, 0, 1)[..., None]; col = np.array(col); cc = col[None, None, :] * np.ones((h, w, 1)); f = np.clip((yy - (top[None, :] - 7)) / 7, 0, 1); cc = lerp(np.array((1.0, .76, .62))[None, None, :], cc, (1 - mist * (1 - f))[..., None]); a = lerp(a, cc, t)
    n1 = lambda s, cell: noise(w, 4, cell, s, True)[0] - .5
    ridge(1.2 + 2.4 * n1(21, 420) + 1.0 * n1(22, 130), (.80, .60, .64), mist=.7)
    # the mountain: a long sweeping cone, snow on top, with the light on its left side
    f = np.abs(X) / 40; cone = np.where(f < 1, 17.5 * (1 - f) ** 1.75 / (1 + .10 * (1 - f)), 0); flat_ = np.minimum(cone, 14.6 + .5 * n1(31, 26)); top = flat_ + .16 * n1(32, 40) * (cone > 1); t = np.clip((top[None, :] - yy) / .10, 0, 1); snow_line = 8.6 + 2.6 * np.abs((noise(w, 4, 60, 33, True)[0] - .5) * 2) + 1.4 * n1(34, 22); gully = noise(w, h // 4, 26, 35); gully = np.asarray(Image.fromarray((gully * 255).astype('uint8')).resize((w, h)), 'f4') / 255
    side = 1 / (1 + np.exp(xx / 3.2 + (gully - .5) * 3)); rock = lerp(np.array((.36, .33, .50)), np.array((.66, .47, .52)), side[..., None]); snow = lerp(np.array((.66, .64, .82)), np.array((1.0, .90, .84)), side[..., None]); s = np.clip((yy - snow_line[None, :]) / .5 + (gully - .5) * 1.6, 0, 1); body = lerp(rock, snow, s[..., None]); fog = np.clip(1 - yy / 6.5, 0, 1) ** 1.2; body = lerp(body, np.array((1.0, .74, .60)), (fog * .85)[..., None]); a = lerp(a, body, (t * (cone[None, :] > .05))[..., None])
    ridge(.9 + 2.0 * n1(41, 330) + .9 * n1(42, 90), (.62, .46, .56), mist=.75); ridge(-.6 + 2.4 * n1(43, 260) + 1.0 * n1(44, 70) + .3 * n1(45, 16), (.43, .33, .45), mist=.6); ridge(-3.2 + 2.6 * n1(46, 230) + 1.1 * n1(47, 60) + .5 * n1(48, 12), (.26, .22, .33), mist=.45); ridge(-7.5 + 2.2 * n1(49, 200) + 1.2 * n1(50, 40) + .7 * n1(51, 9), (.15, .14, .22), mist=.25)
    im = rgb(a); d = ImageDraw.Draw(im); r = random.Random(9); y_ = lambda e: int((90 - e) / 180 * h)
    for i in range(420): x = r.randrange(w); e = -9.5 - 11 * r.random() ** 1.5; q = 2 + int(3 * r.random() * (-e / 20)); g = r.random(); d.ellipse([x - q, y_(e) - q, x + q, y_(e) + q], fill=(255, int(190 + 40 * g), int(110 + 60 * g)))
    b = im.filter(ImageFilter.GaussianBlur(9)); q = np.asarray(im, 'f4') / 255; low = np.clip((-8 - yy) / 6, 0, 1)[..., None]; q = q + np.asarray(b, 'f4') / 255 * low * .35; rgb(q).save(f'{G}/sam_sky.jpg', quality=94)


def blossom():
    """Four sprays of cherry blossom with nothing behind them: sunlit, plain, in shade, and one of bamboo leaves."""
    K = 1024; q = K // 2; im = Image.new('RGBA', (K * 2, K * 2), (238, 170, 186, 0)); r = random.Random(17); tones = (((255, 236, 232), (255, 214, 218), (246, 168, 184)), ((250, 214, 222), (242, 186, 200), (222, 138, 162)), ((206, 150, 176), (186, 124, 158), (150, 88, 128)))
    for k, (light, mid, deep) in enumerate(tones):
        t = Image.new('RGBA', (K, K), mid + (0,)); d = ImageDraw.Draw(t)
        for i in range(5): a = r.uniform(0, 6.28); d.line([(q, q), (q + 390 * math.cos(a), q + 390 * math.sin(a))], fill=(84, 52, 48, 255), width=13)
        P = [(q + 395 * math.sqrt(r.random()) * math.cos(a), q + 395 * math.sqrt(r.random()) * math.sin(a), r.uniform(62, 92)) for a in [r.uniform(0, 6.28) for _ in range(64)]]
        for i, (x, y, s) in enumerate(P):
            c = tuple(int(lerp(deep[j], light[j], min(1, .25 + i / len(P) * .9))) for j in range(3)); a0 = r.uniform(0, 6.28); sq = r.uniform(.62, 1)
            for j in range(5):
                a = a0 + j * 2 * math.pi / 5; pt = [(0, 0), (.30, -.24), (.62, -.36), (.92, -.24), (.86, 0), (.92, .24), (.62, .36), (.30, .24)]; e = tuple(int(v * (.93 + .07 * (j % 2))) for v in c)
                Q = [(x + s * (u * math.cos(a) - v * math.sin(a)), y + s * sq * (u * math.sin(a) + v * math.cos(a))) for u, v in pt]; d.polygon(Q, fill=e + (255,)); d.line([(x, y), ((Q[0][0] + Q[4][0]) / 2, (Q[0][1] + Q[4][1]) / 2)], fill=deep + (255,), width=5)
            d.ellipse([x - s * .13, y - s * .13, x + s * .13, y + s * .13], fill=(196, 92, 116, 255)); [d.ellipse([x + s * .30 * math.cos(a0 + g) - 4, y + s * .30 * math.sin(a0 + g) * sq - 4, x + s * .30 * math.cos(a0 + g) + 4, y + s * .30 * math.sin(a0 + g) * sq + 4], fill=(250, 214, 120, 255)) for g in (.6, 1.9, 3.1, 4.4, 5.6)]
        im.paste(t, ((k % 2) * K, (k // 2) * K))
    t = Image.new('RGBA', (K, K), (70, 112, 52, 0)); d = ImageDraw.Draw(t); d.line([(q, K), (q, 90)], fill=(116, 138, 66, 255), width=12)
    for i in range(34): y = 120 + 24 * i; a = -math.pi / 2 + (-1) ** i * r.uniform(.5, 1.5) + r.uniform(-.2, .2); L = r.uniform(230, 400); w = r.uniform(26, 38); c = r.choice(((50, 82, 46), (68, 104, 54), (94, 126, 66), (38, 64, 42))); dx, dy = math.cos(a), math.sin(a); P = [(q, y), (q + dx * L * .35 - dy * w, y + dy * L * .35 + dx * w), (q + dx * L, y + dy * L + L * .12), (q + dx * L * .35 + dy * w, y + dy * L * .35 - dx * w)]; d.polygon(P, fill=c + (255,))
    im.paste(t, (K, K)); a = np.asarray(im).copy(); im = Image.fromarray(a).resize((1024, 1024), Image.LANCZOS); b = np.asarray(im).copy(); solid = b[..., 3] > 110; fill = np.asarray(im.convert('RGBa').filter(ImageFilter.GaussianBlur(14)).convert('RGBA')); b[~solid, :3] = np.where(fill[~solid, 3:4] > 2, fill[~solid, :3], b[~solid, :3]); b[..., 3] = np.where(solid, 255, 0); Image.fromarray(b).save(f'{G}/sam_blossom.png')


def make():
    if os.path.exists(f'{G}/sam_done6'): return
    # straw matting: fine rushes in bands, repeats both ways
    w = 1024; y = np.arange(w)[:, None] * np.ones((1, w)); x = np.arange(w)[None, :] * np.ones((w, 1)); a = np.zeros((w, w, 3), 'f4'); a[:] = (.70, .635, .385); row = (y // 8).astype(int); r = np.random.default_rng(2).random((w // 8, w // 128)); shade = r[row % (w // 8), ((x + (row % 2) * 32) // 128).astype(int) % (w // 128)]; a *= (.86 + .22 * shade)[..., None]; a *= (.80 + .24 * np.sin((y % 8 + .5) / 8 * math.pi))[..., None]; a *= (1 - .17 * np.exp(-(((x + (row % 2) * 16) % 32 - 16) / 2.6) ** 2))[..., None]; a *= (.95 + .10 * cloudy(w, w, (200, 60), 6, True))[..., None]; rgb(a).save(f'{G}/sam_tatami.png')
    # raked sand: straight furrows
    n = cloudy(w, w, (3, 2), 7, True); g = np.sin(y / 32 * 2 * math.pi); a = np.zeros((w, w, 3), 'f4'); a[:] = (.80, .755, .665); a *= (.88 + .12 * g + .20 * (n - .5) + .06 * (cloudy(w, w, (180, 70), 8, True) - .5))[..., None]; rgb(a).save(f'{G}/sam_rake.png'); a[:] = (.80, .755, .665); a *= (.93 + .24 * (n - .5) + .08 * (cloudy(w, w, (180, 70), 9, True) - .5))[..., None]; rgb(a).save(f'{G}/sam_sand.png')
    # moss
    n = cloudy(w, w, (60, 22, 8, 3), 10, True); a = lerp(np.array((.085, .135, .035)), np.array((.33, .43, .115)), np.clip((n - .28) * 2.1, 0, 1)[..., None]); rgb(a).save(f'{G}/sam_moss.png')
    # cloth
    R = 64; seigaiha(1024, 1024, R, ((206, 214, 226), (34, 58, 104), (206, 214, 226), (34, 58, 104)), (34, 58, 104)).save(f'{G}/sam_wave.png'); s = 128; H = s * math.sqrt(3); asanoha(1024, round(H * 5), s, (222, 186, 110), (108, 20, 24), 4).resize((1024, 1024)).save(f'{G}/sam_hemp.png')
    # screens of gold leaf: pines, cranes, mist; the long one is cut into panels by the room
    W, h = 4096, 1536; im = rgb(goldleaf(W, h, 1)); d = ImageDraw.Draw(im); rr = random.Random(5)
    def mist(cx, cy, L, col):
        for k in range(7): x0 = cx + (k - 3) * L * .23 + rr.uniform(-30, 30); q = L * .11 * (1 - abs(k - 3) * .16); d.rounded_rectangle([x0 - L * .22, cy - q + (k % 2) * q * .7, x0 + L * .22, cy + q * .6 + (k % 2) * q * .7], q, fill=col)
    hill = [(0, h)] + [(x, h - 210 - 120 * math.sin(x / 640 + .6) - 50 * math.sin(x / 210)) for x in range(0, W + 40, 40)] + [(W, h)]; d.polygon(hill, fill=(66, 104, 82)); hill = [(0, h)] + [(x, h - 110 - 70 * math.sin(x / 420 + 2) - 26 * math.sin(x / 130)) for x in range(0, W + 40, 40)] + [(W, h)]; d.polygon(hill, fill=(38, 74, 66)); wv = seigaiha(W, 150, 48, ((222, 228, 232), (44, 84, 128), (222, 228, 232), (44, 84, 128)), (44, 84, 128)); im.paste(wv, (0, h - 92))
    d = ImageDraw.Draw(im); sun = (3010, 420, 190); d.ellipse([sun[0] - sun[2], sun[1] - sun[2], sun[0] + sun[2], sun[1] + sun[2]], fill=(196, 58, 40)); [mist(x, y_, L, (232, 190, 96)) for x, y_, L in ((900, 1090, 760), (2200, 1010, 900), (3300, 1130, 700), (1250, 260, 700), (2500, 250, 520), (3900, 300, 520))]; [pine(d, x, h - 170, s, k) for k, (x, s) in enumerate(((420, 900), (1500, 760), (2560, 620), (3720, 960)))]; [crane(d, x, y_, s, f) for x, y_, s, f in ((880, 560, 250, 1), (1260, 760, 190, 1), (2010, 500, 270, 1), (2440, 720, 170, -1), (3330, 700, 230, -1), (150, 330, 170, 1))]
    q = np.asarray(im, 'f4') / 255; q *= (.92 + .16 * cloudy(W, h, (160, 40, 9), 14))[..., None]; rgb(q).save(f'{G}/sam_gold.jpg', quality=93); im = rgb(goldleaf(1024, 1024, 21, 128)); im.save(f'{G}/sam_leaf.png')
    # banners and hanging scrolls
    for k, (back, ink, p) in enumerate((((112, 22, 24), (238, 218, 170), 5), ((26, 44, 92), (236, 230, 214), 6), ((32, 30, 34), (226, 182, 92), 8))): im = Image.new('RGB', (512, 2048), back); d = ImageDraw.Draw(im); mon(d, 256, 420, 190, ink, back, p); [d.rectangle([0, y0, 512, y0 + 26], fill=ink) for y0 in (60, 1900)]; [d.rectangle([0, y0, 512, y0 + 90], fill=ink) for y0 in (820, 980)]; q = np.asarray(im, 'f4') / 255 * (.90 + .16 * cloudy(512, 2048, (70, 9), 30 + k))[..., None]; rgb(q).save(f'{G}/sam_flag{k}.png')
    im = Image.new('RGB', (900, 1800), (238, 229, 206)); d = ImageDraw.Draw(im); L = np.asarray(im, 'f4') / 255 * (.94 + .10 * cloudy(900, 1800, (200, 40, 8), 40))[..., None]; im = rgb(L); d = ImageDraw.Draw(im); d.ellipse([500, 190, 760, 450], fill=(190, 62, 44))
    for k in range(5): x0 = 120 + 95 * k; d.line([(x0, 1800), (x0 + 50 - 14 * k, 1150 - 60 * k), (x0 + 130 - 30 * k, 520 + 50 * k)], fill=(60 + 12 * k, 66 + 12 * k, 62 + 12 * k), width=30 - 4 * k, joint='curve'); [d.polygon([(x0 + 90 - 20 * k, 640 + 70 * k + 120 * j), (x0 + 90 + (-1) ** j * 170, 600 + 70 * k + 120 * j + 80), (x0 + 90 + (-1) ** j * 70, 650 + 70 * k + 120 * j)], fill=(56 + 14 * k, 62 + 14 * k, 58 + 14 * k)) for j in range(5)]
    im.filter(ImageFilter.GaussianBlur(1)).save(f'{G}/sam_scroll.png'); sky(); blossom(); open(f'{G}/sam_done6', 'w').write('ok')


if __name__ == '__main__': make()
