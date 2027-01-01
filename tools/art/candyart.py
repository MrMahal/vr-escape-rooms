"""Painted things for the Sweet Factory: jars of sweets seen through glass, wallpaper, chocolate floor tiles, a street of ice-cream-coloured houses, posters, box lids, factory tiles and signs, lollipop swirls, sprinkles, gingerbread and an evening sky."""
import math, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from santart import fit, speckle, font, cloudy, rgb, lerp, sprig
G = os.environ['ASSETS'] + '/gen'; F = os.environ['FONTS']; Image.MAX_IMAGE_PIXELS = None
ROSE, PINK, CREAM, MINT, TEAL, GOLD, CHOC, INK, PLUM = (206, 54, 98), (246, 164, 184), (255, 244, 226), (120, 204, 176), (22, 104, 96), (236, 188, 92), (70, 32, 18), (58, 22, 32), (82, 26, 62)
SUN = (-.45, .62, .64)


def ball(s, col, shape=None, paint=None, gloss=.9, round_=1.0):
    """One sweet, s pixels across, lit from the upper left. shape(x, y) says how deep inside the outline you are; paint(x, y) gives its colours."""
    k = np.linspace(-1, 1, s * 2); x, y = np.meshgrid(k, -k); d = shape(x, y) if shape else 1 - np.hypot(x, y); h = np.sqrt(np.clip(1 - (1 - np.clip(d, 0, 1) / max(.05, round_)).clip(0, 1) ** 2, 0, 1)); gy, gx = np.gradient(h * s * .55); n = np.stack([-gx, gy, np.ones_like(gx)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True); l = np.clip(n @ np.array(SUN), 0, 1); c = paint(x, y) if paint else np.broadcast_to(np.array(col, 'f4') / 255, x.shape + (3,)); c = c * (.40 + .78 * l[..., None]) + gloss * (np.clip(n @ (np.array(SUN) + (0, 0, 1)) / np.linalg.norm(np.array(SUN) + (0, 0, 1)), 0, 1) ** 46)[..., None]; a = np.clip(d * s * .9, 0, 1)
    return Image.fromarray((np.clip(np.concatenate([c, a[..., None]], -1), 0, 1) * 255).astype('uint8'), 'RGBA').resize((s, s), Image.LANCZOS)


def C(*c): return np.array(c, 'f4') / 255
def mix(m, a, b): return np.where(m[..., None], C(*a), C(*b)).astype('f4')
def oval(a, b): return lambda x, y: 1 - np.hypot(x / a, y / b)
def slab_(a, b, r=.25): return lambda x, y: np.minimum(1, (r - np.hypot(np.maximum(np.abs(x) - a + r, 0), np.maximum(np.abs(y) - b + r, 0))) / r * 1.0)


def kinds(s):
    """The twelve sorts in the shop's jars. Each is a list of pictures to pick from."""
    band = lambda n, t=0: (lambda x, y: np.floor((x + .25 * y * (1 - x * x) + t) * n) % 2 == 0); J = ((232, 54, 76), (252, 176, 36), (88, 190, 92), (70, 142, 226), (150, 92, 214), (250, 236, 220), (244, 120, 168)); pear = lambda x, y: 1 - np.hypot(x / (.66 - .22 * y), (y) / .95)
    return [[ball(s, None, oval(.96, .68), lambda x, y: mix(band(4.2)(x, y), (44, 22, 18), (250, 236, 208)))],
            [ball(s, None, pear, lambda x, y: C(255, 116, 136) * (1 - np.clip(y * 1.6 + .5, 0, 1))[..., None] + C(255, 214, 84) * np.clip(y * 1.6 + .5, 0, 1)[..., None])],
            [ball(s, (252, 160, 196), gloss=.05), ball(s, (250, 176, 206), gloss=.05), ball(s, (190, 222, 250), gloss=.05)],
            [ball(s, None, lambda x, y: np.maximum(slab_(.52, .42)(x, y), np.minimum(1, (np.minimum(.62 * np.abs(x) - .10, 1 - np.abs(x)) - np.abs(y)) * 3) * (np.abs(x) > .45)), lambda x, y: mix(np.abs(x) < .22, (150, 46, 30), (238, 172, 48)) * (1 + .25 * np.sin(y * 24 + x * 16))[..., None])],
            [ball(s, c) for c in J[:6]], [ball(s, None, lambda x, y: 1 - np.hypot(x / .98, y / .60) ** 1.1 - .0 * x, lambda x, y: C(255, 222, 40) * (.92 + .08 * np.cos(y * 12))[..., None])],
            [ball(s, (150, 22, 38)), ball(s, (128, 16, 32))], [ball(s, None, slab_(.90, .74, .5), lambda x, y: mix(np.abs(np.hypot(x, y) - .46) < .09, (196, 240, 222), (250, 252, 250)))],
            [ball(s, c, lambda x, y: 1 - np.hypot(x / .96, (y - .22 * (x * x - .3)) / .56)) for c in J],
            [ball(s, None, slab_(.80, .80, .16), lambda x, y, a=a, b=b: mix(np.abs(y) < .28, a, b), round_=.5) for a, b in (((40, 22, 24), (250, 150, 186)), ((40, 22, 24), (252, 208, 60)), ((250, 244, 232), (40, 22, 24)), ((40, 22, 24), (240, 138, 46)))] + [ball(s, None, None, lambda x, y: mix(np.hypot(x, y) < .42, (40, 22, 24), (104, 168, 232)), gloss=.2)],
            [ball(s, None, slab_(.94, .58, .44), lambda x, y: C(132, 208, 74) * (.90 + .10 * np.cos(x * 20))[..., None])], [ball(s, None, None, lambda x, y: mix(x + .25 * y > 0, (240, 92, 122), (255, 222, 120)))]]


def jars():
    """Twelve jars' worth of sweets, 1024 by 512 each, with the shine of the glass painted over them."""
    w, h = 1024, 512; im = Image.new('RGB', (w * 2, h * 6)); R = random.Random(4)
    for k, L in enumerate(kinds(108)):
        t = Image.new('RGB', (w, h), (72, 34, 34)); big = [q.resize((int(108 * f),) * 2, Image.LANCZOS) for q in L for f in (.94, 1.06)]; P = [(x * 66 + (j % 2) * 33 + R.uniform(-12, 12), 46 + j * 46 + R.uniform(-9, 9)) for j in range(11) for x in range(-1, 17)]; R.shuffle(P); rot = {}
        for n, (x, y) in enumerate(P):
            q = R.randrange(len(big)); a = R.randrange(12) * 30; key = (q, a); s = rot.setdefault(key, big[q].rotate(a, Image.BICUBIC)); sh = Image.new('RGBA', s.size, (30, 8, 14, 0)); sh.putalpha(s.split()[3].filter(ImageFilter.GaussianBlur(5)).point(lambda v: int(v * .5))); o = s.width // 2
            for dx in (0, w, -w):
                if -o < x + dx < w + o: t.paste(sh, (int(x + dx - o + 5), int(y - o + 8)), sh); t.paste(s, (int(x + dx - o), int(y - o)), s)
        a = np.asarray(t, 'f4') / 255; yy, xx = np.mgrid[0:h, 0:w].astype('f4'); top = np.clip((58 - yy) / 26, 0, 1)[..., None]; a = a * (1 - top * .74) + np.array((.96, .90, .88)) * top * .74      # the empty neck
        for c0, wd, am in ((.14, .018, .55), (.19, .006, .40), (.64, .018, .55), (.69, .006, .40), (.42, .05, .10), (.92, .05, .10)): g = np.exp(-((xx / w - c0) / wd) ** 2) * am * np.clip((h - 18 - yy) / 60, 0, 1) * np.clip((yy - 12) / 40, 0, 1); a = a * (1 - g[..., None]) + g[..., None]
        im.paste(rgb(a * (1 - .25 * np.clip((yy - h + 46) / 46, 0, 1))[..., None]), ((k % 2) * w, (k // 2) * h))
    im.save(f'{G}/candy_jars.jpg', quality=93)


def heaps():
    """The same sweets from straight above, as a heap: four sorts to a picture, for trays and dishes."""
    im = Image.new('RGB', (1024, 1024)); R = random.Random(9)
    for k, i in enumerate((4, 8, 9, 2)):
        L = kinds(92)[i]; t = Image.new('RGB', (512, 512), (80, 36, 36)); P = [(x * 52 + (j % 2) * 26 + R.uniform(-9, 9), j * 40 + R.uniform(-9, 9)) for j in range(-1, 15) for x in range(-1, 12)]; R.shuffle(P)
        for x, y in P: s = R.choice(L).rotate(R.randrange(360), Image.BICUBIC); t.paste(Image.new('RGB', s.size, (60, 22, 28)), (int(x - 42), int(y - 40)), s.split()[3].filter(ImageFilter.GaussianBlur(4)).point(lambda v: int(v * .45))); t.paste(s, (int(x - 46), int(y - 46)), s)
        im.paste(t, ((k % 2) * 512, (k // 2) * 512))
    im.save(f'{G}/candy_heaps.jpg', quality=92)


def wrapped(d, x, y, s, col, rot=0, line=(150, 40, 66)):
    """A boiled sweet in a twist of paper."""
    c, n = math.cos(rot), math.sin(rot); T = lambda L: [(x + (a * c - b * n) * s, y + (a * n + b * c) * s) for a, b in L]
    for q in (-1, 1): d.polygon(T([(q * .24, 0), (q * .58, -.24), (q * .52, 0), (q * .58, .24)]), fill=col, outline=line)
    E = [(.30 * math.cos(t), .23 * math.sin(t)) for t in np.linspace(0, 6.28, 40)]; d.polygon(T(E), fill=col, outline=line); [d.line(T([(a, -.20), (a + .07, .20)]), fill=CREAM, width=max(1, int(s * .05))) for a in (-.14, 0, .12)]; d.polygon(T([(-.14, -.13), (-.02, -.17), (-.02, -.13), (-.13, -.09)]), fill=(255, 255, 255))


def paper():
    """Shop wallpaper: wide pink and cream stripes with a thin gold line, and little wrapped sweets up the cream ones."""
    n = 1024; im = Image.new('RGB', (n, n), (252, 236, 218)); d = ImageDraw.Draw(im)
    for i in range(2):
        x = i * 512; d.rectangle([x, 0, x + 232, n], fill=(238, 158, 176)); d.rectangle([x + 14, 0, x + 22, n], fill=(250, 214, 214)); d.rectangle([x + 210, 0, x + 218, n], fill=(250, 214, 214)); [d.rectangle([x + q, 0, x + q + 5, n], fill=(214, 168, 92)) for q in (238, 501)]
        for j in range(4): wrapped(d, x + 372, j * 256 + (64 if i else 192), 106, (226, 92, 122) if (i + j) % 2 else (104, 190, 164), -.5 if (i + j) % 2 else .5, (150, 92, 96)); [d.ellipse([x + 372 - r, j * 256 + (192 if i else 64) - r, x + 372 + r, j * 256 + (192 if i else 64) + r], fill=c) for r, c in ((15, (214, 168, 92)), (9, (252, 236, 218)))]
    speckle(im, .07, 5, (200, 60, 12)).save(f'{G}/candy_paper.jpg', quality=92)


def floor():
    """Chocolate floor tiles: dark ones and white ones, each with a raised edge like a square broken off a bar."""
    n = 2048; k = 4; s = n // k; im = Image.new('RGB', (n, n), (44, 20, 14)); d = ImageDraw.Draw(im); R = random.Random(2)
    for i in range(k):
        for j in range(k):
            dark = (i + j) % 2; b = np.array((98, 50, 30) if dark else (244, 226, 196)) * R.uniform(.95, 1.04); x, y = i * s, j * s; q = lambda f: tuple(int(min(255, v * f)) for v in b); d.rectangle([x + 5, y + 5, x + s - 6, y + s - 6], fill=q(1)); m = 40; A, B = x + 5, y + 5; C_, D_ = x + s - 6, y + s - 6
            d.polygon([(A, B), (C_, B), (C_ - m, B + m), (A + m, B + m)], fill=q(1.20 if dark else 1.05)); d.polygon([(A, B), (A + m, B + m), (A + m, D_ - m), (A, D_)], fill=q(1.10 if dark else 1.02)); d.polygon([(C_, B), (C_, D_), (C_ - m, D_ - m), (C_ - m, B + m)], fill=q(.84 if dark else .90)); d.polygon([(A, D_), (C_, D_), (C_ - m, D_ - m), (A + m, D_ - m)], fill=q(.72 if dark else .84))
    im = im.filter(ImageFilter.GaussianBlur(1.2)); speckle(im, .13, 7, (420, 130, 40, 9)).save(f'{G}/candy_floor.jpg', quality=92)


def tin():
    """Pressed tin for the ceiling, painted the colour of vanilla ice cream."""
    a = np.asarray(Image.open(f'{G}/west_tin.jpg').convert('L'), 'f4') / 255; a = a / a.mean(); rgb(np.clip(a, 0, 1.25)[..., None] * np.array((.885, .800, .700))).save(f'{G}/candy_tin.jpg', quality=92)


def rock(d, x0, y0, x1, y1, n, a=(232, 74, 112), b=(255, 250, 242), lean=1.0):
    """A straight piece of seaside rock, striped on the slant."""
    w, h = x1 - x0, y1 - y0; hz = w > h; L, T = (w, h) if hz else (h, w); t = Image.new('RGB', (int(L), int(T)), b); q = ImageDraw.Draw(t); p = L / n
    for i in range(-2, n + 2): q.polygon([(i * p, T), (i * p + p * .5, T), (i * p + p * .5 + T * lean, 0), (i * p + T * lean, 0)], fill=a)
    g = np.asarray(t, 'f4') / 255 * (.72 + .36 * np.sin(np.linspace(.35, 2.9, int(T))))[:, None, None]; t = rgb(g); d._image.paste(t if hz else t.rotate(90, expand=True), (int(x0), int(y0)))


def sign():
    """The name over the door to the works. 2.60 by .46 metres."""
    w, h = 3640, 644; im = Image.new('RGB', (w, h), ROSE); a = np.asarray(im, 'f4') / 255; yy = np.linspace(0, 1, h)[:, None, None]; im = rgb(a * (1.10 - .34 * yy)); d = ImageDraw.Draw(im); t = 46; [rock(d, *b, n) for b, n in (((0, 0, w, t), 52), ((0, h - t, w, h), 52), ((0, t, t, h - t), 8), ((w - t, t, w, h - t), 8))]; d.rectangle([t + 16, t + 16, w - t - 16, h - t - 16], outline=GOLD, width=9)
    for o, c in (((10, 12), (86, 12, 36)), ((0, 0), (255, 224, 150))): fit(d, w / 2 + o[0], h * .46 + o[1], "BUTTERWORTH'S", 330, c, w * .84)
    fit(d, w / 2, h * .805, 'SWEETS · CHOCOLATE · ROCK · SINCE 1899', 84, CREAM, w * .7); [wrapped(d, x, h * .46, 200, c, r) for x, c, r in ((w * .055, (104, 200, 170), .6), (w * .945, (250, 200, 90), -.6))]; im.save(f'{G}/candy_sign.jpg', quality=94)


def street():
    """A terrace of ice-cream-coloured houses at the end of a summer's day. 15 by 8.5 metres, with nothing above the roofs."""
    u = 300; w, h = 15 * u, int(8.5 * u); im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); R = random.Random(12); Y = lambda z: h - z * u; W_ = (255, 250, 240); cols = ((250, 196, 200), (190, 226, 206), (255, 232, 176), (196, 208, 240), (248, 206, 168), (226, 198, 232), (206, 234, 232)); doors = ((34, 104, 98), (178, 44, 76), (52, 76, 140), (190, 84, 40), (70, 50, 96), (28, 92, 68), (196, 60, 60)); x = 0
    def rc(a, b, z0, z1, c, e=.02): d.rectangle([a * u, Y(z1), b * u, Y(z0)], fill=c + (255,)); d.rectangle([a * u, Y(z0 + e), b * u, Y(z0)], fill=tuple(int(v * .78) for v in c) + (255,)); d.rectangle([(b - e) * u, Y(z1), b * u, Y(z0)], fill=tuple(int(v * .86) for v in c) + (255,))
    def win(cx, z, a, b, lit_):
        rc(cx - a / 2 - .06, cx + a / 2 + .06, z - .06, z + b + .06, W_); c0, c1 = ((255, 236, 170), (250, 178, 84)) if lit_ else ((196, 190, 214), (120, 128, 168)); n = int(b * u); [d.line([((cx - a / 2) * u, Y(z + b) + i), ((cx + a / 2) * u, Y(z + b) + i)], fill=tuple(int(lerp(p, q, i / n)) for p, q in zip(c0, c1)) + (255,)) for i in range(n)]
        for s in (-1, 1): d.polygon([((cx + s * a / 2) * u, Y(z + b)), ((cx + s * a * .10) * u, Y(z + b)), ((cx + s * a * .40) * u, Y(z + b * .35)), ((cx + s * a / 2) * u, Y(z + b * .25))], fill=(255, 250, 240, 235) if lit_ else (214, 206, 224, 255))
        rc(cx - .018, cx + .018, z, z + b, W_, .006); rc(cx - a / 2, cx + a / 2, z + b * .52, z + b * .52 + .036, W_, .006); rc(cx - a / 2 - .12, cx + a / 2 + .12, z - .13, z - .06, W_); rc(cx - a / 2 - .10, cx + a / 2 + .10, z + b + .06, z + b + .15, W_)
    for i in range(7):
        a = 15 / 7; c = cols[i]; top = 5.55 + (.0, .35, -.15, .25, .0, .4, -.1)[i]; cx = x + a / 2; d.rectangle([x * u, Y(top), (x + a) * u, h], fill=c + (255,)); [d.line([(x * u, Y(z)), ((x + a) * u, Y(z))], fill=tuple(int(v * .955) for v in c) + (255,), width=3) for z in np.arange(.2, top, .17)]
        d.polygon([((x - .05) * u, Y(top)), ((x + a + .05) * u, Y(top)), ((cx + .18) * u, Y(top + 1.35)), ((cx - .18) * u, Y(top + 1.35))], fill=(150, 92, 98, 255) if i % 2 else (120, 98, 122, 255)); [d.line([((x - .05 + (a / 2 - .13) * t) * u, Y(top + 1.35 * t)), ((x + a + .05 - (a / 2 - .13) * t) * u, Y(top + 1.35 * t))], fill=(98, 60, 72, 255), width=4) for t in np.arange(.06, 1, .085)]
        chx = x + a * (.16 if i % 2 else .82); rc(chx - .17, chx + .17, top + .5, top + 1.72, (186, 110, 100)); rc(chx - .21, chx + .21, top + 1.66, top + 1.78, (210, 140, 124)); [rc(chx + q - .05, chx + q + .05, top + 1.78, top + 1.98, (206, 128, 96)) for q in (-.09, .09)]; rc(x - .02, x + a + .02, top - .10, top + .05, W_); rc(x, x + .07, 0, top - .1, tuple(min(255, int(v * 1.06)) for v in c)); rc(cx - .30, cx + .30, top + .12, top + .95, c); win(cx, top + .26, .36, .50, R.random() < .6); d.polygon([((cx - .40) * u, Y(top + .92)), ((cx + .40) * u, Y(top + .92)), (cx * u, Y(top + 1.28))], fill=W_ + (255,))
        for q in (-.52, .52): win(cx + q, 3.35, .56, 1.12, R.random() < .55)
        if i in (1, 4):      # a shop with a striped awning
            rc(x + .14, x + a - .14, .0, 2.62, doors[i]); rc(x + .30, x + 1.38, .62, 2.05, (255, 216, 140)); [rc(x + .30 + k * .36 - .015, x + .30 + k * .36 + .015, .62, 2.05, doors[i], .004) for k in range(4)]; [d.ellipse([(x + .36 + k * .17) * u - 20, Y(.90 + .30 * (k % 3)) - 20, (x + .36 + k * .17) * u + 20, Y(.90 + .30 * (k % 3)) + 20], fill=R.choice(((220, 90, 90), (120, 180, 120), (240, 170, 80), (160, 110, 190))) + (255,)) for k in range(6)]; rc(x + 1.50, x + a - .22, .05, 2.05, (255, 232, 180)); rc(x + 1.50, x + a - .22, .05, .9, doors[i]); n = 9; [d.polygon([((x + .05 + k * (a - .1) / n) * u, Y(2.62)), ((x + .05 + (k + 1) * (a - .1) / n) * u, Y(2.62)), ((x - .02 + (k + 1) * (a + .04) / n) * u, Y(2.14)), ((x - .02 + k * (a + .04) / n) * u, Y(2.14))], fill=((232, 90, 120) if i == 1 else (70, 160, 140)) + (255,) if k % 2 else W_ + (255,)) for k in range(n)]; rc(x + .1, x + a - .1, 2.66, 3.04, PLUM if i == 1 else TEAL); fit(d, cx * u, Y(2.84), ('', 'FLOWERS', '', '', 'BOOKS')[i], 76, GOLD + (255,), 1.7 * u)
        else:
            q = -.50 if i % 2 else .50; win(cx - q, 1.05, .74, 1.28, R.random() < .6); rc(cx + q - .42, cx + q + .42, 0, 2.52, W_); rc(cx + q - .33, cx + q + .33, .12, 2.12, doors[i]); [rc(cx + q + e - .11, cx + q + e + .11, z, z + .66, tuple(min(255, int(v * 1.18)) for v in doors[i]), .012) for e in (-.15, .15) for z in (.28, 1.10)]; rc(cx + q - .33, cx + q + .33, 2.16, 2.44, (255, 226, 150)); d.ellipse([(cx + q + .22) * u - 9, Y(1.02) - 9, (cx + q + .22) * u + 9, Y(1.02) + 9], fill=GOLD + (255,)); rc(cx + q - .5, cx + q + .5, 0, .11, (206, 196, 196)); rc(cx - q - .46, cx - q + .46, .72, .92, (150, 90, 66)); [sprig(d, (cx - q - .42 + k * .14) * u, Y(.92), 46, R.uniform(-30, 30), True) for k in range(7)]
        x += a
    for z, sg, n in ((5.1, .40, 46),):      # bunting right along
        P = [(t * 15, z - sg * abs(math.sin(t * math.pi * 3.5)) ** .5 * 0 - sg * 4 * ((t * 3.5) % 1) * (1 - (t * 3.5) % 1)) for t in np.linspace(0, 1, 141)]; d.line([(a * u, Y(b)) for a, b in P], fill=(120, 80, 90, 255), width=6); [d.polygon([((a - .09) * u, Y(b)), ((a + .09) * u, Y(b)), (a * u, Y(b - .22))], fill=((232, 90, 120), (255, 208, 90), (110, 196, 170), (250, 246, 236), (130, 150, 220))[k % 5] + (255,)) for k, (a, b) in enumerate(P[::3])]
    a = np.asarray(im, 'f4') / 255; zz = np.linspace(8.5, 0, h)[:, None, None]; warm = np.array((1.06, .93, .84)) * (1 - zz / 8.5) + np.array((1.10, .96, .90)) * (zz / 8.5); a[..., :3] = a[..., :3] * warm * (.70 + .30 * np.clip(zz / 3.0, 0, 1)) * (1 - .05 + .10 * cloudy(w, h, (500, 160, 40), 6)[..., None]); Image.fromarray((np.clip(a, 0, 1) * 255).astype('uint8'), 'RGBA').save(f'{G}/candy_street.png')


def posters():
    """Three old advertisements, .62 by .84 metres, and two small ones for the works."""
    w, h = 930, 1260
    def base(c0, c1, fr): a = np.zeros((h, w, 3), 'f4'); yy, xx = np.mgrid[0:h, 0:w].astype('f4'); r = np.hypot((xx - w / 2) / w, (yy - h * .52) / h); an = np.arctan2(yy - h * .52, xx - w / 2); ray = (np.floor(an / (2 * math.pi) * 28) % 2)[..., None]; a[:] = C(*c0) * ray + C(*c1) * (1 - ray); a *= (1.06 - .5 * r ** 1.6)[..., None]; im = rgb(a); d = ImageDraw.Draw(im); [d.rectangle([q, q, w - q, h - q], outline=c, width=t) for q, c, t in ((0, fr, 34), (40, GOLD, 7))]; return im, d
    im, d = base((255, 226, 150), (255, 240, 200), TEAL); d.ellipse([190, 300, 740, 850], fill=(255, 250, 236), outline=TEAL, width=14); hb = kinds(300)[0][0]; [im.paste(hb.rotate(r, Image.BICUBIC, expand=True), (x, y), hb.rotate(r, Image.BICUBIC, expand=True)) for x, y, r in ((215, 330, 24), (430, 420, -36), (270, 545, -12))]; fit(d, w / 2, 170, 'HUMBUGS', 190, ROSE, w * .8, stroke=3, sc=(120, 20, 50)); fit(d, w / 2, 950, 'KEEP ONE', 120, TEAL, w * .76); fit(d, w / 2, 1055, 'IN YOUR POCKET', 92, TEAL, w * .76); fit(d, w / 2, 1160, "BUTTERWORTH'S", 62, CHOC, w * .7); speckle(im, .10, 3).save(f'{G}/candy_poster0.jpg', quality=93)
    im, d = base((164, 214, 236), (206, 236, 246), ROSE); d.rectangle([42, 800, w - 42, 1216], fill=(250, 226, 170)); d.rectangle([42, 720, w - 42, 806], fill=(74, 150, 190)); [d.arc([60 + i * 90, 738 + (i % 2) * 20, 150 + i * 90, 774 + (i % 2) * 20], 200, 340, fill=(230, 246, 250), width=5) for i in range(9)]
    for x, r, c in ((300, -16, (232, 74, 112)), (460, 2, (60, 170, 140)), (620, 18, (246, 160, 50))): t = Image.new('RGBA', (120, 620), (0, 0, 0, 0)); q = Image.new('RGB', (100, 600)); rock(ImageDraw.Draw(q), 0, 0, 100, 600, 9, c); t.paste(q, (10, 10)); ImageDraw.Draw(t).rectangle([10, 10, 110, 610], outline=(120, 40, 60, 255), width=4); ImageDraw.Draw(t).ellipse([8, 0, 112, 34], fill=(255, 246, 236, 255), outline=(120, 40, 60, 255), width=4); t = t.rotate(r, Image.BICUBIC, expand=True); im.paste(t, (x - t.width // 2, 620 - t.height // 2), t)
    fit(d, w / 2, 170, 'SEASIDE ROCK', 150, ROSE, w * .84, stroke=3, sc=(120, 20, 50)); fit(d, w / 2, 1000, 'LETTERED', 120, TEAL, w * .76); fit(d, w / 2, 1100, 'ALL THE WAY THROUGH', 80, TEAL, w * .80); speckle(im, .10, 4).save(f'{G}/candy_poster1.jpg', quality=93)
    im, d = base((120, 60, 44), (142, 76, 54), GOLD); s = 118; x0, y0 = w / 2 - 2 * s, 330
    for i in range(4):
        for j in range(4): X, Y_ = x0 + i * s, y0 + j * s; (i == 3 and j == 0) or [d.rectangle([X + q, Y_ + q, X + s - q, Y_ + s - q], fill=c) for q, c in ((2, (52, 22, 12)), (8, (112, 58, 34)), (24, (84, 40, 22)))]
    d.polygon([(x0 - 24, y0 + 2.4 * s), (x0 + 4 * s + 24, y0 + 1.7 * s), (x0 + 4 * s + 24, y0 + 4.5 * s), (x0 - 24, y0 + 4.5 * s)], fill=ROSE, outline=GOLD); fit(d, w / 2, y0 + 3.1 * s, "BUTTERWORTH'S", 62, CREAM, 4 * s); fit(d, w / 2, y0 + 3.75 * s, 'FINEST', 74, GOLD, 3.6 * s); fit(d, w / 2, 190, 'CHOCOLATE', 160, (255, 232, 190), w * .80); fit(d, w / 2, 1000, 'FROM THE', 90, (255, 232, 190), w * .7); fit(d, w / 2, 1110, 'FOUNTAIN', 130, GOLD, w * .76); speckle(im, .10, 5).save(f'{G}/candy_poster2.jpg', quality=93)
    for k, (t1, t2, c, c2) in enumerate((('NO LICKING', 'THE MACHINES', ROSE, CREAM), ('WASH YOUR HANDS', 'AND YOUR SPOON', TEAL, CREAM))): im = Image.new('RGB', (1200, 480), c); d = ImageDraw.Draw(im); d.rectangle([18, 18, 1181, 461], outline=c2, width=12); fit(d, 600, 172, t1, 150, c2, 1060); fit(d, 600, 325, t2, 120, GOLD, 1060); [d.ellipse([x - 17, y - 17, x + 17, y + 17], fill=(214, 206, 196), outline=(90, 70, 70), width=3) for x in (60, 1140) for y in (60, 420)]; speckle(im, .08, 8 + k).save(f'{G}/candy_notice{k}.jpg', quality=93)


def boxes():
    """Lids for four chocolate boxes."""
    im = Image.new('RGB', (1024, 1024)); R = random.Random(3)
    for k, (c, e) in enumerate(((ROSE, GOLD), (TEAL, (255, 214, 220)), ((250, 226, 190), ROSE), (PLUM, GOLD))):
        t = Image.new('RGB', (512, 512), c); d = ImageDraw.Draw(t); d.rectangle([16, 16, 495, 495], outline=e, width=8); d.rectangle([34, 34, 477, 477], outline=e, width=3); ink = e if k != 2 else ROSE
        if k == 0: [d.polygon([(256 + r * (.97 * math.sin(a) ** 3) * 1.0, 250 - r * (.81 * math.cos(a) - .31 * math.cos(2 * a) - .12 * math.cos(3 * a) - .06 * math.cos(4 * a))) for a in np.linspace(0, 6.28, 90)], outline=e, width=w_) for r, w_ in ((168, 9), (138, 4))]
        elif k == 1: [wrapped(d, 256 + 120 * math.cos(a), 236 + 110 * math.sin(a), 120, q, a + 1.57) for a, q in zip(np.arange(6) * 1.047, (ROSE, GOLD, PINK) * 2)]
        elif k == 2: [d.ellipse([256 + 110 * math.cos(a) - 62, 236 + 100 * math.sin(a) - 62, 256 + 110 * math.cos(a) + 62, 236 + 100 * math.sin(a) + 62], fill=q, outline=(210, 120, 140)) for a, q in zip(np.arange(6) * 1.047, (PINK, (244, 130, 156)) * 3)]; d.ellipse([206, 186, 306, 286], fill=GOLD)
        else: [d.regular_polygon((256 + 105 * (i - 1), 180 + 105 * j, 52), 4, 45 * ((i + j) % 2), fill=GOLD if (i + j) % 2 else (236, 150, 176)) for i in range(3) for j in range(2)]
        fit(d, 256, 436, "BUTTERWORTH'S", 52, ink if k != 2 else ROSE, 400); im.paste(t, ((k % 2) * 512, (k // 2) * 512))
    speckle(im, .06, 2).save(f'{G}/candy_boxes.jpg', quality=92)


def tiles():
    """Glazed cream factory tiles, a pink and mint border, and a hexagon floor."""
    n = 1024; im = Image.new('RGB', (n, n), (176, 160, 140)); d = ImageDraw.Draw(im); R = random.Random(8); a, b = n // 4, n // 8
    for j in range(8):
        for i in range(-1, 5): x = i * a + (j % 2) * a // 2; y = j * b; f = random.Random((i % 4) * 9 + j).uniform(.94, 1.02); c = tuple(int(v * f) for v in (246, 234, 210)); d.rounded_rectangle([x + 3, y + 3, x + a - 4, y + b - 4], 7, fill=c); d.line([(x + 9, y + 8), (x + a - 10, y + 8)], fill=(255, 252, 244), width=6); d.line([(x + 9, y + b - 9), (x + a - 10, y + b - 9)], fill=tuple(int(v * .88) for v in c), width=6)
    im.filter(ImageFilter.GaussianBlur(.8)).save(f'{G}/candy_tiles.jpg', quality=93)
    w, h = 1024, 256; im = Image.new('RGB', (w, h), (120, 200, 176)); d = ImageDraw.Draw(im)
    for i in range(4): x = i * 256; d.rectangle([x + 3, 3, x + 252, h - 4], fill=(126, 208, 182) if i % 2 else (244, 150, 174)); d.ellipse([x + 46, 46, x + 210, 210], fill=(255, 246, 228)); d.ellipse([x + 70, 70, x + 186, 186], fill=(214, 66, 106) if i % 2 else (38, 124, 110)); [d.pieslice([x + 78, 78, x + 178, 178], q * 60, q * 60 + 30, fill=(255, 246, 228)) for q in range(6)]; d.line([(x, 0), (x, h)], fill=(176, 160, 140), width=6)
    d.rectangle([0, 0, w, 7], fill=(176, 160, 140)); d.rectangle([0, h - 8, w, h], fill=(176, 160, 140)); im.save(f'{G}/candy_border.jpg', quality=93)
    n = 2048; im = Image.new('RGB', (n, n), (126, 88, 78)); d = ImageDraw.Draw(im); c, r = 8, 8; W_ = n / c; H_ = n / r; rr = W_ / math.sqrt(3) * .965
    for j in range(-1, r + 1):
        for i in range(-1, c + 1): x = (i + .5 * (j % 2) + .5) * W_; y = (j + .5) * H_; k = (i % c + 2 * (j % r) * 0 + (j % 2)) % 4; q = random.Random((i % c) * 31 + (j % r)).uniform(.93, 1.04); col = (244, 226, 204) if (i % 2 or j % 2) else ((214, 110, 124) if (i + j) % 4 == 0 else (112, 176, 158)); P = [(x + rr * math.cos(math.pi / 6 + t * math.pi / 3), y + rr * H_ / W_ * 1.155 * math.sin(math.pi / 6 + t * math.pi / 3)) for t in range(6)]; d.polygon(P, fill=tuple(int(v * q) for v in col))
    speckle(im.filter(ImageFilter.GaussianBlur(1.0)), .10, 4, (400, 120, 30, 8)).save(f'{G}/candy_hex.jpg', quality=92)


def faces():
    """Round dials for the boilers: four to a picture."""
    im = Image.new('RGB', (1024, 1024), (250, 244, 230)); d = ImageDraw.Draw(im)
    for k, (t, a) in enumerate((('STICKINESS', 40), ('FIZZ', -62), ('GLOOP', 105), ('SPARKLE', -18))):
        x, y = 256 + (k % 2) * 512, 256 + (k // 2) * 512; d.ellipse([x - 250, y - 250, x + 250, y + 250], fill=(255, 250, 238)); [d.line([(x + 226 * math.sin(math.radians(q)), y - 226 * math.cos(math.radians(q))), (x + (186 if i % 3 else 168) * math.sin(math.radians(q)), y - (186 if i % 3 else 168) * math.cos(math.radians(q)))], fill=INK, width=6 if i % 3 else 11) for i, q in enumerate(range(-135, 136, 15))]; d.arc([x - 216, y - 216, x + 216, y + 216], -45 - 15, 45 - 0, fill=ROSE, width=18); q = math.radians(a); d.polygon([(x + 176 * math.sin(q), y - 176 * math.cos(q)), (x + 15 * math.cos(q), y + 15 * math.sin(q)), (x - 15 * math.cos(q), y - 15 * math.sin(q))], fill=ROSE); d.ellipse([x - 24, y - 24, x + 24, y + 24], fill=INK); fit(d, x, y + 122, t, 54, TEAL, 250)
    im.save(f'{G}/candy_faces.jpg', quality=93)


def swirls():
    """Six lollipops, face on."""
    n = 512; im = Image.new('RGB', (n * 3, n * 2)); k = np.linspace(-1, 1, n * 2); x, y = np.meshgrid(k, -k); r = np.hypot(x, y); a = np.arctan2(y, x)
    for i, L in enumerate((((232, 60, 104), (255, 246, 236)), ((46, 168, 140), (255, 248, 236)), ((250, 166, 40), (255, 236, 150), (236, 84, 60)), ((126, 92, 210), (244, 190, 232)), ((70, 150, 226), (255, 252, 246)), ((240, 74, 110), (255, 206, 70), (80, 184, 110), (66, 142, 222)))):
        m = len(L); p = (a / (2 * math.pi) * (m if i % 2 else m * 2) + r * (4.2 if i % 2 == 0 else 5.4)) % m; c = np.zeros(x.shape + (3,), 'f4')
        for j, q in enumerate(L): c[(p >= j) & (p < j + 1)] = C(*q)
        e = np.abs(p - np.round(p)) < .06; c[e] *= .86; h = np.sqrt(np.clip(1 - (r * .96) ** 2, 0, 1)); c *= (.78 + .30 * h + .10 * (y * .7 - x * .5))[..., None]; g = np.exp(-(((x + .36) / .26) ** 2 + ((y - .46) / .13) ** 2)) * .55; c = c * (1 - g[..., None]) + g[..., None]; im.paste(rgb(c).resize((n, n), Image.LANCZOS), ((i % 3) * n, (i // 3) * n))
    im.save(f'{G}/candy_swirls.jpg', quality=94)


def sprinkles():
    """Hundreds and thousands, which do for gravel, and green ones that do for lawn."""
    for name, back, L, k in (('sprinkles', (244, 214, 208), ((232, 60, 90), (255, 206, 60), (80, 190, 120), (70, 150, 230), (250, 130, 180), (255, 250, 244), (150, 100, 220), (250, 150, 50)), 2600), ('lawn', (70, 130, 58), ((110, 178, 74), (88, 156, 64), (140, 200, 92), (66, 128, 56), (168, 214, 110), (240, 250, 220)), 3400)):
        n = 1024; im = Image.new('RGB', (n, n), back); d = ImageDraw.Draw(im); R = random.Random(6)
        for i in range(k):
            x, y, a = R.uniform(0, n), R.uniform(0, n), R.uniform(0, 3.14); l, c = R.uniform(15, 24), R.choice(L[:5] if name == 'lawn' and R.random() < .985 else L); dx, dy = l * math.cos(a), l * math.sin(a)
            for ox in (-n, 0, n):
                for oy in (-n, 0, n):
                    if -40 < x + ox < n + 40 and -40 < y + oy < n + 40: X, Y = x + ox, y + oy; d.line([(X - dx + 3, Y - dy + 5), (X + dx + 3, Y + dy + 5)], fill=tuple(int(v * .55) for v in back), width=13); d.line([(X - dx, Y - dy), (X + dx, Y + dy)], fill=c, width=12); [d.ellipse([X + q * dx - 6, Y + q * dy - 6, X + q * dx + 6, Y + q * dy + 6], fill=c) for q in (-1, 1)]; d.line([(X - dx * .7 - 1, Y - dy * .7 - 3), (X + dx * .7 - 1, Y + dy * .7 - 3)], fill=tuple(min(255, int(v * 1.0 + 60)) for v in c), width=3)
        im.save(f'{G}/candy_{name}.jpg', quality=91)


def biscuits():
    """Paving made of square butter biscuits, and a plain gingerbread for walls."""
    n = 2048; k = 4; s = n // k; im = Image.new('RGB', (n, n), (150, 92, 54)); d = ImageDraw.Draw(im); R = random.Random(5)
    for i in range(k):
        for j in range(k):
            q = R.uniform(.92, 1.05); c = lambda f: tuple(int(min(255, v * q * f)) for v in (232, 182, 112)); x, y = i * s, j * s; g, e = 16, 20; P = [(x + g + t * (s - 2 * g), y + g + e * abs(math.sin(t * math.pi * 7))) for t in np.linspace(0, 1, 90)]; P += [(x + s - g - e * abs(math.sin(t * math.pi * 7)), y + g + t * (s - 2 * g)) for t in np.linspace(0, 1, 90)]; P += [(x + s - g - t * (s - 2 * g), y + s - g - e * abs(math.sin(t * math.pi * 7))) for t in np.linspace(0, 1, 90)]; P += [(x + g + e * abs(math.sin(t * math.pi * 7)), y + s - g - t * (s - 2 * g)) for t in np.linspace(0, 1, 90)]
            d.polygon([(a + 6, b + 10) for a, b in P], fill=(104, 60, 34)); d.polygon(P, fill=c(.84)); d.rounded_rectangle([x + 50, y + 50, x + s - 50, y + s - 50], 26, fill=c(1.0)); d.rounded_rectangle([x + 66, y + 66, x + s - 66, y + s - 66], 20, outline=c(.86), width=7)
            for a in range(4):
                for b in range(4): u, v = x + 128 + a * 85, y + 128 + b * 85; d.ellipse([u - 10, v - 10, u + 10, v + 10], fill=c(.58)); d.arc([u - 11, v - 11, u + 11, v + 11], 20, 160, fill=c(1.12), width=3)
    speckle(im.filter(ImageFilter.GaussianBlur(1.1)), .20, 3, (300, 90, 24, 6)).save(f'{G}/candy_biscuit.jpg', quality=92)
    a = .80 + .34 * cloudy(1024, 1024, (200, 60, 18, 5), 6, True); rgb(a[..., None] * np.array((.66, .36, .175))).save(f'{G}/candy_ginger.jpg', quality=92)


def sky():
    """A real field with a wood round it, and a real sky turned the colours of a summer's evening. All the way round, 8192 by 4096."""
    P = os.environ['ASSETS'] + '/hdri'; w, h = 8192, 4096; land = np.asarray(Image.open(f'{P}/lilienstein.jpg').convert('RGB'), 'f4') / 255; src = np.asarray(Image.open(f'{P}/kloppenheim_06_puresky.jpg').convert('RGB'), 'f4') / 255
    L = land.mean(-1); bl = land[..., 2] - land[..., 1] * .5 - land[..., 0] * .5; m = np.clip((L - .40) / .14, 0, 1) * np.clip((bl + .10) / .06, 0, 1); yy = np.arange(h)[:, None]; m = np.where(yy < h * .30, 1, np.where(yy > h * .515, 0, m)); m = np.asarray(Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.9)), 'f4')[..., None] / 255      # where the sky shows, twigs and all
    e = np.clip(1 - yy / (h / 2), 0, 1)[..., None]; az = np.linspace(0, 2 * math.pi, w, endpoint=False)[None, :, None]; near = .5 + .5 * np.cos(az - math.radians(232)); low, mid, high = C(255, 206, 150), C(252, 170, 176), C(142, 158, 214); t = np.clip(e / .30, 0, 1); b = low * (1 - t) + mid * t; t = np.clip((e - .22) / .62, 0, 1) ** .8; b = b * (1 - t) + high * t; b = b + near ** 3 * np.exp(-e * 4.5) * (C(255, 236, 170) - b) * .75
    sat = (src.max(-1) - src.min(-1)) / np.maximum(src.max(-1), .05); cl = np.clip((.46 - sat) / .30, 0, 1) * np.clip((src.mean(-1) - .30) / .25, 0, 1); cl = np.where(yy > h * .485, 0, cl)[..., None] * np.clip(e / .05, 0, 1); br = np.clip((src.mean(-1, keepdims=True) - .35) / .55, 0, 1); cc = C(226, 138, 168) * (1 - br) + C(255, 240, 226) * br; cc = cc * (1 - .30 * e) + C(255, 196, 190) * .30 * e; S_ = b * (1 - cl * .88) + cc * cl * .88
    bright = np.asarray(Image.fromarray((src[:h // 2, :, :].min(-1) * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(9)), "f4"); a0 = int(w * .585); sy, sx = np.unravel_index(bright[:, a0:int(w * .620)].argmax(), (h // 2, int(w * .620) - a0)); sx += a0; X = (np.arange(w)[None, :] - sx + w / 2) % w - w / 2; r = np.hypot(X, yy - sy)[..., None]; k = np.clip(1.25 - r / 62, 0, 1); S_ = S_ * (1 - k) + C(255, 250, 222) * k; k = np.exp(-(r / 190) ** 1.4) * .55; S_ = S_ * (1 - k) + C(255, 236, 178) * k; print('sun at', sx / w, 'of the way round')      # one clean round sun
    g = land.copy(); far = np.clip(1 - (yy - h * .5) / (h * .10), 0, 1)[..., None] * (yy > h * .30)[..., None]; g = g * np.array((1.34, 1.10, .80)) * 1.12 + .02; g = g * (1 - far * .34) + C(250, 186, 170) * far * .34 * np.clip(g.mean(-1, keepdims=True) * 1.5 + .25, 0, 1); a = g * (1 - m) + S_ * m; Image.fromarray((np.clip(a, 0, 1) * 255).astype('uint8')).save(f'{G}/candy_sky.jpg', quality=95)


PARTS = dict(jars=('candy_jars.jpg', jars), heaps=('candy_heaps.jpg', heaps), paper=('candy_paper.jpg', paper), floor=('candy_floor.jpg', floor), tin=('candy_tin.jpg', tin), sign=('candy_sign.jpg', sign), street=('candy_street.png', street), posters=('candy_notice1.jpg', posters), boxes=('candy_boxes.jpg', boxes), tiles=('candy_hex.jpg', tiles), faces=('candy_faces.jpg', faces), swirls=('candy_swirls.jpg', swirls), sprinkles=('candy_lawn.jpg', sprinkles), biscuits=('candy_ginger.jpg', biscuits), sky=('candy_sky.jpg', sky))


def make(force=()):
    for k, (f, fn) in PARTS.items():
        if k in force or not os.path.exists(f'{G}/{f}'): fn(); print('painted', k, flush=True)


if __name__ == '__main__':
    import sys; make(sys.argv[1:] or PARTS)
