"""Painted things for Santa's Workshop: the front of the giant doll's house, two wallpapers, a knitted rug, wrapping papers, prints, the long list, fir branches, toy blocks and the names over the stalls."""
import math, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from samart import cloudy, rgb, noise, lerp
G = os.environ['ASSETS'] + '/gen'; F = os.environ['FONTS']; font = lambda n, s: ImageFont.truetype(f'{F}/{n}.ttf', int(s))
CREAM, RED, GREEN, GOLD, INK, NIGHT, SNOW = (250, 240, 214), (178, 34, 42), (30, 98, 60), (232, 182, 84), (48, 26, 16), (24, 46, 96), (244, 248, 255)
FW, FH = 3.40, 2.44      # the front of the doll's house, in metres


def fit(d, x, y, t, s, fill, most, name='Cinzel', stroke=0, sc=None):
    while s > 8 and d.textlength(t, font=font(name, s)) > most: s -= 2
    d.text((x, y), t, font=font(name, s), fill=fill, anchor='mm', stroke_width=stroke, stroke_fill=sc or fill); return s


def speckle(im, amt=.10, seed=3, cells=(260, 80, 22, 6)):
    w, h = im.size; a = np.asarray(im.convert('RGB'), 'f4') / 255; return rgb(a * (1 - amt / 2 + amt * cloudy(w, h, cells, seed))[..., None])


def sprig(d, x, y, s, rot=0, berries=True, leaf=GREEN, edge=(18, 66, 40), ways=(-1.05, 1.05), fat=.125):
    """Two holly leaves and three berries."""
    for q in ways:
        a = math.radians(rot) + (math.pi / 2 + q); P = []; c, n = math.cos(a), math.sin(a)
        for i in range(13): t = i / 12; w = s * .24 * math.sin(math.pi * t) * (1 if i % 2 else .62); P.append((t * s, w))
        L = [(x + (u * c - v * n), y - (u * n + v * c)) for u, v in P + [(u, -v) for u, v in P[::-1]]]; d.polygon(L, fill=leaf, outline=edge); d.line([(x + .08 * s * c, y - .08 * s * n), (x + .92 * s * c, y - .92 * s * n)], fill=(120, 170, 110), width=max(1, int(s * .03)))
    if berries:
        for k in range(3): b = math.radians(rot + 90 + 120 * k); r = s * fat; X, Y = x + r * .95 * math.cos(b), y - r * .95 * math.sin(b); d.ellipse([X - r, Y - r, X + r, Y + r], fill=(200, 30, 38), outline=(110, 12, 20)); d.ellipse([X - r * .5, Y - r * .6, X, Y - r * .1], fill=(255, 190, 180))


def flake(d, x, y, r, col, w, arms=6):
    for i in range(arms):
        a = math.pi / 2 + 2 * math.pi * i / arms; c, s = math.cos(a), math.sin(a); d.line([(x, y), (x + r * c, y - r * s)], fill=col, width=w)
        for t, l in ((.42, .30), (.68, .24)):
            for q in (-1, 1): b = a + q * .95; d.line([(x + r * t * c, y - r * t * s), (x + r * t * c + r * l * math.cos(b), y - r * t * s - r * l * math.sin(b))], fill=col, width=w)


def front():
    """A tall thin house in sugared almond colours with every light on. 3.40 by 2.44 metres. The middle 1.72 is the part that opens."""
    w, h = 5440, 3904; u = w / FW; im = Image.new('RGB', (w, h), (236, 186, 176)); d = ImageDraw.Draw(im); X, Y = lambda x: w / 2 + x * u, lambda z: h - z * u; R = random.Random(5)
    for i in range(50):      # clapboards, each with a light top edge and a shadow under it
        z = i * .052; d.rectangle([0, Y(z + .052), w, Y(z)], fill=tuple(int(c * R.uniform(.975, 1.02)) for c in (238, 190, 180))); d.rectangle([0, Y(z + .052), w, Y(z + .047)], fill=(250, 214, 204)); d.rectangle([0, Y(z + .006), w, Y(z)], fill=(196, 138, 130))
    W_ = (252, 248, 238); SH = (206, 196, 184)
    def bx(x0, x1, z0, z1, c=W_, e=.006): d.rectangle([X(x0), Y(z1), X(x1), Y(z0)], fill=c); d.rectangle([X(x0), Y(z0 + e), X(x1), Y(z0)], fill=tuple(int(v * .80) for v in c)); d.rectangle([X(x1 - e), Y(z1), X(x1), Y(z0)], fill=tuple(int(v * .88) for v in c)); d.rectangle([X(x0), Y(z1), X(x1), Y(z1 - e * .7)], fill=tuple(min(255, int(v * 1.06) + 4) for v in c))
    def inside(x, z, a, b, k):
        """What can be seen through a window: a warm room, and somebody's things."""
        g = np.zeros((int(b * u), int(a * u), 3), 'f4'); yy = np.linspace(0, 1, g.shape[0])[:, None]; xx = np.linspace(-1, 1, g.shape[1])[None]; t = np.clip(1.05 - np.hypot(xx * .8, (yy - .42) * 1.5), 0, 1)[..., None]; g[:] = np.array((.86, .44, .15)) * (1 - t) + np.array((1, .86, .50)) * t; im.paste(rgb(g), (int(X(x - a / 2)), int(Y(z + b / 2)))); q = (120, 52, 24); f = z - b / 2
        if k == 0: [d.polygon([(X(x - .07 + .018 * i), Y(f + .02 + .055 * i)), (X(x + .07 - .018 * i), Y(f + .02 + .055 * i)), (X(x), Y(f + .11 + .055 * i))], fill=(36, 92, 54)) for i in range(3)]; [d.ellipse([X(x + p) - 9, Y(f + r) - 9, X(x + p) + 9, Y(f + r) + 9], fill=(255, 226, 120)) for p, r in ((-.03, .05), (.03, .07), (-.01, .11), (.02, .14), (0, .18))]; d.ellipse([X(x) - 14, Y(f + .235) - 14, X(x) + 14, Y(f + .235) + 14], fill=(255, 236, 150))
        elif k == 1: d.ellipse([X(x - .045), Y(f + .11), X(x + .045), Y(f)], fill=q); d.ellipse([X(x - .030), Y(f + .155), X(x + .030), Y(f + .095)], fill=q); [d.polygon([(X(x + s * .028), Y(f + .135)), (X(x + s * .008), Y(f + .150)), (X(x + s * .026), Y(f + .178))], fill=q) for s in (-1, 1)]; d.arc([X(x + .02), Y(f + .08), X(x + .10), Y(f)], 300, 120, fill=q, width=int(.012 * u))
        elif k == 2: [(d.rectangle([X(x + p) - 8, Y(f + .10), X(x + p) + 8, Y(f)], fill=(250, 240, 214)), d.ellipse([X(x + p) - 9, Y(f + .135), X(x + p) + 9, Y(f + .10)], fill=(255, 250, 200))) for p in (-.05, 0, .05)]
        elif k == 3: f -= .030; d.rectangle([X(x - .055), Y(f + .12), X(x + .055), Y(f)], fill=(50, 92, 150)); d.ellipse([X(x - .034), Y(f + .19), X(x + .034), Y(f + .115)], fill=(246, 206, 170)); d.pieslice([X(x - .042), Y(f + .20), X(x + .042), Y(f + .115)], 180, 360, fill=(150, 78, 30)); [d.ellipse([X(x + s * .019) - 6, Y(f + .148) - 6, X(x + s * .019) + 6, Y(f + .148) + 6], fill=INK) for s in (-1, 1)]; [d.ellipse([X(x + s * .045) - 14, Y(f + .135) - 14, X(x + s * .045) + 14, Y(f + .135) + 14], fill=(150, 78, 30)) for s in (-1, 1)]
        else: [d.rectangle([X(x - a * .42), Y(f + .02 + .075 * i), X(x + a * .42), Y(f + .012 + .075 * i)], fill=q) for i in range(3)]; [d.rectangle([X(x - a * .38 + .019 * j), Y(f + .02 + .075 * (j // 9) + R.uniform(.035, .056)), X(x - a * .38 + .019 * j + .014), Y(f + .02 + .075 * (j // 9))], fill=R.choice(((150, 40, 40), (40, 90, 70), (60, 80, 140), (190, 130, 50)))) for j in range(9)]
        for s in (-1, 1):      # curtains, tied back
            P = [(x + s * a / 2, z + b / 2), (x + s * .004, z + b / 2), (x + s * a * .22, z + b * .16), (x + s * a * .40, z - b * .12), (x + s * a * .34, z - b * .5), (x + s * a / 2, z - b / 2)]; d.polygon([(X(p), Y(q_)) for p, q_ in P], fill=(198, 50, 58) if k % 2 else (252, 244, 228)); [d.line([(X(x + s * a * t), Y(z + b / 2)), (X(x + s * a * (.30 + t * .36)), Y(z - b * .10))], fill=(150, 26, 36) if k % 2 else (222, 206, 180), width=4) for t in (.14, .24, .34, .44)]
    def window(x, z, a, b, k, shut=True, arch=False, box=True):
        t = .024; bx(x - a / 2 - t, x + a / 2 + t, z - b / 2 - t, z + b / 2 + t); inside(x, z, a, b, k); d.rectangle([X(x) - .005 * u, Y(z + b / 2), X(x) + .005 * u, Y(z - b / 2)], fill=W_); [d.rectangle([X(x - a / 2), Y(z + b * q) - .005 * u, X(x + a / 2), Y(z + b * q) + .005 * u], fill=W_) for q in (-.17, .17)]; bx(x - a / 2 - .045, x + a / 2 + .045, z - b / 2 - .050, z - b / 2 - t); bx(x - a / 2 - .040, x + a / 2 + .040, z + b / 2 + t, z + b / 2 + .056)
        if shut:
            for s in (-1, 1):
                x0, x1 = sorted((x + s * (a / 2 + .030), x + s * (a / 2 + .030 + a * .34))); bx(x0, x1, z - b / 2 - .010, z + b / 2 + .010, (52, 122, 104)); [d.rectangle([X(x0 + .010), Y(z - b / 2 + .018 + i * .026), X(x1 - .010), Y(z - b / 2 + .012 + i * .026)], fill=(34, 88, 74)) for i in range(int((b - .03) / .026))]
        if box: bx(x - a / 2 - .03, x + a / 2 + .03, z - b / 2 - .112, z - b / 2 - .050, (122, 70, 40)); [sprig(d, X(x - a / 2 - .01 + i * (a + .02) / 5), Y(z - b / 2 - .052), .046 * u, R.uniform(-30, 30)) for i in range(6)]
    for s in (-1, 1): bx(s * 1.655 - .045, s * 1.655 + .045, 0, FH); [bx(s * 1.655 - .052, s * 1.655 + .052, .06 + i * .148, .06 + i * .148 + .108, (246, 238, 222)) for i in range(16)]; bx(s * .935 - .040, s * .935 + .040, .0, FH)
    bx(-FW / 2, FW / 2, 0, .11, (150, 142, 140)); [d.line([(X(-1.7 + i * .17), Y(.11)), (X(-1.7 + i * .17), Y(0))], fill=(112, 104, 104), width=6) for i in range(21)]; bx(-FW / 2, FW / 2, 1.345, 1.420); [bx(-1.69 + i * .0845, -1.69 + i * .0845 + .040, 1.305, 1.345) for i in range(40)]; bx(-FW / 2, FW / 2, 2.345, 2.44); [bx(-1.69 + i * .0845, -1.69 + i * .0845 + .040, 2.300, 2.345) for i in range(40)]
    for i, x in enumerate((-1.295, -.645, .645, 1.295)): window(x, .80, .30 if abs(x) > 1 else .245, .50, (3, 0, 4, 1)[i], shut=abs(x) > 1)
    for i, x in enumerate((-1.295, -.645, -.215, .215, .645, 1.295)): window(x, 1.90, .30 if abs(x) > 1 else .215, .46, (2, 1, 3, 2, 0, 3)[i], shut=abs(x) > 1)
    # the front door: two leaves, a fan of glass over them, and a wreath on each
    bx(-.375, .375, .11, 1.285); a, b = .30, 1.02; g = np.ones((int(.20 * u), int(2 * a * u), 3), 'f4') * np.array((1, .78, .42)); im.paste(rgb(g), (int(X(-a)), int(Y(1.245)))); d.arc([X(-.30), Y(1.245), X(.30), Y(.845)], 180, 360, fill=W_, width=int(.016 * u)); [d.line([(X(0), Y(1.045)), (X(.30 * math.cos(t)), Y(1.045 + .20 * math.sin(t)))], fill=W_, width=int(.010 * u)) for t in np.linspace(.35, math.pi - .35, 6)]; bx(-.315, .315, 1.245, 1.285); bx(-.32, .32, 1.030, 1.055)
    for s in (-1, 1):
        x0, x1 = sorted((s * .003, s * a)); bx(x0, x1, .11, 1.03, (172, 32, 44)); m = (x0 + x1) / 2
        for z0, z1 in ((.17, .46), (.52, .97)): bx(x0 + .045, x1 - .045, z0, z1, (148, 24, 36)); d.rectangle([X(x0 + .060), Y(z1 - .015), X(x1 - .060), Y(z0 + .015)], fill=(186, 44, 54))
        for k in range(20): t = 2 * math.pi * k / 20; sprig(d, X(m) + .068 * u * math.cos(t), Y(.745) - .068 * u * math.sin(t), .040 * u, math.degrees(t), k % 3 == 0)
        d.polygon([(X(m), Y(.680)), (X(m - .045), Y(.655)), (X(m - .040), Y(.700))], fill=(226, 60, 60)); d.polygon([(X(m), Y(.680)), (X(m + .045), Y(.655)), (X(m + .040), Y(.700))], fill=(226, 60, 60)); d.ellipse([X(s * .035) - 17, Y(.50) - 17, X(s * .035) + 17, Y(.50) + 17], fill=(244, 196, 92), outline=(120, 78, 24), width=4)
    [bx(-.46 + i * .035, .46 - i * .035, i * .037, i * .037 + .037, (190, 182, 178)) for i in range(3)]
    for s in (-1, 1): bx(s * .415 - .030, s * .415 + .030, .11, 1.30); d.ellipse([X(s * .415) - .030 * u, Y(1.0) - .045 * u, X(s * .415) + .030 * u, Y(1.0) + .045 * u], fill=(255, 224, 140), outline=(40, 30, 30), width=8)
    # fir garlands looped along both ledges, with lights in them
    for z0 in (1.300, 2.296):
        for i in range(8):
            x0 = -1.70 + i * .425
            for k in range(46): t = k / 45; x, z = x0 + .425 * t, z0 - .075 * 4 * t * (1 - t); [d.line([(X(x), Y(z)), (X(x) + .030 * u * math.cos(q), Y(z) + .030 * u * math.sin(q))], fill=R.choice(((28, 84, 52), (40, 110, 66), (20, 62, 40))), width=6) for q in (R.uniform(0, 6.3) for _ in range(5))]
            for k in range(7): t = (k + .5) / 7; x, z = x0 + .425 * t, z0 - .075 * 4 * t * (1 - t) - .004; c = ((255, 232, 150), (255, 150, 120), (160, 220, 255))[k % 3]; d.ellipse([X(x) - 15, Y(z) - 15, X(x) + 15, Y(z) + 15], fill=c)
            d.ellipse([X(x0) - 24, Y(z0) - 24, X(x0) + 24, Y(z0) + 24], fill=(196, 34, 44))
    speckle(im.resize((4096, round(4096 * h / w / 4) * 4), Image.LANCZOS), .07).save(f'{G}/santa_front.jpg', quality=94)


def papers():
    """Two wallpapers that repeat: holly and stars for the toy shop, snowflakes for the post room."""
    s = 1024; im = Image.new('RGB', (s, s), (244, 228, 194)); d = ImageDraw.Draw(im)
    for i in range(8): x = i * 128; d.rectangle([x, 0, x + 63, s], fill=(240, 220, 182)); d.line([(x, 0), (x, s)], fill=(222, 190, 140), width=3); d.line([(x + 63, 0), (x + 63, s)], fill=(222, 190, 140), width=3)
    for i in range(4):
        for j in range(5):
            x, y = i * 256 + (160 if j % 2 else 32), j * 256 - 0 + (0)
            for dx in (-s, 0, s):
                for dy in (-s, 0, s): sprig(d, x + dx, y + dy, 60, (-14, 18)[(i + j) % 2], leaf=(74, 140, 82), edge=(38, 92, 52), ways=(0, 2.15, -2.15), fat=.18)
            y += 128; x = (x + 128) % s
            for dx in (-s, 0, s): P = [(x + dx + (26 if k % 2 == 0 else 11) * math.sin(k * math.pi / 5), y - (26 if k % 2 == 0 else 11) * math.cos(k * math.pi / 5)) for k in range(10)]; d.polygon(P, fill=(206, 152, 62))
    a = np.asarray(im, 'f4') / 255; rgb(a * (.96 + .07 * cloudy(s, s, (256, 64, 16), 3, True))[..., None]).save(f'{G}/santa_paper.jpg', quality=94)
    im = Image.new('RGB', (s, s), (58, 96, 138)); d = ImageDraw.Draw(im); R = random.Random(2)
    for i in range(4):
        for j in range(4):
            x, y = i * 256 + (128 if j % 2 else 0), j * 256 + 60
            for dx in (-s, 0, s): flake(d, x + dx, y, 66, (206, 226, 244), 6); d.ellipse([x + dx - 7, y - 7, x + dx + 7, y + 7], fill=(206, 226, 244)); [d.ellipse([x + dx + p - 5, y + q - 5, x + dx + p + 5, y + q + 5], fill=(232, 190, 104)) for p, q in ((128, 0), (100, 60), (156, 60), (128, 118))]
    a = np.asarray(im, 'f4') / 255; rgb(a * (.95 + .09 * cloudy(s, s, (256, 64, 16), 7, True))[..., None]).save(f'{G}/santa_paper2.jpg', quality=94)


DEER = ["..#...#...........", ".#.#.#.#..........", "..#.#.#...........", "...###............", "..####............", ".#####............", "...###............", "....###########...", "....############..", "....############..", "....############..", "....####...####...", "....##.#....#.##..", "....#..#....#..#..", "....#..#....#..#..", "....#..#....#..#.."]
FIR = ["....#....", "...###...", "..#####..", "...###...", "..#####..", ".#######.", "..#####..", ".#######.", "#########", "....#....", "....#...."]
STAR = ["#...#...#", ".#..#..#.", "..#.#.#..", "...###...", "#########", "...###...", "..#.#.#..", ".#..#..#.", "#...#...#"]


def rug():
    """A thick knitted rug: reindeer, fir trees and snowflakes in stitches. 2.72 by 1.84 metres."""
    nx, ny = 170, 115; a = np.zeros((ny, nx), 'uint8'); R = random.Random(3)
    def put(P, x, y, c, flip=False):
        for j, row in enumerate(P):
            for i, v in enumerate(row[::-1] if flip else row):
                if v == '#' and 0 <= x + i < nx and 0 <= y + j < ny: a[y + j, x + i] = c
    for j in range(ny):
        for i in range(nx):
            e = min(i, j, nx - 1 - i, ny - 1 - j)
            if e < 3: a[j, i] = 1
            elif e in (3, 11): a[j, i] = 2
            elif 3 < e < 11: a[j, i] = 3 if abs(((i + j) % 8) - 4) + abs(e - 7) < 4 else 1 if (i + j) % 8 == 0 else 2
            elif e == 12: a[j, i] = 1
    for y in (15, 89):
        for k in range(5): put(FIR, 20 + k * 30, y, 1); put(STAR, 35 + k * 30 if k < 4 else -99, y + 1, 3)
    for k in range(6): put(DEER, 17 + k * 23, 31, 1, k > 2); put(DEER, 17 + k * 23, 68, 1, k < 3)
    for k in range(8): put(STAR, 17 + k * 18, 53, 3 if k % 2 else 1)
    for j in (28, 49, 65, 86): a[j, 14:-14] = [(1 if i % 4 < 2 else 3) for i in range(nx - 28)]
    C = np.array([(156, 26, 34), (248, 238, 214), (34, 74, 58), (226, 178, 84)], 'f4') / 255; s = 12; A = np.kron(a, np.ones((s, s), 'uint8')); yy, xx = np.mgrid[0:ny * s, 0:nx * s].astype('f4'); u, v = (xx % s) / s, (yy % s) / s; st = .62 + .38 * np.clip(np.cos((np.abs(u - .5) * 2 - .5) * 3.1) * (1 - .55 * np.abs(((v + np.abs(u - .5) * 1.1) % 1) - .5) * 2), 0, 1); out = C[A] * st[..., None] * (.92 + .16 * cloudy(nx * s, ny * s, (300, 90, 24), 5))[..., None]; rgb(out).resize((2048, 1384), Image.LANCZOS).save(f'{G}/santa_rug.jpg', quality=94)


def wraps():
    """Four wrapping papers that repeat."""
    s = 512
    for k, (c, e) in enumerate((((178, 34, 42), (250, 238, 210)), ((28, 92, 60), (240, 200, 110)), ((40, 78, 140), (238, 244, 255)), ((246, 234, 206), (186, 40, 46)))):
        im = Image.new('RGB', (s, s), c); d = ImageDraw.Draw(im)
        if k == 0: [d.polygon([(x + o, 0), (x + o + 42, 0), (x + o + 42 - s, s), (x + o - s, s)], fill=e) for x in range(0, 2 * s, 128) for o in (0,)]
        if k == 1:
            for i in range(4):
                for j in range(4): x, y = i * 128 + (64 if j % 2 else 0), j * 128 + 64; [d.polygon([(x + dx + (30 if q % 2 == 0 else 12) * math.sin(q * math.pi / 5), y - (30 if q % 2 == 0 else 12) * math.cos(q * math.pi / 5)) for q in range(10)], fill=e) for dx in (0, s)]
        if k == 2:
            for i in range(3):
                for j in range(3): flake(d, i * 171 + 85, j * 171 + 85, 56, e, 6)
        if k == 3:
            for i in range(4):
                for j in range(4): x, y = i * 128 + (64 if j % 2 else 0), j * 128 + 64; [d.ellipse([x + dx - 22, y - 22, x + dx + 22, y + 22], fill=e if (i + j) % 2 else (46, 112, 76)) for dx in (0, s)]
        im.save(f'{G}/santa_wrap{k}.jpg', quality=93)


def branch():
    """One branch of a fir tree, lying along x with its tip at the right, on nothing."""
    w, h = 1024, 512; S = 2; im = Image.new('RGBA', (w * S, h * S), (34, 78, 46, 0)); d = ImageDraw.Draw(im); R = random.Random(8)
    def twig(x, y, a, L, wd, deep):
        n = int(L / 7); P = []
        for i in range(n + 1): t = i / n; P.append((x + L * t * math.cos(a), y + L * t * math.sin(a) + 18 * S * t * t * (1 if deep == 0 else 0)))
        d.line(P, fill=(74, 48, 30, 255), width=max(2, int(wd)))
        for i, (px, py) in enumerate(P):
            t = i / n
            for q in (-1, 1):
                l = (64 if deep == 0 else 50) * S * (.50 + .5 * math.sin(math.pi * min(1, t * .8 + .22))) * R.uniform(.75, 1.1); b = a + q * R.uniform(.62, .95); c = R.choice(((26, 70, 42), (36, 92, 52), (50, 116, 66), (64, 134, 78), (22, 58, 38))); d.line([(px, py), (px + l * math.cos(b), py + l * math.sin(b))], fill=(*c, 255), width=int(3.2 * S))
        if deep < 1:
            for i in range(7):
                t = .10 + .80 * i / 7
                for q in (-1, 1): k = P[int(t * n)]; twig(k[0], k[1], a + q * R.uniform(.52, .70), L * (.40 * (1 - t) + .12), wd * .5, 1)
    twig(10 * S, h * S / 2 - 6 * S, 0, (w - 70) * S, 9 * S, 0); im = im.resize((w, h), Image.LANCZOS); a = np.asarray(im).copy(); m = a[..., 3] > 110; fill = Image.fromarray(a).convert('RGBA'); back = np.zeros((h, w, 3), 'uint8'); back[:] = (34, 84, 50); rgb_ = np.where(m[..., None], a[..., :3], back); out = np.dstack([rgb_, np.where(m, 255, 0).astype('uint8')]); Image.fromarray(out).save(f'{G}/santa_fir.png')


def prints():
    """Three framed pictures, each 0.60 by 0.78 metres."""
    w, h = 960, 1248
    def sky(a=(20, 40, 92), b=(74, 118, 184)): yy = np.linspace(0, 1, h)[:, None, None]; return rgb(np.ones((h, w, 1)) * (np.array(a) * (1 - yy) + np.array(b) * yy) / 255)
    R = random.Random(4); A = sky(); d = ImageDraw.Draw(A); [d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 250, 226)) for x, y, r in ((R.uniform(0, w), R.uniform(0, h * .7), R.uniform(1.5, 4.5)) for _ in range(130))]; d.ellipse([w * .24, h * .12, w * .76, h * .12 + w * .52], fill=(255, 242, 200)); k = (28, 26, 50)
    def deer(x, y, s): d.ellipse([x - 44 * s, y - 20 * s, x + 30 * s, y + 16 * s], fill=k); d.polygon([(x + 18 * s, y - 8 * s), (x + 36 * s, y - 52 * s), (x + 52 * s, y - 44 * s), (x + 32 * s, y + 8 * s)], fill=k); d.ellipse([x + 32 * s, y - 64 * s, x + 74 * s, y - 42 * s], fill=k); [d.line([(x + 42 * s, y - 60 * s), (x + (42 + q * 14) * s, y - 92 * s), (x + (42 + q * 30) * s, y - 96 * s)], fill=k, width=int(5 * s)) for q in (-1, .4)]; [d.line([(x + p * s, y + 8 * s), (x + (p + e) * s, y + 40 * s), (x + (p + e * 2.1) * s, y + 58 * s)], fill=k, width=int(8 * s)) for p, e in ((24, 22), (14, 14), (-30, -20), (-38, -12))]
    for i in range(3): deer(w * (.66 - i * .15), h * (.285 + i * .030), 1.0)
    x, y = w * .20, h * .385; d.polygon([(x - 80, y - 10), (x - 96, y - 74), (x - 70, y - 76), (x - 44, y - 30), (x + 50, y - 30), (x + 86, y - 56), (x + 70, y + 14), (x - 60, y + 14)], fill=(150, 26, 36)); d.line([(x - 90, y + 34), (x + 84, y + 34), (x + 112, y + 6)], fill=(232, 182, 84), width=8); d.ellipse([x - 34, y - 88, x + 22, y - 26], fill=(190, 34, 44)); d.ellipse([x - 24, y - 118, x + 14, y - 78], fill=(250, 226, 200)); d.polygon([(x - 28, y - 100), (x + 16, y - 104), (x - 46, y - 146)], fill=(190, 34, 44)); [d.line([(w * .27, h * .36), (w * .62, h * .30)], fill=(200, 150, 80), width=4)]
    for z, c in ((.74, (150, 178, 218)), (.82, (188, 208, 236)), (.91, (232, 240, 252))): d.polygon([(0, h)] + [(i * w / 24, h * z + 30 * math.sin(i * .7 + z * 30)) for i in range(25)] + [(w, h)], fill=c)
    for i in range(7): X, Y, s = w * (.09 + i * .135), h * (.86 + .03 * (i % 2)), R.uniform(46, 64); d.rectangle([X - s, Y - s, X + s, Y + s * .2], fill=R.choice(((120, 64, 48), (150, 104, 70), (92, 84, 110)))); d.polygon([(X - s * 1.25, Y - s * .9), (X + s * 1.25, Y - s * .9), (X, Y - s * 1.9)], fill=SNOW); [d.rectangle([X + q * s * .5 - 12, Y - s * .6, X + q * s * .5 + 12, Y - s * .15], fill=(255, 214, 120)) for q in (-1, 1)]
    speckle(A, .10, 2).save(f'{G}/santa_print0.jpg', quality=94)
    B = sky((214, 228, 240), (246, 248, 250)); d = ImageDraw.Draw(B); [d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255)) for x, y, r in ((R.uniform(0, w), R.uniform(0, h), R.uniform(4, 11)) for _ in range(90))]; d.line([(0, h * .80), (w * .4, h * .735), (w, h * .70)], fill=(92, 62, 44), width=34); d.line([(0, h * .785), (w * .4, h * .720), (w, h * .685)], fill=(250, 252, 255), width=14); [sprig(d, w * p, h * q, 150, r) for p, q, r in ((.10, .80, 150), (.30, .76, 200), (.80, .72, 170), (.95, .70, 20))]
    x, y = w * .54, h * .50; d.polygon([(x - 130, y + 60), (x - 330, y + 190), (x - 300, y + 230), (x - 80, y + 130)], fill=(110, 84, 60)); d.ellipse([x - 190, y - 130, x + 170, y + 220], fill=(134, 104, 76)); d.ellipse([x - 60, y - 60, x + 160, y + 215], fill=(244, 236, 220)); d.ellipse([x - 70, y - 210, x + 170, y + 30], fill=(134, 104, 76)); d.ellipse([x - 30, y - 150, x + 180, y + 130], fill=(214, 78, 34)); d.pieslice([x - 70, y - 210, x + 170, y + 30], 170, 330, fill=(134, 104, 76)); d.polygon([(x + 158, y - 104), (x + 232, y - 78), (x + 158, y - 62)], fill=(70, 56, 44)); d.ellipse([x + 72, y - 130, x + 108, y - 94], fill=(20, 16, 18)); d.ellipse([x + 82, y - 124, x + 95, y - 111], fill=(255, 255, 255)); d.polygon([(x - 150, y - 20), (x + 20, y + 20), (x - 30, y + 130), (x - 250, y + 150)], fill=(104, 80, 58)); [d.line([(x + q, y + 210), (x + q - 6, y + 296)], fill=(80, 54, 34), width=12) for q in (0, 60)]
    speckle(B, .09, 3).save(f'{G}/santa_print1.jpg', quality=94)
    C = Image.new('RGB', (w, h), (246, 232, 200)); d = ImageDraw.Draw(C); cx = w / 2; fit(d, cx, h * .075, 'HOW TO WRAP', 84, RED, w * .84); fit(d, cx, h * .135, 'AN ELEPHANT', 84, RED, w * .84)
    for i, t in enumerate(('1. Ask the elephant.', '2. Find more paper.', '3. No, more than that.', '4. Mind the trunk.', '5. Stick a bow on top.')): fit(d, cx, h * (.72 + i * .052), t, 58, INK, w * .84, 'IMFeENrm28P')
    x, y = cx, h * .44; c = (176, 40, 48); d.ellipse([x - 290, y - 170, x + 200, y + 190], fill=c); d.ellipse([x + 80, y - 210, x + 330, y + 60], fill=c); [d.rounded_rectangle([x + q - 46, y + 90, x + q + 46, y + 262], 30, fill=c) for q in (-210, -90, 40, 140)]; d.line([(x + 300, y - 40), (x + 352, y + 80), (x + 336, y + 190), (x + 384, y + 216)], fill=c, width=56, joint='curve'); d.ellipse([x + 60, y - 190, x + 210, y + 40], fill=(206, 66, 70)); d.ellipse([x + 250, y - 110, x + 274, y - 86], fill=INK)
    for i in range(-3, 4): d.line([(x - 50 + i * 62 - 20, y - 168 + abs(i) * 14), (x - 50 + i * 62 - 20, y + 178 - abs(i) * 14)], fill=(250, 226, 170), width=10)
    d.rectangle([x - 290, y - 8, x + 205, y + 24], fill=GOLD); d.rectangle([x - 66, y - 172, x - 34, y + 190], fill=GOLD); [d.ellipse([x - 50 + s * 64 - 62, y - 262, x - 50 + s * 64 + 62, y - 172], outline=GOLD, width=22) for s in (-1, 1)]; d.ellipse([x - 78, y - 214, x - 22, y - 158], fill=GOLD)
    speckle(C, .10, 5).save(f'{G}/santa_print2.jpg', quality=94)


NAMES = 'Ada Alfie Amara Arlo Aya Ben Bea Callum Chidi Clara Dev Dilys Eilidh Elif Ellis Esme Farah Finn Freya George Gita Hana Harry Idris Imogen Isla Jaya Joss Kai Kofi Lena Leo Lily Luca Mabel Maya Milo Mina Nia Noah Nora Olive Omar Otis Pia Poppy Priya Quinn Rafi Rhys Rosa Rui Sami Sana Seren Tariq Tess Theo Uma Vera Wren Yusuf Zara Zeke'.split()


def scroll():
    """The long list, which goes on rather. 0.62 by 2.60 metres."""
    w, h = 976, 4096; im = Image.new('RGB', (w, h), (248, 236, 206)); d = ImageDraw.Draw(im); d.rectangle([26, 0, w - 26, h], outline=(200, 160, 90), width=6); fit(d, w / 2, 120, 'THE LIST', 120, RED, w * .8); fit(d, w / 2, 206, 'checked twice', 64, INK, w * .7, 'IMFeENit28P'); R = random.Random(6)
    for i, n in enumerate(NAMES): x, y = (w * .30, w * .72)[i % 2], 310 + (i // 2) * 116; fit(d, x, y, n, 74, INK, w * .34, 'IMFeENrm28P'); a = x - w * .20; d.line([(a - 20, y), (a - 6, y + 20), (a + 24, y - 30)], fill=(34, 120, 66), width=9)
    speckle(im, .10, 7).save(f'{G}/santa_list.jpg', quality=93)


def blocks():
    """Eight faces for toy blocks, in a four by two sheet."""
    s = 256; im = Image.new('RGB', (4 * s, 2 * s)); d = ImageDraw.Draw(im)
    for i, (t, c) in enumerate(zip('ABCDXMAS', (RED, (40, 90, 150), GREEN, (214, 140, 40), GREEN, RED, (214, 140, 40), (40, 90, 150)))): x, y = (i % 4) * s, (i // 4) * s; d.rectangle([x, y, x + s, y + s], fill=(232, 196, 140)); d.rectangle([x + 16, y + 16, x + s - 17, y + s - 17], outline=c, width=12); d.text((x + s / 2, y + s / 2 + 4), t, font=font('Cinzel', 176), fill=c, anchor='mm', stroke_width=5, stroke_fill=c)
    speckle(im, .12, 9, (60, 20, 6)).save(f'{G}/santa_blocks.jpg', quality=94)


def stalls():
    """The names over the reindeer's stalls. Eight plates, two across, each 0.62 by 0.15 metres."""
    w, h = 1240, 1200; im = Image.new('RGB', (w, h), (92, 46, 26)); d = ImageDraw.Draw(im)
    for i, t in enumerate('Dasher Dancer Prancer Vixen Comet Cupid Donner Blitzen'.split()): x, y = (i % 2) * 620, (i // 2) * 300; d.rectangle([x + 12, y + 12, x + 608, y + 288], outline=GOLD, width=8); fit(d, x + 310, y + 154, t.upper(), 130, (250, 222, 150), 520); [d.ellipse([x + 310 + s * 272 - 9, y + 150 - 9, x + 310 + s * 272 + 9, y + 150 + 9], fill=GOLD) for s in (-1, 1)]
    speckle(im, .16, 4).save(f'{G}/santa_stalls.jpg', quality=94)


def straw():
    """Packed straw, thousands of stalks lying mostly one way. Tiles."""
    n = 1024; im = Image.new('RGB', (n, n), (120, 84, 34)); d = ImageDraw.Draw(im); R = random.Random(8)
    for k in range(9000):
        t = k / 9000; x, y, a, l = R.uniform(0, n), R.uniform(0, n), R.gauss(0, .30), R.uniform(50, 190); v = R.uniform(.55, .8) + .45 * t * R.uniform(.5, 1); c = tuple(int(min(255, q * v)) for q in R.choice(((226, 178, 88), (238, 198, 112), (205, 152, 66), (244, 214, 140)))); dx, dy = l * math.cos(a), l * math.sin(a); w = R.choice((3, 4, 5))
        for ox in (-n, 0, n):
            for oy in (-n, 0, n):
                if -200 < x + ox < n + 200 and -200 < y + oy < n + 200: d.line([(x + ox, y + oy + 2), (x + ox + dx, y + oy + dy + 2)], fill=tuple(q // 2 for q in c), width=w); d.line([(x + ox, y + oy), (x + ox + dx, y + oy + dy)], fill=c, width=w)
    im.save(f'{G}/santa_straw.jpg', quality=93)


PARTS = dict(straw=('santa_straw.jpg', straw), front=('santa_front.jpg', front), papers=('santa_paper2.jpg', papers), rug=('santa_rug.jpg', rug), wraps=('santa_wrap3.jpg', wraps), branch=('santa_fir.png', branch), prints=('santa_print2.jpg', prints), scroll=('santa_list.jpg', scroll), blocks=('santa_blocks.jpg', blocks), stalls=('santa_stalls.jpg', stalls))


def make(force=()):
    me = os.path.getmtime(__file__)
    for k, (f, fn) in PARTS.items():
        if k in force or not os.path.exists(f'{G}/{f}'): fn(); print('painted', k, flush=True)


if __name__ == '__main__':
    import sys; make(sys.argv[1:] or PARTS)
