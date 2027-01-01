"""Painted things for the Time Machine: travel posters for seven ages (and a quiet beach), blueprints, a chalkboard, gear wallpaper, a rug, clock faces and the rain on a skylight."""
import math, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from santart import fit, speckle, font, cloudy, rgb
from sleuthart import old
G = os.environ['ASSETS'] + '/gen'; PW, PH = 704, 960; S2 = 2
INK, CREAM, GOLD, COPPER, PETROL, TEAL, RED = (26, 22, 30), (247, 236, 208), (232, 184, 88), (196, 112, 62), (16, 58, 70), (28, 112, 116), (186, 52, 42)
mix = lambda a, b, t: tuple(a[i] + (b[i] - a[i]) * t for i in range(3)); I3 = lambda c: tuple(int(max(0, min(255, q))) for q in c)


class Page:
    """A drawing surface 1 wide and as tall as it needs to be, drawn big and shrunk, with y going down."""
    def __init__(s, w, h, top, bottom, mid=None):
        s.w, s.h = w * S2, h * S2; t = np.linspace(0, 1, s.h)[:, None]; a = np.array(top, 'f4'); b = np.array(bottom, 'f4')
        g = a + (b - a) * t if mid is None else np.where(t < .5, a + (np.array(mid, 'f4') - a) * t * 2, np.array(mid, 'f4') + (b - np.array(mid, 'f4')) * (t * 2 - 1)); s.im = Image.fromarray(np.repeat(g[:, None, :], s.w, 1).clip(0, 255).astype('uint8')); s.d = ImageDraw.Draw(s.im); s.H = h / w
    def P(s, L): return [(x * s.w, y * s.w) for x, y in L]
    def poly(s, L, c): s.d.polygon(s.P(L), fill=I3(c))
    def disc(s, x, y, r, c, ry=None): ry = ry or r; s.d.ellipse([*s.P([(x - r, y - ry)])[0], *s.P([(x + r, y + ry)])[0]], fill=I3(c))
    def line(s, L, w, c, cap=True):
        s.d.line(s.P(L), fill=I3(c), width=max(1, round(w * s.w)), joint='curve')
        if cap: [s.disc(x, y, w / 2, c) for x, y in (L[0], L[-1])]
    def box(s, x0, y0, x1, y1, c, r=0): (s.d.rounded_rectangle if r else s.d.rectangle)([*s.P([(x0, y0)])[0], *s.P([(x1, y1)])[0]], **({'radius': r * s.w} if r else {}), fill=I3(c))
    def limb(s, L, c, n=40):
        """A tapering curve: [(x, y, width), ...] joined smoothly."""
        L = np.array(L, 'f8'); t = np.linspace(0, len(L) - 1, n * (len(L) - 1)); q = []
        for u in t:
            i = min(len(L) - 2, int(u)); f = u - i; p0, p1, p2, p3 = L[max(0, i - 1)], L[i], L[i + 1], L[min(len(L) - 1, i + 2)]; q.append(.5 * (2 * p1 + (p2 - p0) * f + (2 * p0 - 5 * p1 + 4 * p2 - p3) * f * f + (3 * p1 - p0 - 3 * p2 + p3) * f ** 3))
        for x, y, r in q: s.disc(x, y, max(.0006, r / 2), c)
    def rays(s, x, y, n, c, a=.16, r=2.0, off=0):
        o = Image.new('L', s.im.size, 0); d = ImageDraw.Draw(o)
        for i in range(n): t = 2 * math.pi * (i + off) / n; w = math.pi / n * .5; d.polygon(s.P([(x, y), (x + r * math.cos(t - w), y + r * math.sin(t - w)), (x + r * math.cos(t + w), y + r * math.sin(t + w))]), fill=int(255 * a))
        s.im.paste(Image.new('RGB', s.im.size, I3(c)), (0, 0), o); s.d = ImageDraw.Draw(s.im)
    def glow(s, x, y, r, c, a=.6):
        yy, xx = np.mgrid[0:s.h, 0:s.w] / s.w; g = np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / r ** 2)[..., None] * a; A = np.asarray(s.im, 'f4'); s.im = Image.fromarray((A * (1 - g) + np.array(c, 'f4') * g).clip(0, 255).astype('uint8')); s.d = ImageDraw.Draw(s.im)
    def hills(s, y, amp, c, seed, n=5, flat=None):
        R = random.Random(seed); K = [(R.uniform(1, 1 + n * 1.3), R.uniform(0, 6.28), R.uniform(.3, 1)) for _ in range(n)]; X = np.linspace(0, 1, 160); Y = y + amp * sum(k * np.sin(f * X * 6.28 + p) / (1 + f * .4) for f, p, k in K); s.poly([(0, s.H), *[(float(a), float(b)) for a, b in zip(X, Y)], (1, s.H)], c); return lambda x: float(np.interp(x, X, Y))
    def cloud(s, x, y, w, c, seed=0):
        R = random.Random(seed); s.box(x - w / 2, y - w * .05, x + w / 2, y + w * .05, c, w * .05); [s.disc(x + w * (i / 5 - .5) * .72, y - w * .04, w * R.uniform(.09, .17), c) for i in range(6)]
    def palm(s, x, y, h, c, lean=.1, seed=0, n=9):
        R = random.Random(seed); s.limb([(x, y, h * .07), (x + lean * h * .4, y - h * .5, h * .05), (x + lean * h, y - h, h * .035)], c); tx, ty = x + lean * h, y - h
        for i in range(n):
            a = -math.pi * (i + .5) / n + R.uniform(-.1, .1); L = h * R.uniform(.40, .52); P = [(tx + L * u * math.cos(a) * 1.05, ty + L * u * math.sin(a) * .7 + L * .62 * u * u) for u in np.linspace(0, 1, 14)]
            for (x0, y0), (x1, y1), u in zip(P, P[1:], np.linspace(0, 1, 13)):
                w = L * .17 * math.sin(math.pi * min(1, .15 + .85 * u)); s.poly([(x0, y0), (x1, y1), (x1 - w * .1, y1 + w), (x0 - w * .2, y0 + w * .8)], c); s.poly([(x0, y0), (x1, y1), (x1 + w * .25, y1 - w * .35)], c)
    def birds(s, L, c, r=.02):
        for x, y, k in L: s.line([(x - r * k, y - r * k * .5), (x - r * k * .4, y - r * k * .62), (x, y), (x + r * k * .4, y - r * k * .62), (x + r * k, y - r * k * .5)], .0035 * k, c)
    def done(s): return s.im


def dinos(w, h):
    p = Page(w, h, (250, 214, 130), (236, 120, 74), (250, 170, 96)); p.rays(.62, .46, 26, (255, 240, 190), .30); p.disc(.62, .40, .17, (255, 238, 186)); H = p.H; c = (176, 82, 74)
    p.poly([(.02, .84), (.24, .40), (.27, .385), (.31, .40), (.345, .385), (.37, .41), (.60, .84)], c); p.poly([(.31, .40), (.345, .385), (.37, .41), (.60, .84), (.40, .84)], (150, 62, 68)); p.poly([(.262, .388), (.31, .405), (.352, .388), (.345, .47), (.325, .45), (.318, .56), (.300, .47), (.285, .50)], (255, 176, 84)); [p.disc(.31 + .045 * math.sin(i * 1.3) + i * .012, .355 - i * .040, .035 + i * .0095, mix((255, 214, 170), (196, 116, 108), i / 7)) for i in range(7)][:0]
    p.hills(.80, .05, (150, 84, 78), 3); p.hills(.90, .04, (96, 92, 74), 6); k = (44, 74, 66); y = .98      # the long-necked one, stood in the ferns
    p.limb([(.96, .97, .010), (.86, .955, .030), (.77, .90, .075), (.66, .82, .17), (.55, .78, .22), (.45, .79, .19), (.38, .74, .11), (.325, .60, .062), (.30, .42, .046), (.265, .285, .042), (.215, .250, .044), (.170, .268, .034)], k); p.disc(.205, .252, .032, k, .026); [p.limb([(x, .84, .085), (x + .004, .95, .060), (x, y + .06, .062)], k) for x in (.46, .53, .63, .70)]; p.disc(.213, .243, .0065, (255, 236, 190)); p.disc(.211, .243, .0032, INK); p.line([(.158, .275), (.182, .279)], .003, (20, 40, 38))
    for i in range(7): x = .36 + i * .055; p.disc(x + .02, .705 + .05 * math.sin(i * 1.1) + .03, .014, (70, 108, 88))
    p.poly([(.70, .20), (.80, .165), (.86, .19), (.985, .135), (.90, .215), (.862, .235), (.84, .225), (.815, .215)], (120, 62, 66)); p.poly([(.862, .19), (.905, .178), (.945, .197), (.90, .203)], (120, 62, 66)); f = (22, 48, 44); p.hills(1.09, .03, f, 9)
    R = random.Random(4)
    for i in range(15):      # ferns in front
        x0 = i / 14 + R.uniform(-.03, .03); L = R.uniform(.12, .22)
        for a in (-2.2, -1.85, -1.5, -1.2, -.9): P = [(x0 + L * u * math.cos(a), 1.12 + L * u * math.sin(a) + L * .35 * u * u) for u in np.linspace(0, 1, 11)]; [p.line([(x, y_), (x + .030 * (1 - j / 11) * s, y_ - .008)], .0052, f) for j, (x, y_) in enumerate(P) for s in (-1, 1)]; p.line(P, .005, f)
    return p.done()
def pharaohs(w, h):
    p = Page(w, h, (64, 150, 170), (250, 206, 130), (214, 206, 160)); p.rays(.28, .30, 24, (255, 246, 200), .26); p.disc(.28, .30, .105, (255, 244, 200))
    for x, y, s, a, b in ((.80, .84, .30, (222, 160, 92), (184, 116, 70)), (.44, .86, .44, (240, 184, 108), (196, 126, 74))): p.poly([(x - s, y), (x, y - s * 1.22), (x + s * .18, y)], a); p.poly([(x, y - s * 1.22), (x + s * .18, y), (x + s * .86, y)], b); [p.line([(x - s * (1 - t), y - s * 1.22 * t), (x + s * .18 * (1 - t), y - s * 1.22 * t)], .0016, mix(a, b, .45), False) for t in np.linspace(.06, .92, 15)]; p.poly([(x - s * .11, y - s * 1.22 * .89), (x, y - s * 1.22), (x + s * .02, y - s * 1.22 * .89)], (255, 236, 176))
    p.hills(.84, .018, (226, 168, 96), 2); k = (118, 66, 54)      # three camels on the ridge
    for i, x in enumerate((.56, .70, .84)):
        y = .835; s = .070; p.limb([(x - s * .62, y - s * .62, s * .30), (x - s * .2, y - s * .74, s * .42), (x + s * .10, y - s * .98, s * .34), (x + s * .42, y - s * .70, s * .36), (x + s * .62, y - s * .62, s * .2)], k); p.limb([(x - s * .60, y - s * .62, s * .20), (x - s * .92, y - s * .60, s * .15), (x - s * 1.02, y - s * 1.05, s * .12), (x - s * 1.22, y - s * 1.06, s * .13)], k); [p.line([(x + q * s, y - s * .55), (x + q * s * 1.06, y + .004)], .008, k) for q in (-.5, -.3, .36, .54)]; p.box(x - s * .12, y - s * 1.28, x + s * .30, y - s * .84, (186, 52, 42) if i % 2 else (28, 112, 116), .006)
    p.box(0, .93, 1, p.H, (40, 126, 138)); [p.line([(random.Random(i).uniform(0, .9), .945 + .021 * i), (random.Random(i).uniform(0, .9) + .16, .945 + .021 * i)], .0035, (120, 196, 190)) for i in range(11)]; p.poly([(0, .90), (1, .915), (1, .942), (.6, .935), (.3, .95), (0, .938)], (106, 128, 70))
    p.poly([(.52, 1.045), (.90, 1.045), (.84, 1.085), (.57, 1.085)], (120, 62, 44)); p.poly([(.66, 1.035), (.70, .70), (.94, 1.00)], (252, 240, 210)); p.poly([(.66, 1.035), (.70, .70), (.745, 1.02)], (232, 206, 160)); p.line([(.66, 1.045), (.70, .69)], .006, (90, 48, 38)); [p.palm(x, y, s, (26, 62, 56), l, i, 10) for i, (x, y, s, l) in enumerate(((.10, 1.10, .50, .16), (.21, 1.12, .33, -.10), (.02, 1.13, .36, .05)))]; return p.done()
def knights(w, h):
    p = Page(w, h, (34, 62, 118), (248, 196, 150), (150, 140, 176)); p.rays(.5, .56, 22, (255, 224, 180), .18); p.cloud(.16, .30, .26, (196, 178, 196), 1); p.cloud(.86, .22, .24, (150, 148, 188), 2); p.hills(.74, .05, (122, 128, 160), 5); a, b, r = (236, 222, 204), (188, 172, 178), (170, 54, 56); p.poly([(.12, .90), (.30, .74), (.70, .72), (.92, .92)], (84, 112, 96))
    def tower(x, w_, y0, y1, roof=None, flag=RED):
        p.box(x - w_, y0, x + w_, y1, a); p.box(x + w_ * .25, y0, x + w_, y1, b); m = 5; [p.box(x - w_ * 1.18 + 2.36 * w_ * i / m, y0 - w_ * .42, x - w_ * 1.18 + 2.36 * w_ * (i + .55) / m, y0 + .001, a if i < 3 else b) for i in range(m)]; p.box(x - w_ * 1.18, y0, x + w_ * 1.18, y0 + w_ * .30, a); p.box(x + w_ * .25, y0, x + w_ * 1.18, y0 + w_ * .30, b)
        if roof: p.poly([(x - w_ * .98, y0), (x, y0 - roof), (x + w_ * .98, y0)], r); p.poly([(x + w_ * .2, y0), (x, y0 - roof), (x + w_ * .98, y0)], (128, 36, 48))
        t = y0 - (roof or w_ * .4); p.line([(x, t + .01), (x, t - .09)], .005, INK); p.poly([(x, t - .09), (x + .085, t - .070), (x, t - .045)], flag); [p.box(x - w_ * .18, y0 + w_ * q, x + w_ * .10, y0 + w_ * (q + .55), (74, 62, 92), w_ * .13) for q in ((.7, 2.0) if y1 - y0 > w_ * 3.4 else (.8,))]
    p.box(.30, .56, .72, .80, a); [p.box(.30 + .042 * i, .538, .30 + .042 * i + .024, .562, a) for i in range(10)]; tower(.50, .085, .36, .78, .17, GOLD); tower(.30, .058, .46, .84, .14); tower(.72, .062, .43, .83, .15, TEAL); tower(.595, .032, .30, .50, .10); p.box(.455, .67, .545, .82, (74, 44, 46), .045); [p.line([(.455 + .0225 * i, .69), (.455 + .0225 * i, .80)], .003, INK) for i in range(1, 4)]; p.hills(.86, .025, (62, 100, 82), 8); p.limb([(.50, .815, .030), (.53, .85, .040), (.66, .885, .060), (.72, .94, .090), (.64, 1.02, .14), (.62, 1.12, .20)], (222, 190, 140)); p.hills(1.06, .012, (30, 66, 62), 12)
    k, x, y = (24, 26, 42), .30, 1.03      # a knight on a horse, off to somewhere important
    p.limb([(x - .145, y - .17, .03), (x - .10, y - .185, .095), (x, y - .17, .100), (x + .085, y - .19, .105), (x + .13, y - .26, .065), (x + .165, y - .315, .050), (x + .215, y - .285, .034)], k); [p.limb([(x + q, y - .15, .040), (x + q + m, y - .07, .024), (x + q + o, y + .004, .022)], k) for q, m, o in ((-.115, -.02, -.01), (-.085, .01, -.005), (.085, .045, .025), (.115, .01, .012))]; p.poly([(x + .150, y - .335), (x + .158, y - .375), (x + .178, y - .335)], k); p.limb([(x - .15, y - .18, .022), (x - .20, y - .13, .030), (x - .205, y - .05, .012)], k); p.poly([(x - .13, y - .20), (x + .10, y - .215), (x + .115, y - .08), (x - .13, y - .07)], RED); [p.poly([(x - .13 + .049 * i, y - .078), (x - .081 + .049 * i, y - .078), (x - .105 + .049 * i, y - .045)], RED) for i in range(5)]; [p.disc(x - .09 + .075 * i, y - .14, .017, GOLD) for i in range(3)]
    p.limb([(x - .015, y - .21, .075), (x - .01, y - .31, .075)], (176, 184, 196)); p.disc(x - .002, y - .375, .036, (196, 204, 214), .042); p.box(x - .004, y - .385, x + .036, y - .373, INK); p.limb([(x - .01, y - .415, .016), (x - .05, y - .455, .030), (x - .095, y - .43, .012)], RED); p.limb([(x + .005, y - .30, .030), (x + .055, y - .265, .022)], (160, 168, 182)); p.line([(x + .035, y - .20), (x + .095, y - .60)], .009, (150, 92, 52)); p.poly([(x + .083, y - .595), (x + .102, y - .665), (x + .109, y - .590)], (214, 220, 226)); p.poly([(x + .090, y - .56), (x + .005, y - .535), (x + .030, y - .50), (x + .002, y - .465), (x + .077, y - .475)], GOLD); p.poly([(x - .075, y - .30), (x - .005, y - .30), (x - .008, y - .23), (x - .04, y - .195), (x - .072, y - .23)], TEAL); p.line([(x - .04, y - .295), (x - .04, y - .205)], .008, CREAM, False); p.line([(x - .07, y - .262), (x - .01, y - .262)], .008, CREAM, False); return p.done()
def pirates(w, h):
    p = Page(w, h, (10, 24, 56), (70, 150, 158), (22, 76, 112)); p.glow(.66, .30, .30, (250, 236, 180), .45); p.disc(.66, .30, .145, (252, 240, 196)); [p.disc(.66 + a, .30 + b, r, (236, 218, 166)) for a, b, r in ((-.05, -.03, .03), (.05, .04, .022), (.03, -.07, .015), (-.02, .07, .018))]; R = random.Random(2)
    for _ in range(70): x, y = R.random(), R.uniform(0, .55); r = R.uniform(.0012, .0035); p.disc(x, y, r, (230, 236, 250)) if (x - .66) ** 2 + (y - .3) ** 2 > .04 else None
    p.box(0, .80, 1, p.H, (16, 74, 96)); [p.line([(.66 - w_ + R.uniform(-.03, .03), y), (.66 + w_ + R.uniform(-.03, .03), y)], .006, (236, 226, 170)) for y, w_ in ((.815, .15), (.838, .12), (.862, .14), (.89, .08), (.922, .11), (.955, .06), (1.0, .09))]; k = (20, 18, 30); c, s = (244, 230, 200), (206, 184, 158); X, Y = .42, .90
    p.poly([(X - .30, Y - .145), (X - .285, Y - .02), (X - .23, Y + .055), (X + .22, Y + .055), (X + .31, Y - .07), (X + .33, Y - .085), (X + .12, Y - .075), (X - .12, Y - .07), (X - .15, Y - .145)], (92, 46, 36)); p.poly([(X - .30, Y - .145), (X - .15, Y - .145), (X - .12, Y - .07), (X + .12, Y - .075), (X + .33, Y - .085), (X + .318, Y - .070), (X + .12, Y - .055), (X - .13, Y - .050), (X - .16, Y - .122), (X - .296, Y - .122)], GOLD); [p.box(X - .10 + .068 * i, Y - .022, X - .068 + .068 * i, Y + .010, INK) for i in range(5)]; [p.box(X - .275 + .042 * i, Y - .105, X - .252 + .042 * i, Y - .072, (255, 206, 110)) for i in range(3)]; p.line([(X + .30, Y - .08), (X + .45, Y - .17)], .010, k)
    for m, t, W in ((-.17, .52, .11), (.02, .64, .145), (.19, .50, .11)):
        p.line([(X + m, Y - .07), (X + m, Y - t - .04)], .010, k); n = 3 if t > .6 else 2
        for i in range(n): z0 = Y - .12 - (t - .10) * i / n; z1 = Y - .12 - (t - .10) * (i + .88) / n; a, b = W * (1 - .17 * i), W * (1 - .17 * (i + 1)); P = [(X + m - a + .03 * math.sin(math.pi * u) * 1.5, z0 + (z1 - z0) * u) for u in np.linspace(0, 1, 12)] + [(X + m + b + .0 + .055 * math.sin(math.pi * u), z1 + (z0 - z1) * u) for u in np.linspace(0, 1, 12)]; p.poly(P, c); p.poly([(X + m + b * .35, z1)] + P[12:] + [(X + m + a * .45, z0)], s); p.line([(X + m - b - .01, z1), (X + m + b + .01, z1)], .007, k)
        p.poly([(X + m, Y - t - .04), (X + m + .09, Y - t - .025), (X + m, Y - t + .005)], INK if m == .02 else RED)
    p.disc(X + .055, Y - .655, .010, CREAM); p.poly([(X + .22, Y - .50), (X + .44, Y - .165), (X + .23, Y - .20)], c); [p.line([(X + a, Y - .09), (X + b, Y - t)], .0026, k, False) for a, b, t in ((-.28, -.17, .50), (.10, .02, .60), (-.08, .02, .60), (.26, .19, .48))]
    for j, (y, q) in enumerate(((.965, (12, 62, 84)), (1.03, (8, 48, 70)), (1.10, (6, 36, 56)))): P = [(x, y + .012 * math.cos(x * 44 + j * 2)) for x in np.linspace(0, 1, 140)]; p.poly([(0, p.H), *P, (1, p.H)], q); p.line(P, .0038, (112, 190, 190), False)
    p.poly([(.70, 1.06), (.78, 1.015), (.90, .99), (1, .985), (1, 1.08), (.72, 1.08)], (226, 186, 116)); p.palm(.89, 1.01, .34, (8, 26, 34), -.14, 3); p.box(.80, .985, .868, 1.022, (110, 58, 38), .004); p.box(.80, .968, .868, .992, (138, 74, 44), .012); p.box(.829, .985, .839, 1.002, GOLD); return p.done()
def steam(w, h):
    p = Page(w, h, (246, 214, 158), (210, 112, 84), (240, 168, 112)); p.rays(.5, .74, 28, (255, 244, 206), .24); p.hills(.66, .07, (196, 126, 110), 4); p.hills(.76, .05, (140, 92, 98), 7); k = (26, 28, 42)
    X, Y = .5, .80; R = random.Random(8)      # steam first, behind the engine
    for i in range(26): t = i / 25; p.disc(X - .02 + .36 * t ** 1.3 * (1 if i % 2 else .55) + R.uniform(-.03, .03), .345 - .30 * t + R.uniform(-.02, .02), .045 + .10 * t, mix((255, 250, 240), (246, 214, 180), R.random() * .8))
    p.box(0, 1.02, 1, p.H, (88, 62, 70)); p.poly([(.20, p.H), (.40, .985), (.60, .985), (.80, p.H)], (128, 92, 86)); [p.box(.5 - .11 - .29 * t, .99 + .30 * t ** 1.5, .5 + .11 + .29 * t, .99 + .30 * t ** 1.5 + .006 + .016 * t, (58, 38, 44)) for t in np.linspace(0, 1, 9)]; [p.poly([(.5 + s * .095, .985), (.5 + s * .105, .985), (.5 + s * .275, p.H), (.5 + s * .245, p.H)], (210, 214, 222)) for s in (-1, 1)]
    g, g2 = (24, 84, 74), (16, 58, 56); p.box(X - .235, .50, X + .235, .86, g2, .02); p.box(X - .25, .475, X + .25, .515, k, .015); [p.box(X + s * .185 - .034, .545, X + s * .185 + .034, .66, (255, 222, 150), .010) for s in (-1, 1)]; p.box(X - .060, .335, X + .060, .47, k); p.box(X - .076, .318, X + .076, .345, GOLD, .008); p.disc(X, .68, .205, g); p.disc(X, .68, .205 - .016, GOLD); p.disc(X, .68, .176, k); p.disc(X, .68, .162, (44, 48, 66)); p.disc(X, .68, .030, GOLD); [p.disc(X + .145 * math.cos(a), .68 + .145 * math.sin(a), .0075, GOLD) for a in np.linspace(0, 6.28, 13)[:-1]]; p.line([(X - .10, .68), (X + .10, .68)], .013, GOLD)
    p.glow(X, .455, .11, (255, 240, 180), .8); p.disc(X, .458, .046, GOLD); p.disc(X, .458, .036, (255, 250, 214)); p.box(X - .30, .865, X + .30, .945, RED, .008); p.box(X - .30, .895, X + .30, .904, GOLD); [(p.disc(X + s * .215, .905, .038, k), p.disc(X + s * .215, .905, .026, (150, 154, 168))) for s in (-1, 1)]; [p.box(X + s * .255 - .055, .80, X + s * .255 + .055, .90, g2, .01) for s in (-1, 1)]; p.poly([(X - .20, .945), (X + .20, .945), (X + .27, 1.03), (X, 1.06), (X - .27, 1.03)], k); [p.line([(X + .050 * i, .95), (X + .066 * i, 1.045 - abs(i) * .004)], .008, GOLD) for i in range(-3, 4)]; p.box(X - .055, .845, X + .055, .878, CREAM, .006)
    for s, y0 in ((-1, 0), (1, 1)): [p.disc(.5 + s * (.30 + .05 * i), .99 + .012 * (i % 3), .055 + .012 * (i % 2), mix((255, 250, 240), (240, 206, 180), .2 * (i % 3))) for i in range(5)]
    return p.done()
def moon(w, h):
    p = Page(w, h, (6, 8, 26), (46, 44, 92), (16, 20, 56)); R = random.Random(6)
    for _ in range(170): x, y, r = R.random(), R.uniform(0, .95), R.uniform(.001, .0036) * (1 + 1.2 * (R.random() > .94)); p.disc(x, y, r, mix((180, 200, 255), (255, 244, 220), R.random()))
    p.glow(.30, .31, .28, (90, 170, 230), .55); p.disc(.30, .31, .175, (38, 104, 176)); g = (96, 168, 108)      # home, a long way off
    for L in ([(.21, .22, .05), (.25, .25, .08), (.27, .30, .05), (.30, .34, .03)], [(.30, .36, .04), (.32, .41, .055), (.315, .45, .02)], [(.37, .24, .04), (.41, .28, .07), (.42, .34, .05)]): p.limb(L, g)
    [p.limb(L, (236, 244, 250)) for L in ([(.16, .29, .010), (.24, .315, .020), (.33, .30, .010)], [(.24, .18, .008), (.32, .17, .018), (.38, .19, .008)], [(.22, .42, .008), (.29, .40, .016), (.40, .42, .009)])]; o = Image.new('L', p.im.size, 0); d = ImageDraw.Draw(o); d.ellipse([*p.P([(.125, .135)])[0], *p.P([(.475, .485)])[0]], fill=150); d.ellipse([*p.P([(.06, .09)])[0], *p.P([(.425, .455)])[0]], fill=0); o = o.filter(ImageFilter.GaussianBlur(.016 * p.w)); m = Image.new('L', p.im.size, 0); ImageDraw.Draw(m).ellipse([*p.P([(.125, .135)])[0], *p.P([(.475, .485)])[0]], fill=255); p.im.paste(Image.new('RGB', p.im.size, (8, 14, 44)), (0, 0), Image.fromarray(np.minimum(np.asarray(o), np.asarray(m)))); p.d = ImageDraw.Draw(p.im)
    p.hills(.84, .04, (150, 150, 176), 3); p.hills(.92, .03, (196, 194, 206), 5); p.hills(1.06, .02, (222, 218, 222), 9); [(p.disc(x, y, r, (160, 158, 180), r * .30), p.disc(x + r * .08, y + r * .05, r * .86, (132, 130, 158), r * .22)) for x, y, r in ((.14, .99, .08), (.50, 1.10, .11), (.90, 1.03, .07), (.34, .93, .035), (.97, .90, .05))]
    X, Y = .72, .99; w_, s_ = (246, 240, 228), (196, 190, 198)      # a proper rocket, red fins and all
    p.poly([(X - .07, Y - .20), (X - .15, Y - .02), (X - .15, Y + .015), (X - .05, Y - .07)], RED); p.poly([(X + .07, Y - .20), (X + .15, Y - .02), (X + .15, Y + .015), (X + .05, Y - .07)], (140, 32, 36)); P = [(X - .088 * max(0, math.sin(math.pi * (.20 + .30 * min(1, u / .42)) if u < .42 else math.pi * (.5 + .5 * (u - .42) / .58))) ** .72, Y - .06 - .62 * u) for u in np.linspace(0, 1, 60)]; p.poly(P + [(2 * X - a, b) for a, b in P[::-1]], w_); p.poly([(X + .022, b) for a, b in P if X + .022 < 2 * X - a] + [(2 * X - a, b) for a, b in P[::-1] if X + .022 < 2 * X - a], s_); N = [(a, b) for a, b in P if b < Y - .50]; p.poly(N + [(2 * X - a, b) for a, b in N[::-1]], RED); p.disc(X, Y - .38, .036, GOLD); p.disc(X, Y - .38, .026, (70, 150, 190)); p.disc(X - .008, Y - .388, .008, (220, 240, 250)); p.poly([(X - .022, Y - .22), (X + .022, Y - .22), (X + .012, Y + .02), (X - .012, Y + .02)], (160, 40, 40)); p.box(X - .035, Y - .07, X + .035, Y - .045, (90, 88, 110)); p.line([(X - .075, Y - .15), (X + .075, Y - .15)], .008, RED, False)
    x, y = .33, 1.02; c, e = (250, 248, 244), (206, 204, 214)      # somebody waving
    p.box(x - .050, y - .165, x + .050, y - .055, e, .02); [p.limb([(x + s * .022, y - .07, .040), (x + s * .028, y - .005, .036)], c) for s in (-1, 1)]; [p.box(x + s * .030 - .025, y - .008, x + s * .030 + .027, y + .014, e, .01) for s in (-1, 1)]; p.box(x - .040, y - .160, x + .040, y - .060, c, .022); p.disc(x, y - .195, .046, c); p.box(x - .030, y - .218, x + .034, y - .172, (226, 160, 70), .02); p.box(x - .024, y - .213, x + .004, y - .196, (255, 222, 150), .008); p.limb([(x + .04, y - .145, .030), (x + .085, y - .185, .026), (x + .088, y - .250, .026)], c); p.limb([(x - .04, y - .140, .030), (x - .075, y - .10, .026), (x - .062, y - .055, .026)], c); p.box(x - .018, y - .135, x + .018, y - .112, RED, .004); p.line([(x - .13, y + .01), (x - .13, y - .27)], .006, (200, 204, 216)); p.poly([(x - .13, y - .27), (x - .03, y - .262), (x - .035, y - .212), (x - .13, y - .205)], TEAL); p.disc(x - .083, y - .237, .016, GOLD); return p.done()
def robots(w, h):
    p = Page(w, h, (120, 206, 206), (250, 232, 190), (196, 230, 212)); p.rays(.5, .62, 30, (255, 255, 240), .30); p.cloud(.18, .20, .24, (244, 252, 248), 4); p.cloud(.84, .33, .22, (236, 248, 244), 5); k = (70, 138, 150)
    for x, w_, t, c in ((.10, .050, .40, (132, 190, 192)), (.24, .036, .30, (110, 174, 180)), (.90, .055, .36, (128, 188, 190)), (.77, .036, .24, (108, 172, 180)), (.36, .030, .42, (150, 204, 200)), (.66, .030, .38, (150, 204, 200))): p.poly([(x - w_, .95), (x - w_ * .55, t + .06), (x + w_ * .55, t + .06), (x + w_, .95)], c); p.disc(x, t + .05, w_ * 1.15, c, w_ * .55); p.disc(x, t + .035, w_ * .7, mix(c, (255, 255, 255), .3), w_ * .45); p.line([(x, t + .02), (x, t - .05)], .004, c); [p.line([(x - w_ * .45, y), (x + w_ * .45, y)], .005, (255, 246, 206), False) for y in np.arange(t + .12, .88, .045)]
    p.line([(0, .60), (.5, .52), (1, .62)], .008, (176, 216, 208)); [(p.disc(x, y, .020, RED, .011), p.disc(x, y - .007, .010, (255, 240, 200), .008)) for x, y in ((.15, .565), (.44, .517), (.83, .571))]; p.hills(.90, .025, (120, 186, 124), 3); p.hills(1.02, .02, (70, 144, 104), 6); X, Y = .5, 1.06; c, e = (226, 232, 232), (168, 184, 192)      # he's brought you a flower
    [(p.limb([(X + s * .065, Y - .17, .050), (X + s * .070, Y - .03, .046)], e), p.box(X + s * .070 - .050, Y - .035, X + s * .070 + .050, Y + .012, (108, 124, 140), .018)) for s in (-1, 1)]; p.box(X - .135, Y - .46, X + .135, Y - .15, c, .045); p.box(X + .02, Y - .46, X + .135, Y - .15, e, .045); p.box(X, Y - .46, X + .066, Y - .15, c); p.box(X - .075, Y - .40, X + .075, Y - .27, (40, 62, 82), .014); p.disc(X - .036, Y - .335, .022, GOLD); p.line([(X - .036, Y - .335), (X - .024, Y - .349)], .004, INK); [p.box(X + .008 + .020 * i, Y - .300 - .018 * ((i * 2) % 3 + 1), X + .022 + .020 * i, Y - .295, (110, 230, 200)) for i in range(3)]; p.disc(X, Y - .215, .013, RED); p.box(X - .030, Y - .50, X + .030, Y - .455, (108, 124, 140)); p.box(X - .118, Y - .675, X + .118, Y - .495, c, .050); p.box(X + .01, Y - .675, X + .118, Y - .495, e, .05); p.box(X, Y - .675, X + .062, Y - .495, c); p.box(X - .092, Y - .642, X + .092, Y - .552, (30, 48, 66), .038)
    for s in (-1, 1): p.disc(X + s * .043, Y - .598, .024, (120, 240, 226)); p.disc(X + s * .043 - .007, Y - .606, .008, (240, 255, 252)); p.disc(X + s * .128, Y - .585, .020, RED, .030)
    p.line([(X - .035 + .007 * i, Y - .532 + .010 * math.sin(math.pi * i / 10)) for i in range(11)], .006, (60, 80, 98)); p.line([(X, Y - .67), (X, Y - .735)], .007, e); p.disc(X, Y - .745, .018, GOLD); p.limb([(X + .135, Y - .41, .040), (X + .215, Y - .36, .034), (X + .235, Y - .46, .034)], e); p.disc(X + .236, Y - .475, .026, (108, 124, 140)); p.line([(X + .236, Y - .46), (X + .240, Y - .60)], .006, (44, 120, 72)); p.poly([(X + .238, Y - .525), (X + .278, Y - .555), (X + .262, Y - .515)], (44, 120, 72)); [p.disc(X + .240 + .030 * math.cos(a), Y - .625 + .030 * math.sin(a), .020, (246, 120, 130)) for a in np.linspace(0, 6.28, 7)[:-1]]; p.disc(X + .240, Y - .625, .017, GOLD); p.limb([(X - .135, Y - .41, .040), (X - .195, Y - .31, .034), (X - .185, Y - .20, .034)], c); p.disc(X - .184, Y - .185, .026, (108, 124, 140)); R = random.Random(3)
    for _ in range(40): x = R.random(); y = R.uniform(1.06, 1.16); p.disc(x, y, .008, ((250, 210, 90), (250, 250, 244), (246, 130, 120))[R.randrange(3)]) if abs(x - .5) > .14 else None
    return p.done()
def dodoland(w, h):
    p = Page(w, h, (72, 168, 206), (252, 238, 200), (180, 222, 220)); p.rays(.74, .44, 24, (255, 250, 220), .28); p.disc(.74, .34, .095, (255, 248, 214)); p.cloud(.24, .24, .30, (250, 252, 250), 7); p.poly([(.0, .74), (.14, .52), (.22, .58), (.30, .44), (.40, .60), (.56, .74)], (96, 150, 140)); p.poly([(.30, .44), (.40, .60), (.56, .74), (.34, .74)], (72, 124, 124)); p.box(0, .735, 1, .90, (40, 160, 172)); p.box(0, .80, 1, .90, (88, 196, 190)); P = [(x, .865 + .018 * math.sin(x * 9)) for x in np.linspace(0, 1, 60)]; p.poly([(0, p.H), *P, (1, p.H)], (242, 214, 158)); p.line(P, .010, (252, 252, 244), False)
    X, Y = .50, 1.08; b, l, g, n = (126, 138, 156), (196, 202, 210), (224, 166, 70), (74, 84, 72)
    [(p.limb([(X + s, Y - .16, .050), (X + s + .008, Y - .02, .030)], g), [p.limb([(X + s + .008, Y - .012, .022), (X + s + q, Y + .008, .013)], g) for q in (-.040, .034, .058)]) for s in (-.035, .065)]; [p.limb([(X + .15, Y - .29, .024), (X + .185 + .018 * i, Y - .375 - .012 * (i % 3), .024)] + [(X + .215 + .024 * i + .030 * (1 - j * .13) * math.cos(-2.6 + j * .9), Y - .395 - .010 * (i % 3) + .030 * (1 - j * .13) * math.sin(-2.6 + j * .9), .017 - .0022 * j) for j in range(6)], (232, 218, 190) if i % 2 else CREAM) for i in range(5)]; p.disc(X + .035, Y - .25, .165, b, .135); p.disc(X - .025, Y - .225, .125, l, .110); p.limb([(X - .07, Y - .30, .13), (X - .105, Y - .40, .095), (X - .095, Y - .50, .090)], l); p.disc(X - .095, Y - .535, .070, b, .065); p.disc(X - .118, Y - .520, .050, (222, 204, 174), .047); p.limb([(X - .135, Y - .520, .060), (X - .195, Y - .515, .045), (X - .235, Y - .500, .060), (X - .252, Y - .462, .020)], n); p.limb([(X - .140, Y - .515, .058), (X - .185, Y - .515, .046)], (214, 178, 96)); p.disc(X - .112, Y - .545, .018, (255, 252, 244)); p.disc(X - .116, Y - .545, .011, INK); p.disc(X - .119, Y - .549, .004, (255, 255, 255)); p.disc(X + .085, Y - .245, .060, (100, 112, 132), .078); [p.limb([(X + .075 + .014 * i, Y - .20 + .004 * i, .022), (X + .118 + .012 * i, Y - .155 - .012 * i, .010)], CREAM) for i in range(3)]; p.palm(.90, 1.02, .50, (30, 86, 70), -.10, 5, 10); p.palm(1.0, 1.06, .36, (24, 70, 62), .02, 8); return p.done()


SCENES = (dinos, pharaohs, knights, pirates, steam, moon, robots, dodoland)
WORDS = (('SEE THE', 'DINOSAURS', 'from a sensible distance'), ('VISIT THE', 'PHARAOHS', 'bring a hat'), ('RIDE WITH THE', 'KNIGHTS', 'own horse preferred'), ('SAIL WITH THE', 'PIRATES', 'no refunds'), ('THE AGE OF', 'STEAM', 'mind the cinders'), ('ONE SMALL STEP TO', 'THE MOON', 'please hold on'), ('MEET THE', 'ROBOTS', 'they are very polite'), ('MAURITIUS', '1660', 'quiet. some birds'))
def poster(k, im):
    w, h = PW * S2, PH * S2; b = int(.040 * w); o = Image.new('RGB', (w, h), CREAM); a = h - int(.235 * w) - b; q = im.crop((0, 0, im.width, int(im.width * (a - b) / (w - 2 * b)))).resize((w - 2 * b, a - b), Image.LANCZOS); o.paste(q, (b, b)); d = ImageDraw.Draw(o); d.rectangle((b, b, w - b - 1, a - 1), outline=INK, width=5); u, t, s = WORDS[k]; y = a; c = (PETROL, (150, 70, 36), (110, 32, 40), (18, 44, 76), (38, 70, 58), (30, 28, 70), (24, 96, 104), (30, 96, 92))[k]; d.rectangle((b, a + int(.016 * w), w - b - 1, h - b), fill=c); m = lambda s_, f, z, yy, col: fit(d, w / 2, yy, s_, z, col, int(w * .84), f)
    m(u, 'Cinzel', int(.034 * w), a + .047 * w, GOLD); m(t, 'Cinzel', int(.118 * w), a + .119 * w, CREAM); m(s, 'IMFeENit28P', int(.046 * w), a + .195 * w, (255, 226, 160)); return o.resize((PW, PH), Image.LANCZOS)
def ages():
    o = Image.new('RGB', (PW * 4, PH * 2)); v = Image.new('RGB', (1024 * 4, 1024 * 2))
    for k, f in enumerate(SCENES):
        im = f(PW, PH); o.paste(poster(k, im), (PW * (k % 4), PH * (k // 4))); w = im.width; top = (int(.10 * w), int(.08 * w), int(.10 * w), int(.10 * w), int(.10 * w), int(.10 * w), int(.12 * w), int(.12 * w))[k]; v.paste(im.crop((0, top, w, top + w)).resize((1024, 1024), Image.LANCZOS), (1024 * (k % 4), 1024 * (k // 4)))
    old(o, .10, 3, .10).save(f'{G}/chr_ages.jpg', quality=93); v.save(f'{G}/chr_views.jpg', quality=92)


# ---- everything else on the Professor's walls
def cogs(d, x, y, r, n, c, w, hub=.3, spokes=5, a0=0.0, fill=None):
    """A gear wheel in outline."""
    P = []
    for i in range(n):
        for q, k in ((-.30, .88), (-.18, 1), (.18, 1), (.30, .88)): a = a0 + 2 * math.pi * (i + q) / n; P.append((x + r * k * math.cos(a), y + r * k * math.sin(a)))
    d.polygon(P, fill=fill, outline=c, width=w); d.ellipse((x - r * .74, y - r * .74, x + r * .74, y + r * .74), outline=c, width=w); d.ellipse((x - r * hub, y - r * hub, x + r * hub, y + r * hub), outline=c, width=w); d.ellipse((x - r * .09, y - r * .09, x + r * .09, y + r * .09), outline=c, width=w)
    for i in range(spokes):
        a = a0 + 2 * math.pi * i / spokes
        for s in (-.10, .10): d.line((x + r * hub * math.cos(a + s * 1.4), y + r * hub * math.sin(a + s * 1.4), x + r * .74 * math.cos(a + s * .7), y + r * .74 * math.sin(a + s * .7)), fill=c, width=w)
def paper():
    """Petrol blue, striped, with little copper cogwheels that nearly fit together. Repeats."""
    N = 1024; o = Image.new('RGB', (N * 2, N * 2), (17, 62, 72)); d = ImageDraw.Draw(o)
    for i in range(16): d.rectangle((i * 128, 0, i * 128 + 63, 2 * N), fill=(19, 68, 78))
    for i in range(4):
        for j in range(4):
            x, y = (i + .5 * (j % 2)) * 512 + 128, j * 512 + 128
            for dx in (-2 * N, 0, 2 * N):
                cogs(d, x + dx, y, 104, 14, (176, 108, 66), 7, .34, 5, .1 * i); cogs(d, x + 236 + dx, y + 172, 58, 8, (132, 128, 92), 5, .36, 4, .2); cogs(d, x + 322 + dx, y + 236, 40, 7, (176, 108, 66), 5, .4, 0, .3)
                for q in ((x + 256 + dx, y - 4), (x + 30 + dx, y + 250), (x + 120 + dx, y + 300)): d.ellipse((q[0] - 9, q[1] - 9, q[0] + 9, q[1] + 9), fill=(206, 152, 84))
    speckle(o.resize((N, N), Image.LANCZOS), .07, 5).save(f'{G}/chr_paper.jpg', quality=93)
def blueprints():
    """Four sheets: the machine from the front, the works, the great ring, and a plan for a better teapot."""
    w, h = 1024, 720; A = Image.new('RGB', (w * 2, h * 2)); L, L2 = (214, 232, 246), (150, 190, 222)
    for k in range(4):
        im = Image.new('RGB', (w * 2, h * 2), (24, 66, 124)); d = ImageDraw.Draw(im); W, H = w * 2, h * 2; T = lambda x, y, s, z, f='Cinzel', c=L: d.text((x, y), s, font=font(f, z), fill=c, anchor='mm')
        for i in range(0, W, 40): d.line((i, 0, i, H), fill=(32, 78, 138) if i % 200 else (44, 94, 156), width=2)
        for i in range(0, H, 40): d.line((0, i, W, i), fill=(32, 78, 138) if i % 200 else (44, 94, 156), width=2)
        d.rectangle((40, 40, W - 40, H - 40), outline=L, width=6); d.rectangle((56, 56, W - 56, H - 56), outline=L2, width=2); X, Y = W * .40, H * .50
        arrow = lambda x0, y0, x1, y1, s, tx, ty: (d.line((x0, y0, x1, y1), fill=L2, width=3), d.ellipse((x0 - 7, y0 - 7, x0 + 7, y0 + 7), fill=L2), T(tx, ty, s, 40, 'IMFeENit28P'))
        if k == 0:
            for r, q in ((520, 7), (480, 4), (300, 5), (110, 6)): d.ellipse((X - r, Y - r, X + r, Y + r), outline=L, width=q)
            for i in range(8): a = i * math.pi / 4 + .2; d.line((X + 110 * math.cos(a), Y + 110 * math.sin(a), X + 480 * math.cos(a + .55), Y + 480 * math.sin(a + .55)), fill=L, width=5)
            for i in range(24): a = i * math.pi / 12; d.ellipse((X + 500 * math.cos(a) - 9, Y + 500 * math.sin(a) - 9, X + 500 * math.cos(a) + 9, Y + 500 * math.sin(a) + 9), outline=L, width=3)
            arrow(X + 360, Y - 380, W * .76, H * .20, '', 0, 0); T(W * .83, H * .20, 'THE DOOR', 62); T(W * .83, H * .255, 'folds, like a fan', 42, 'IMFeENit28P', L2); arrow(X + 60, Y + 20, W * .74, H * .55, '', 0, 0); T(W * .83, H * .55, 'knock first', 46, 'IMFeENit28P', L2)
        elif k == 1:
            cogs(d, X - 210, Y - 60, 330, 26, L, 6, .28, 6); cogs(d, X + 285, Y + 120, 210, 16, L, 6, .32, 5, .12); cogs(d, X + 150, Y - 330, 150, 12, L, 5, .34, 4, .2); cogs(d, X - 60, Y + 395, 110, 9, L, 5, .36, 4); arrow(X + 285, Y + 120, W * .72, H * .36, '', 0, 0); T(W * .83, H * .33, 'THE WORKS', 62); T(W * .83, H * .39, 'one tick short', 42, 'IMFeENit28P', L2); T(W * .83, H * .62, 'do not', 50, 'IMFeENit28P', L2); T(W * .83, H * .67, 'remove', 50, 'IMFeENit28P', L2); d.line((W * .775, H * .62, W * .885, H * .62), fill=L, width=5)
        elif k == 2:
            for r, q in ((470, 8), (420, 4), (400, 4), (350, 7)): d.ellipse((X - r, Y - r - 20, X + r, Y + r - 20), outline=L, width=q)
            for i in range(12): a = i * math.pi / 6; d.line((X + 400 * math.cos(a), Y - 20 + 400 * math.sin(a), X + 352 * math.cos(a), Y - 20 + 352 * math.sin(a)), fill=L, width=10); T(X + 445 * math.sin(a), Y - 20 - 445 * math.cos(a), str(i or 12), 46)
            d.rectangle((X - 420, Y + 440, X + 420, Y + 500), outline=L, width=6); T(X, Y - 60, '1660?', 150, 'IMFeENit28P', L2); T(X, Y + 60, 'back by tea', 58, 'IMFeENit28P', L2); T(W * .83, H * .24, 'THE RING', 62); T(W * .83, H * .30, 'goes anywhen', 42, 'IMFeENit28P', L2); d.line((X + 360, Y - 310, W * .73, H * .24), fill=L2, width=3)
        else:
            d.ellipse((X - 300, Y - 190, X + 300, Y + 330), outline=L, width=7); d.arc((X + 230, Y - 110, X + 560, Y + 210), -100, 110, fill=L, width=22); d.line((X - 280, Y + 10, X - 480, Y - 190, X - 540, Y - 180), fill=L, width=18); d.arc((X - 170, Y - 270, X + 170, Y - 110), 180, 360, fill=L, width=7); d.line((X - 170, Y - 190, X + 170, Y - 190), fill=L, width=7); d.ellipse((X - 30, Y - 320, X + 30, Y - 262), outline=L, width=7); cogs(d, X - 90, Y + 90, 120, 12, L, 5); cogs(d, X + 95, Y + 30, 76, 8, L, 5, a0=.2); T(W * .83, H * .24, 'THE TEAPOT', 58); T(W * .83, H * .30, 'pours yesterday', 42, 'IMFeENit28P', L2); T(W * .83, H * .345, 'always hot', 42, 'IMFeENit28P', L2)
        d.rectangle((W * .71, H * .80, W - 56, H - 56), outline=L, width=4); T(W * .84, H * .845, 'PROF. A. QUILL', 48); T(W * .84, H * .905, ('sheet 4 of 9', 'sheet 7 of 9', 'sheet 9 of 9', 'sheet 1 of 1')[k], 42, 'IMFeENit28P', L2); im = im.resize((w, h), Image.LANCZOS); A.paste(im, (w * (k % 2), h * (k // 2)))
    speckle(A, .16, 8).save(f'{G}/chr_blue.jpg', quality=92)
def chalk():
    """Somebody has been thinking very hard about four o'clock."""
    W, H = 2048, 1152; a = 1 + .30 * (cloudy(W, H, (600, 180, 50), 9) - .5); im = rgb(np.stack([.115 * a, .165 * a, .150 * a], -1)); o = Image.new('L', (W, H), 0); d = ImageDraw.Draw(o); T = lambda x, y, s, z, f='IMFeENit28P', v=225: d.text((x, y), s, font=font(f, z), fill=v, anchor='mm')
    T(W * .30, 120, 'WHERE DID THE TICK GO?', 92, 'Cinzel'); d.line((W * .07, 178, W * .53, 178), fill=200, width=5); d.ellipse((150, 260, 690, 800), outline=225, width=9); [T(420 + 222 * math.sin(i * math.pi / 6), 530 - 222 * math.cos(i * math.pi / 6), str(i), 54) for i in range(1, 13)]; d.line((420, 530, 420, 345), fill=230, width=9); d.line((420, 530, 420 + 120 * math.sin(2 * math.pi / 3), 530 + 60), fill=230, width=12); T(420, 880, 'still four', 80); T(420, 965, '(checked again. still four)', 52)
    for i, (s, z) in enumerate((('now = then + a bit', 84), ('later = now + tea', 84), ('1 tick = 1 tock', 84), ('so if tick = 0 ...', 84), ('OH DEAR', 110))): T(1080, 300 + i * 128, s, z, 'Cinzel' if i == 4 else 'IMFeENit28P')
    d.ellipse((800, 735, 1360, 900), outline=230, width=7); X, Y = 1690, 420; P = [(X - 30 + 150 * math.cos(t) * (1 + .15 * math.cos(t)), Y + 120 + 120 * math.sin(t)) for t in np.linspace(0, 6.3, 50)]; d.line(P, fill=225, width=8); d.ellipse((X - 220, Y - 130, X - 70, Y + 20), outline=225, width=8); d.line([(X - 205, Y - 70), (X - 290, Y - 45), (X - 300, Y + 10), (X - 262, Y - 8), (X - 200, Y - 18)], fill=225, width=8); d.ellipse((X - 180, Y - 85, X - 158, Y - 63), fill=225); [d.line([(X + q, Y + 225), (X + q, Y + 300), (X + q - 34, Y + 312)], fill=225, width=8) for q in (-60, 30)]; d.arc((X + 90, Y - 20, X + 190, Y + 80), 150, 420, fill=225, width=8); T(X - 30, Y + 395, 'The Visitor', 70); T(X - 30, Y + 470, 'eats: everything', 56); T(X - 30, Y + 535, 'from: 1660', 56); T(W * .5, 1050, 'DO NOT RUB OUT', 64, 'Cinzel', 190)
    m = np.asarray(o.filter(ImageFilter.GaussianBlur(1.4)), 'f4') / 255 * (.62 + .55 * cloudy(W, H, (7, 3), 4)); s = np.asarray(o.filter(ImageFilter.GaussianBlur(26)), 'f4') / 255 * .10; rgb(np.asarray(im, 'f4') / 255 + (m + s).clip(0, 1)[..., None] * np.array((.84, .86, .80))).save(f'{G}/chr_chalk.jpg', quality=92)
def rug():
    """A round rug that is, of course, a clock."""
    N = 2048; im = Image.new('RGB', (N, N), (18, 44, 54)); d = ImageDraw.Draw(im); c = N / 2; R = lambda r, f: d.ellipse((c - r * c, c - r * c, c + r * c, c + r * c), fill=f); R(.985, (150, 84, 48)); R(.955, (18, 52, 62)); R(.92, (216, 170, 96)); R(.905, (18, 52, 62))
    for i in range(60): a = i * math.pi / 30; q = .872; d.ellipse((c + q * c * math.cos(a) - 13, c + q * c * math.sin(a) - 13, c + q * c * math.cos(a) + 13, c + q * c * math.sin(a) + 13), fill=(232, 196, 120) if i % 5 else (196, 84, 58))
    R(.835, (216, 170, 96)); R(.822, (122, 44, 40)); NUM = ('XII', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI')
    for i, s in enumerate(NUM): t = Image.new('L', (420, 240), 0); ImageDraw.Draw(t).text((210, 120), s, font=font('Cinzel', 150), fill=255, anchor='mm', stroke_width=3, stroke_fill=255); t = t.rotate(-30 * i, expand=True, resample=Image.BICUBIC); a = i * math.pi / 6; x, y = c + .705 * c * math.sin(a), c - .705 * c * math.cos(a); im.paste(Image.new('RGB', t.size, (244, 222, 170)), (int(x - t.width / 2), int(y - t.height / 2)), t)
    d = ImageDraw.Draw(im); R = lambda r, f: d.ellipse((c - r * c, c - r * c, c + r * c, c + r * c), fill=f); R(.575, (216, 170, 96)); R(.560, (18, 52, 62)); cogs(d, c, c, .52 * c, 18, (216, 170, 96), 10, .42, 6, 0, (26, 84, 88)); R(.20, (196, 84, 58)); R(.175, (244, 222, 170)); cogs(d, c, c, .15 * c, 9, (122, 44, 40), 8, .4, 0, 0, (196, 84, 58)); a = np.asarray(im, 'f4') / 255; y, x = np.mgrid[0:N, 0:N]; a = a * (1 + .07 * np.sin(x * .9) * np.sin(y * .9) + .05 * np.sin(y * .45))[..., None]; speckle(rgb(a), .16, 4).save(f'{G}/chr_rug.jpg', quality=92)
def dials():
    """Eight faces, every one of them stuck at four (4 across, 2 down), and one great one for a door."""
    def face(N, k):
        im = Image.new('RGB', (N, N), (240, 228, 196)); d = ImageDraw.Draw(im); c = N / 2; bg, ink, hot = (((244, 234, 206), (34, 26, 28), (176, 48, 38)), ((18, 44, 54), (240, 214, 150), (226, 120, 70)), ((250, 246, 234), (28, 60, 92), (190, 60, 44)), ((32, 26, 30), (236, 200, 120), (230, 90, 60)))[k % 4]; C = lambda r, f: d.ellipse((c - r * c, c - r * c, c + r * c, c + r * c), fill=f); C(1.0, bg); C(.965, ink); C(.945, bg)
        for i in range(60): a = i * math.pi / 30; r0 = .84 if i % 5 == 0 else .885; d.line((c + r0 * c * math.cos(a), c + r0 * c * math.sin(a), c + .925 * c * math.cos(a), c + .925 * c * math.sin(a)), fill=ink, width=max(2, int(N * (.011 if i % 5 == 0 else .004))))
        if k < 6:
            for i in range(1, 13): a = i * math.pi / 6; s = str(i) if k % 2 == 0 else ('I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII')[i - 1]; d.text((c + .69 * c * math.sin(a), c - .69 * c * math.cos(a)), s, font=font('Cinzel', N * (.105 if k % 2 == 0 else .082)), fill=ink, anchor='mm', stroke_width=max(1, N // 500), stroke_fill=ink)
            cogs(d, c, c, .40 * c, 16, mix(bg, ink, .30) and I3(mix(bg, ink, .30)), max(2, N // 250), .4, 5); hand = lambda a, L, w, q: d.polygon([(c + math.sin(a + b) * r * c, c - math.cos(a + b) * r * c) for b, r in ((math.pi, .13), (-.5 * w, L * .25), (-w * .30, L * .72), (-w * .75, L * .76), (0, L), (w * .75, L * .76), (w * .30, L * .72), (.5 * w, L * .25))], fill=q); hand(0, .80, .10, ink); hand(math.pi * 2 / 3, .54, .20, ink); C(.055, hot); C(.022, bg)
        else:      # two gauges, for how far back and how far on
            for i, s in enumerate((('0', '1', '10', '100', '1000', 'dino') if k == 6 else ('calm', 'fine', 'hmm', 'ooh', 'eek', 'hat'))): a = math.radians(-130 + 52 * i); d.text((c + .64 * c * math.sin(a), c - .64 * c * math.cos(a)), s, font=font('IMFeENit28P', N * .080), fill=ink, anchor='mm')
            d.text((c, c + .33 * c), 'YEARS AGO' if k == 6 else 'TIMINESS', font=font('Cinzel', N * .056), fill=hot, anchor='mm'); a = math.radians(-130 + (230 if k == 6 else 108)); d.line((c - .16 * c * math.sin(a), c + .16 * c * math.cos(a), c + .55 * c * math.sin(a), c - .55 * c * math.cos(a)), fill=hot, width=int(N * .018)); C(.075, ink)
        return im
    A = Image.new('RGB', (2048, 1024))
    for k in range(8): A.paste(face(1024, k).resize((512, 512), Image.LANCZOS), (512 * (k % 4), 512 * (k // 4)))
    A.save(f'{G}/chr_dials.jpg', quality=93); speckle(face(2048, 1), .08, 3).save(f'{G}/chr_great.jpg', quality=93)
def door():
    """The clock face on the way in, with no hands and a line between every hour. It's cut into twelve slices."""
    N = 2048; im = Image.new('RGB', (N, N), (20, 62, 72)); d = ImageDraw.Draw(im); c = N / 2; C = lambda r, f: d.ellipse((c - r * c, c - r * c, c + r * c, c + r * c), fill=f); au, ink = (226, 176, 92), (18, 50, 60); C(1.0, (150, 92, 54)); C(.955, au); C(.94, ink)
    for i in range(60): a = i * math.pi / 30; r0 = .855 if i % 5 == 0 else .895; d.line((c + r0 * c * math.cos(a), c + r0 * c * math.sin(a), c + .925 * c * math.cos(a), c + .925 * c * math.sin(a)), fill=au, width=18 if i % 5 == 0 else 7)
    C(.835, au); C(.825, (24, 74, 82))
    for k in range(12):      # a pattern of little cogs in every slice
        a = (k + .5) * math.pi / 6; cogs(d, c + .665 * c * math.cos(a), c + .665 * c * math.sin(a), 74, 10, (150, 112, 74), 6, .36, 4, a)
    for i, s in enumerate(('XII', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI')): t = Image.new('L', (560, 300), 0); ImageDraw.Draw(t).text((280, 150), s, font=font('Cinzel', 158), fill=255, anchor='mm', stroke_width=5, stroke_fill=255); t = t.rotate(-30 * i, expand=True, resample=Image.BICUBIC); a = i * math.pi / 6; x, y = c + .665 * c * math.sin(a), c - .665 * c * math.cos(a); im.paste(Image.new('RGB', t.size, (250, 222, 160)), (int(x - t.width / 2), int(y - t.height / 2)), t)
    d = ImageDraw.Draw(im); C = lambda r, f: d.ellipse((c - r * c, c - r * c, c + r * c, c + r * c), fill=f); C(.475, au); C(.465, (150, 92, 54)); C(.43, au); C(.42, ink)
    for k in range(12): a = k * math.pi / 6; d.polygon([(c + .41 * c * math.cos(a), c + .41 * c * math.sin(a)), (c + .22 * c * math.cos(a - .20), c + .22 * c * math.sin(a - .20)), (c + .10 * c * math.cos(a), c + .10 * c * math.sin(a)), (c + .22 * c * math.cos(a + .20), c + .22 * c * math.sin(a + .20))], fill=(196, 112, 62) if k % 2 else (40, 116, 118), outline=au)
    for k in range(12): a = k * math.pi / 6 + math.pi / 12 * 0; d.line((c + .44 * c * math.cos(a), c + .44 * c * math.sin(a), c + .995 * c * math.cos(a), c + .995 * c * math.sin(a)), fill=(112, 70, 44), width=0)
    speckle(im, .10, 3).save(f'{G}/chr_door.jpg', quality=93)
def heavens():
    """The roof of the machine: the night sky in gold on dark blue enamel, with a great sky-dial round the glass column."""
    W, H = 2048, 1716; R = random.Random(40); y, x = np.mgrid[0:H, 0:W].astype(np.float32); cx, cy = W * .5214, H * .5; q = np.clip(np.hypot(x - cx, y - cy) / (W * .52), 0, 1)[..., None]; A = np.array((20, 62, 84), np.float32) * (1 - q) + np.array((8, 22, 44), np.float32) * q; im = Image.fromarray(np.clip(A + np.random.RandomState(4).normal(0, 1.2, (H, W, 1)), 0, 255).astype(np.uint8)); d = ImageDraw.Draw(im); G1, G2, G3 = (226, 178, 92), (150, 122, 74), (252, 232, 184)
    def star(x, y, r, c=G3, n=4):
        P = []
        for i in range(n * 2): a = math.pi * i / n - math.pi / 2; k = r * (1 if i % 2 == 0 else .26); P.append((x + k * math.cos(a), y + k * math.sin(a)))
        d.polygon(P, fill=c)
    for i in range(520):
        x, y, r = R.uniform(0, W), R.uniform(0, H), R.choice((1.2, 1.2, 1.6, 2.2)); d.ellipse((x - r, y - r, x + r, y + r), fill=R.choice((G1, G2, G3)))
    U = W / 7.0      # one metre
    for r, w in ((.34, 7), (.38, 2), (.80, 3), (.86, 9), (1.06, 9), (1.11, 3), (1.62, 3), (1.66, 2)): d.ellipse((cx - r * U, cy - r * U, cx + r * U, cy + r * U), outline=G1, width=w)
    for i in range(72): a = i * math.pi / 36; r0, r1 = (.875, 1.045) if i % 6 == 0 else (1.00, 1.045); d.line((cx + r0 * U * math.cos(a), cy + r0 * U * math.sin(a), cx + r1 * U * math.cos(a), cy + r1 * U * math.sin(a)), fill=G1, width=5 if i % 6 == 0 else 2)
    for i, s in enumerate(('XII', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI')):
        a = (i + .5) * math.pi / 6; t = Image.new('L', (150, 150)); ImageDraw.Draw(t).text((75, 75), s, font=font('Cinzel', 44), fill=255, anchor='mm', stroke_width=1, stroke_fill=255); t = t.rotate(-90 - math.degrees(a), Image.BICUBIC); x, y = cx + .945 * U * math.cos(a), cy + .945 * U * math.sin(a); im.paste(Image.new('RGB', t.size, G3), (int(x - 75), int(y - 75)), t)
    for i in range(16): a = i * math.pi / 8; r0, r1 = .40, (.77 if i % 2 == 0 else .60); P = [(cx + r0 * U * math.cos(a + e), cy + r0 * U * math.sin(a + e)) for e in (-.10, .10)] + [(cx + r1 * U * math.cos(a), cy + r1 * U * math.sin(a))]; d.polygon(P, fill=G1 if i % 2 == 0 else G2)
    for i in range(8):      # the moon getting fatter and thinner, all the way round
        a = (i + .5) * math.pi / 4; x, y, r = cx + 1.36 * U * math.cos(a), cy + 1.36 * U * math.sin(a), .115 * U; off = 2.1 * r * (i / 4 if i < 4 else -(8 - i) / 4); k = r * 1.04; dark = (15, 48, 68)
        if i == 0: d.ellipse((x - r, y - r, x + r, y + r), outline=G3, width=4); continue
        d.ellipse((x - r, y - r, x + r, y + r), fill=G3)
        if i != 4: d.ellipse((x - k - off, y - k, x + k - off, y + k), fill=dark)
    C = dict(plough=([(0, 0), (.9, .12), (1.5, .42), (2.2, .70), (2.35, 1.35), (3.35, 1.30), (3.50, .55)], [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 3)]), orion=([(0, 0), (1.25, -.1), (.50, 1.25), (.75, 1.20), (1.0, 1.12), (.25, 2.5), (1.45, 2.35), (.62, -.5)], [(0, 1), (0, 2), (1, 4), (2, 3), (3, 4), (2, 5), (4, 6), (0, 7), (7, 1)]), cass=([(0, 0), (.6, .8), (1.25, .35), (1.85, 1.0), (2.5, .2)], [(0, 1), (1, 2), (2, 3), (3, 4)]), swan=([(0, 0), (.6, .6), (1.3, 1.25), (2.2, 2.1), (.1, 1.5), (1.5, 0)], [(0, 1), (1, 2), (2, 3), (1, 4), (1, 5)]), lion=([(0, .3), (.4, 0), (.8, .25), (.75, .75), (.9, 1.3), (2.4, 1.2), (3.1, 1.35), (2.45, .6)], [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 5), (7, 3)]))
    for k, x0, y0, s, tw in (('plough', 90, 120, 128, .05), ('orion', 170, 1190, 130, -.1), ('cass', 1640, 150, 130, .15), ('lion', 1640, 1390, 112, -.10), ('swan', 110, 640, 120, .1), ('swan', 1690, 760, 118, -.5), ('cass', 860, 1560, 104, 0), ('cass', 860, 60, 104, 3.14159)):
        P, L = C[k]; ca, sa = math.cos(tw), math.sin(tw); mx, my = (x0 + 250 if tw > 3 else x0), (y0 + 100 if tw > 3 else y0); P = [(mx + s * (a * ca - b * sa), my + s * (a * sa + b * ca)) for a, b in P]
        for a, b in L: d.line((*P[a], *P[b]), fill=G2, width=4)
        for j, (a, b) in enumerate(P): star(a, b, 19 + 7 * (j % 3))
    im.save(f'{G}/chr_heavens.jpg', quality=94)
def plate():
    """A brass nameplate for the front of the machine."""
    N, H_ = 1400, 260; y = np.linspace(0, 1, H_)[:, None, None]; im = Image.fromarray(((np.array((214, 160, 80)) * (1 - y) + np.array((158, 106, 46)) * y) * np.ones((H_, N, 1)) + np.random.RandomState(2).normal(0, 3, (H_, N, 1))).clip(0, 255).astype('uint8')); d = ImageDraw.Draw(im); K = (52, 28, 12); d.rounded_rectangle((16, 16, N - 16, H_ - 16), 40, outline=K, width=7); d.rounded_rectangle((32, 32, N - 32, H_ - 32), 28, outline=K, width=3); d.text((N / 2, 104), "QUILL'S PATENT TIME ENGINE", font=font('Cinzel', 74), fill=K, anchor='mm', stroke_width=1, stroke_fill=K); d.text((N / 2, 190), 'No. 1. Please wipe your feet.', font=font('IMFeENrm28P', 60), fill=K, anchor='mm')
    for x in (62, N - 62): d.ellipse((x - 17, 113, x + 17, 147), fill=K); d.ellipse((x - 11, 119, x + 11, 141), fill=(222, 176, 96))
    im.save(f'{G}/chr_plate.jpg', quality=94)
def rain():
    """Looking up through a skylight at a wet grey evening, with drops and dribbles all over the glass."""
    W, H = 1536, 1024; c = cloudy(W, H, (700, 300, 120, 40), 12); t = np.linspace(0, 1, H)[:, None]; a = np.stack([(.36 + .22 * c) * (1 - .15 * t) + .05 * t, (.42 + .22 * c) * (1 - .10 * t) + .03 * t, (.55 + .20 * c)], -1); im = rgb(a).filter(ImageFilter.GaussianBlur(6)); R = random.Random(5); A = np.asarray(im, 'f4') / 255; hi, lo = Image.new('L', (W, H), 0), Image.new('L', (W, H), 0); dh, dl = ImageDraw.Draw(hi), ImageDraw.Draw(lo)
    for _ in range(1500): x, y, r = R.uniform(0, W), R.uniform(0, H), R.choice((1.5, 2, 2.5, 3, 4, 6)); dl.ellipse((x - r, y - r, x + r, y + r * 1.15), fill=90); dh.ellipse((x - r * .5, y - r * .1, x + r * .5, y + r * .9), fill=170); dh.ellipse((x - r * .5, y - r * .6, x - r * .1, y - r * .2), fill=255)
    for _ in range(26):
        x, y = R.uniform(0, W), R.uniform(-60, H * .7); L = R.uniform(120, 420); P = [(x + 7 * math.sin(i * .5 + x) + i * R.uniform(-.5, .5), y + L * i / 16) for i in range(17)]; dl.line(P, fill=70, width=9); dh.line([(a_ + 2, b_) for a_, b_ in P], fill=110, width=3); q = P[-1]; dl.ellipse((q[0] - 8, q[1] - 8, q[0] + 8, q[1] + 12), fill=110); dh.ellipse((q[0] - 4, q[1], q[0] + 4, q[1] + 9), fill=230)
    l, h = (np.asarray(q.filter(ImageFilter.GaussianBlur(1.1)), 'f4')[..., None] / 255 for q in (lo, hi)); rgb(A * (1 - .45 * l) + h * np.array((.42, .46, .52))).save(f'{G}/chr_rain.jpg', quality=92)


NAMES = dict(ages=('ages', 'views'), paper=('paper',), blueprints=('blue',), chalk=('chalk',), rug=('rug',), dials=('dials', 'great'), rain=('rain',), heavens=('heavens',), plate=('plate',), door=('door',))
def make(force=False):
    for f, L in NAMES.items():
        if force or not all(os.path.exists(f'{G}/chr_{n}.jpg') for n in L): globals()[f]()
if __name__ == '__main__': make(True)
