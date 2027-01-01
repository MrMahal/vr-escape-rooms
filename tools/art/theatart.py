"""Painted things for the Magician's Theatre: playbills, giant playing cards, wallpaper, star cloth, scenery, the balcony fronts and the painted ceiling."""
import math, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from santart import fit, speckle, font, cloudy, rgb
from sleuthart import old
G = os.environ['ASSETS'] + '/gen'
CREAM, INK, RED, GOLD, NIGHT, TEAL, PLUM = (246, 234, 206), (30, 20, 22), (164, 28, 38), (226, 178, 84), (22, 26, 62), (22, 92, 96), (74, 24, 54)
def star(d, x, y, r, c, n=5, k=.42, a0=-math.pi / 2): d.polygon([(x + (r if i % 2 == 0 else r * k) * math.cos(a0 + math.pi * i / n), y + (r if i % 2 == 0 else r * k) * math.sin(a0 + math.pi * i / n)) for i in range(2 * n)], fill=c)
def spark(d, x, y, r, c): star(d, x, y, r, c, 4, .18)


def hatpic(d, cx, cy, s, ears=True, body=INK, band=RED, fur=(250, 246, 238)):
    """A top hat the right way up on its crown, with a rabbit's ears coming out of it. s is about half its width."""
    P = lambda L: [(cx + a * s, cy + b * s) for a, b in L]
    if ears:
        for q, t in ((-1, -.12), (1, .30)):
            E = [(q * .24 + .17 * math.cos(a) + t * (.5 - .5 * math.sin(a)) * .9, -.98 + .62 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 40)]; d.polygon(P(E), fill=fur, outline=(120, 100, 96)); E = [(q * .24 + .085 * math.cos(a) + t * (.5 - .5 * math.sin(a)) * .9, -.96 + .46 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 40)]; d.polygon(P(E), fill=(240, 176, 176))
        d.ellipse((cx - .46 * s, cy - .62 * s, cx + .46 * s, cy + .14 * s), fill=fur, outline=(120, 100, 96), width=max(1, int(s * .01)))
        for q in (-1, 1): d.ellipse((cx + q * .19 * s - .065 * s, cy - .36 * s, cx + q * .19 * s + .065 * s, cy - .20 * s), fill=INK); d.ellipse((cx + q * .19 * s - .02 * s, cy - .345 * s, cx + q * .19 * s + .015 * s, cy - .31 * s), fill=(255, 255, 255))
        d.polygon(P([(-.05, -.17), (.05, -.17), (0, -.11)]), fill=(224, 130, 140))
    d.polygon(P([(-.66, 0), (.66, 0), (.56, .98), (-.56, .98)]), fill=body); d.ellipse((cx - .56 * s, cy + .88 * s, cx + .56 * s, cy + 1.08 * s), fill=body); d.polygon(P([(-.655, .05), (.655, .05), (.625, .30), (-.625, .30)]), fill=band); d.ellipse((cx - .96 * s, cy - .13 * s, cx + .96 * s, cy + .13 * s), fill=body)
    if ears: d.chord((cx - .66 * s, cy - .085 * s, cx + .66 * s, cy + .085 * s), 180, 360, fill=fur)
    d.polygon(P([(-.50, .34), (-.42, .34), (-.38, .94), (-.45, .94)]), fill=tuple(min(255, v + 34) for v in body))


def rays(d, cx, cy, R, a, b, n=32):
    for k in range(n): t, u = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n; d.polygon([(cx, cy), (cx + R * math.cos(t), cy + R * math.sin(t)), (cx + R * math.cos(u), cy + R * math.sin(u))], fill=a if k % 2 else b)


def posters():
    """Four playbills, two by two."""
    W, H = 1024, 1408; S = Image.new('RGB', (2 * W, 2 * H))
    def frame(bg, a, b, cy=640):
        im = Image.new('RGB', (W, H), bg); d = ImageDraw.Draw(im); rays(d, W / 2, cy, 1400, a, b); return im, d
    def finish(im, d, k, c=GOLD): [d.rectangle((o, o, W - 1 - o, H - 1 - o), outline=q, width=w) for o, q, w in ((0, CREAM, 34), (34, INK, 5), (46, c, 9))]; S.paste(old(im, .14, 11 + k, .22).filter(ImageFilter.GaussianBlur(.5)), ((k % 2) * W, (k // 2) * H))
    im, d = frame(RED, (178, 36, 42), (132, 20, 34)); [d.ellipse((W / 2 - r, 650 - r, W / 2 + r, 650 + r), fill=c) for r, c in ((352, GOLD), (338, NIGHT))]; q = random.Random(2)
    for _ in range(46): a, r = q.uniform(0, 6.28), 320 * math.sqrt(q.random()); spark(d, W / 2 + r * math.cos(a), 650 + r * math.sin(a), q.uniform(6, 20), (250, 224, 150))
    hatpic(d, W / 2, 690, 208); fit(d, W / 2, 128, 'THE GREAT', 92, CREAM, 820); fit(d, W / 2, 232, 'ORLANDO', 190, GOLD, 860); d.rectangle((90, 1060, W - 90, 1230), fill=INK); fit(d, W / 2, 1112, 'NOW YOU SEE HIM', 78, CREAM, 780); fit(d, W / 2, 1186, 'twice nightly, and once by accident', 54, GOLD, 780, 'IMFeENit28P'); fit(d, W / 2, 1302, 'AT THE PALACE OF WONDERS', 58, CREAM, 840); finish(im, d, 0)
    im, d = frame(NIGHT, (30, 38, 88), (18, 24, 60), 700); [d.ellipse((W / 2 + a - r, 1010 + b - r * .55, W / 2 + a + r, 1010 + b + r * .55), fill=c) for a, b, r, c in ((-260, 30, 170, (120, 128, 170)), (250, 20, 180, (120, 128, 170)), (0, 60, 300, (160, 168, 204)), (-150, 76, 190, (196, 202, 226)), (170, 74, 190, (196, 202, 226)))]
    d.polygon([(312, 1030), (312, 430), (712, 430), (712, 1030)], fill=(122, 30, 40)); d.polygon([(290, 430), (734, 430), (690, 372), (334, 372)], fill=GOLD); d.rectangle((336, 454, 688, 1006), fill=(14, 12, 22)); d.polygon([(336, 454), (336, 1006), (196, 1046), (196, 414)], fill=(150, 40, 48)); d.polygon([(688, 454), (688, 1006), (828, 1046), (828, 414)], fill=(150, 40, 48)); [star(d, x, y, 34, GOLD) for x in (266, 758) for y in (520, 730, 940)]; [spark(d, 512 + a, 730 + b, r, (255, 232, 160)) for a, b, r in ((0, 0, 70), (-96, -140, 34), (104, -90, 40), (-80, 130, 30), (92, 150, 34), (0, -210, 24))]; fit(d, W / 2, 120, 'THE VANISHING', 100, CREAM, 840); fit(d, W / 2, 232, 'CABINET', 150, GOLD, 820); d.rounded_rectangle((110, 1124, W - 110, 1336), 18, fill=(14, 16, 42)); fit(d, W / 2, 1180, 'He steps inside.', 92, CREAM, 820, 'IMFeENit28P'); fit(d, W / 2, 1278, 'He steps out again. Usually.', 72, GOLD, 820, 'IMFeENit28P'); finish(im, d, 1)
    im, d = frame(TEAL, (28, 112, 112), (18, 78, 86)); d.rounded_rectangle((160, 620, 498, 850), 18, fill=(196, 128, 58), outline=INK, width=6); d.rounded_rectangle((526, 620, 864, 850), 18, fill=(196, 128, 58), outline=INK, width=6); [star(d, x, 735, 54, CREAM) for x in (256, 404, 620, 768)]; d.ellipse((74, 640, 230, 796), fill=(248, 214, 184), outline=INK, width=5); d.arc((74, 628, 230, 790), 150, 300, fill=(150, 80, 30), width=40); [d.ellipse((124 + o, 694, 140 + o, 714), fill=INK) for o in (0, 44)]; d.arc((124, 708, 186, 760), 20, 160, fill=RED, width=7)
    for y in (668, 748): d.rounded_rectangle((850, y, 934, y + 54), 16, fill=INK); d.ellipse((892, y - 46, 948, y + 54), fill=(150, 34, 40))
    d.polygon([(512 - 30, 470), (512 + 30, 470), (512 + 12, 930), (512 - 12, 930)], fill=(206, 212, 220), outline=INK); [d.polygon([(512 - 27 + i * .04, 490 + i * 22), (512 - 46, 501 + i * 22), (512 - 26, 512 + i * 22)], fill=(206, 212, 220)) for i in range(19)]; d.rounded_rectangle((452, 396, 572, 482), 22, fill=(150, 34, 40), outline=INK, width=5); fit(d, W / 2, 132, 'SAWN IN HALF', 124, CREAM, 850); fit(d, W / 2, 250, 'AND BACK IN TIME FOR TEA', 66, GOLD, 820); fit(d, W / 2, 1080, 'The box is quite safe.', 88, CREAM, 820, 'IMFeENit28P'); fit(d, W / 2, 1190, 'The saw has been spoken to.', 76, GOLD, 820, 'IMFeENit28P'); fit(d, W / 2, 1302, 'EVERY SATURDAY', 62, CREAM, 820); finish(im, d, 2)
    im, d = frame((206, 148, 54), (222, 168, 72), (190, 130, 44), 820); q = [('A', '\u2660', INK), ('K', '\u2665', RED), ('Q', '\u2663', INK), ('J', '\u2666', RED), ('10', '\u2660', INK)]
    for i, (t, s, c) in enumerate(q):
        cd = Image.new('RGBA', (300, 420), (0, 0, 0, 0)); e = ImageDraw.Draw(cd); e.rounded_rectangle((4, 4, 295, 415), 26, fill=(252, 248, 236), outline=INK, width=5); suit(e, s, 150, 214, 84, c); fit(e, 52, 54, t, 70, c, 80); fit(e, 248, 366, t, 70, c, 80); a = 44 - 22 * i; r = cd.rotate(a, expand=True, resample=Image.BICUBIC); x, y = 512 - 430 * math.sin(math.radians(a)), 1110 - 430 * math.cos(math.radians(a)); im.paste(r, (int(x - r.width / 2), int(y - r.height / 2)), r)
    d = ImageDraw.Draw(im); fit(d, W / 2, 132, 'THINK OF A CARD', 110, INK, 850); fit(d, W / 2, 248, 'ANY CARD AT ALL', 84, RED, 800); d.rounded_rectangle((90, 1060, W - 90, 1330), 20, fill=INK); fit(d, W / 2, 1136, 'No, not that one.', 104, CREAM, 780, 'IMFeENit28P'); fit(d, W / 2, 1252, 'MIND-READING NIGHTLY', 66, GOLD, 780); finish(im, d, 3, RED); S.save(f'{G}/thea_posters.jpg', quality=93)


def suit(d, s, x, y, r, c):
    """The four suits, drawn, so they don't depend on a font. r is about half the height."""
    k = '\u2660\u2665\u2666\u2663'.index(s) if isinstance(s, str) else s; P = lambda L: [(x + a * r, y + b * r) for a, b in L]
    heart = [(.92 * math.sin(t) ** 3, -(13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)) / 15.5 - .10) for t in np.linspace(0, 2 * math.pi, 90)]; stem = P([(-.05, .2), (.05, .2), (.10, .72), (.34, .98), (-.34, .98), (-.10, .72)])
    if k == 1: d.polygon(P(heart), fill=c)
    elif k == 2: d.polygon(P([(0, -1), (.72, 0), (0, 1), (-.72, 0)]), fill=c)
    elif k == 0: d.polygon(P([(a, -b * .86 - .14) for a, b in heart]), fill=c); d.polygon(stem, fill=c)
    else: [d.ellipse((x + a * r - .42 * r, y + b * r - .42 * r, x + a * r + .42 * r, y + b * r + .42 * r), fill=c) for a, b in ((0, -.55), (-.46, .18), (.46, .18))]; d.polygon(P([(-.2, -.2), (.2, -.2), (.2, .3), (-.2, .3)]), fill=c); d.polygon(stem, fill=c)


PIPS = {1: [(0, 0)], 2: [(0, -1), (0, 1)], 3: [(0, -1), (0, 0), (0, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 7: [(-1, -1), (1, -1), (0, -.5), (-1, 0), (1, 0), (-1, 1), (1, 1)], 8: [(-1, -1), (1, -1), (0, -.5), (-1, 0), (1, 0), (0, .5), (-1, 1), (1, 1)]}
def cards():
    """Eight giant playing cards, four by two: the back, then ace, seven, king, two, eight, queen and five."""
    W, H = 512, 768; S = Image.new('RGB', (4 * W, 2 * H))
    for k, (t, s, n) in enumerate((('', 0, 0), ('A', 0, 1), ('7', 1, 7), ('K', 2, 0), ('2', 3, 2), ('8', 1, 8), ('Q', 0, 0), ('5', 2, 5))):
        im = Image.new('RGB', (W, H), (250, 245, 232)); d = ImageDraw.Draw(im); c = (178, 24, 36) if s in (1, 2) else (28, 24, 34)
        if k == 0:
            d.rectangle((26, 26, W - 27, H - 27), fill=(146, 22, 36)); d.rectangle((40, 40, W - 41, H - 41), outline=(240, 210, 150), width=4)
            for i in range(-12, 20):
                for j in range(2): d.line([(i * 52 + (0 if j else 0), 46), (i * 52 + (H - 92) * .62 * (1 if j else -1) + (0 if j else (H - 92) * .62), H - 46)], fill=(184, 54, 60), width=4)
            d.rectangle((0, 0, 25, H), fill=(250, 245, 232)); d.rectangle((W - 26, 0, W, H), fill=(250, 245, 232)); d.ellipse((W / 2 - 150, H / 2 - 150, W / 2 + 150, H / 2 + 150), fill=(246, 222, 166)); d.ellipse((W / 2 - 138, H / 2 - 138, W / 2 + 138, H / 2 + 138), fill=NIGHT); hatpic(d, W / 2, H / 2 + 14, 76); [star(d, x, y, 30, (246, 222, 166)) for x in (86, W - 86) for y in (90, H - 90)]
        elif n: big = 150 if n == 1 else 54; [suit(d, s, W / 2 + a * 88, H / 2 + b * 212, big if n == 1 else 48, c) for a, b in PIPS[n]]
        else:
            d.rectangle((104, 96, W - 104, H - 96), outline=(40, 50, 110), width=5)
            for f in (0, 1):
                e = Image.new('RGBA', (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(e); cx, cy = W / 2, 262; g.polygon([(110, H / 2), (110, 372), (cx - 64, 322), (cx + 64, 322), (W - 110, 372), (W - 110, H / 2)], fill=(168, 30, 40) if t == 'K' else (30, 58, 124)); [g.polygon([(x, H / 2), (x + 26, H / 2), (x + 26 + (cx - x) * .3, 330), (x + (cx - x) * .3, 330)], fill=(232, 190, 92)) for x in (136, 206, 282, 352)]; g.polygon([(cx - 40, 326), (cx + 40, 326), (cx, H / 2)], fill=(250, 245, 232)); g.ellipse((cx - 62, cy - 78, cx + 62, cy + 78), fill=(250, 226, 200), outline=(90, 60, 50), width=3); h = (196, 140, 60) if t == 'K' else (120, 58, 34); [g.ellipse((cx + q * 66 - 26, cy - 50, cx + q * 66 + 26, cy + 60), fill=h) for q in (-1, 1)]
                if t == 'K': g.chord((cx - 52, cy + 4, cx + 52, cy + 110), 0, 180, fill=h)
                g.polygon([(cx - 78, cy - 46), (cx - 92, cy - 126), (cx - 44, cy - 88), (cx, cy - 142), (cx + 44, cy - 88), (cx + 92, cy - 126), (cx + 78, cy - 46)], fill=(232, 190, 92), outline=(120, 80, 30)); [g.ellipse((cx + q * 24 - 7, cy - 18, cx + q * 24 + 7, cy), fill=INK) for q in (-1, 1)]; g.arc((cx - 20, cy + 14, cx + 20, cy + 40), 20, 160, fill=(170, 40, 50), width=5); suit(g, s, 152, 156, 34, c); e = e.crop((0, 0, W, H // 2)); e = e.rotate(180) if f else e; im.paste(e, (0, H // 2 if f else 0), e)
            d.line((106, H / 2, W - 106, H / 2), fill=(40, 50, 110), width=4)
        if k:
            fit(d, 54, 64, t, 84, c, 76); suit(d, s, 54, 136, 27, c); q = im.crop((0, 0, 100, 176)).rotate(180); im.paste(q, (W - 100, H - 176))
        ImageDraw.Draw(im).rectangle((0, 0, W - 1, H - 1), outline=(190, 176, 150), width=5); S.paste(old(im, .08, 40 + k, .10), ((k % 4) * W, (k // 4) * H))
    S.save(f'{G}/thea_cards.jpg', quality=93)


def paper():
    """Dressing-room wallpaper, one repeat: deep green with little gold hats and stars."""
    N = 1024; im = Image.new('RGB', (N, N), (22, 66, 62)); d = ImageDraw.Draw(im); g1, g2 = (34, 86, 80), (176, 146, 80)
    for x in range(0, N, 128): d.rectangle((x, 0, x + 63, N), fill=(25, 72, 67))
    for i in range(-1, 5):
        for j in range(-1, 5):
            for o in (0, 1):
                x, y = i * 256 + 128 * o + 64, j * 256 + 128 * o + 64
                if o: hatpic(d, x, y - 14, 30, False, g2, (22, 66, 62))
                else: star(d, x, y, 24, g2); star(d, x, y, 11, (22, 66, 62))
                [d.line([(x + 60 * sx + 22 * math.cos(t) * sx, y + 64 * sy + 16 * math.sin(t) * sy) for t in np.linspace(-.5, 3.6, 14)], fill=g1, width=5) for sx in (-1, 1) for sy in (-1, 1)]
    a = np.asarray(im.filter(ImageFilter.GaussianBlur(.8)), 'f4') / 255; c = cloudy(N, N, (256, 64, 16), 3); rgb(a * (.92 + .16 * c)[..., None]).save(f'{G}/thea_paper.jpg', quality=93)


def stars():
    """Night-blue cloth with gold stars and moons, one repeat."""
    N = 1024; im = Image.new('RGB', (N, N), (18, 24, 62)); d = ImageDraw.Draw(im); q = random.Random(21); P = []
    while len(P) < 46:
        x, y, r = q.uniform(0, N), q.uniform(0, N), q.choice((46, 34, 24, 24, 15, 15, 10))
        if all(min(abs(x - a), N - abs(x - a)) ** 2 + min(abs(y - b), N - abs(y - b)) ** 2 > (r + s + 34) ** 2 for a, b, s in P): P.append((x, y, r))
    for n, (x, y, r) in enumerate(P):
        for ox in (-N, 0, N):
            for oy in (-N, 0, N):
                X, Y = x + ox, y + oy
                if r >= 46 or n % 9 == 4 and r > 15: d.ellipse((X - r, Y - r, X + r, Y + r), fill=(232, 186, 92)); d.ellipse((X - r * .35, Y - r * 1.02, X + r * 1.35, Y + r * .72), fill=(18, 24, 62))
                elif r > 12: star(d, X, Y, r, (232, 186, 92))
                else: spark(d, X, Y, r * 1.5, (240, 214, 150))
    a = np.asarray(im.filter(ImageFilter.GaussianBlur(.7)), 'f4') / 255; rgb(a * (.84 + .30 * cloudy(N, N, (256, 64, 16), 4))[..., None]).save(f'{G}/thea_stars.jpg', quality=93)


def scene():
    """The painted cloth at the back of the stage: a great moon over a sleeping garden, done by somebody with a big brush."""
    W, H = 3072, 1536; y, x = np.mgrid[0:H, 0:W].astype('f4'); t = y / H; a = np.stack([.055 + .20 * t ** 1.5, .10 + .26 * t ** 1.3, .30 + .26 * t], -1); mx, my, mr = W * .64, 520, 300; r = np.hypot(x - mx, y - my); a += (np.exp(-np.maximum(r - mr, 0) / 230) * .55)[..., None] * np.array((.95, .80, .50)); c = cloudy(W, H, (900, 300, 110, 40), 8); a *= (.84 + .32 * c)[..., None]; im = rgb(a); d = ImageDraw.Draw(im); q = random.Random(4)
    for _ in range(190): sx, sy = q.uniform(0, W), q.uniform(0, H * .62); (spark if q.random() < .7 else star)(d, sx, sy, q.choice((7, 9, 12, 18, 28)), (252, 232, 176)) if math.hypot(sx - mx, sy - my) > mr + 50 else None
    d.ellipse((mx - mr, my - mr, mx + mr, my + mr), fill=(252, 234, 184)); [d.ellipse((mx + p - s, my + w - s, mx + p + s, my + w + s), fill=(242, 218, 160)) for p, w, s in ((-90, -70, 56), (80, -130, 36), (60, 60, 70), (-120, 110, 34), (150, 10, 28), (-10, 180, 42))]
    # curled clouds, in flat steps the way scene painters do them
    for cx, cy, s in ((420, 420, 1.0), (1180, 250, .7), (2620, 330, .9), (1500, 620, .8), (2860, 720, .7), (160, 760, .7)):
        for k, col in enumerate(((52, 70, 132), (84, 104, 166), (132, 150, 200))):
            for u, v, w in ((-230, 20, 90), (-120, -30, 110), (0, -54, 130), (130, -24, 110), (240, 24, 80)): w -= 20 * k; d.ellipse((cx + u * s - w * s, cy + (v + 16 * k) * s - w * s * .8, cx + u * s + w * s, cy + (v + 16 * k) * s + w * s * .8), fill=col)
            d.rectangle((cx - 320 * s, cy + (52 + 8 * k) * s, cx + 320 * s, cy + 130 * s), fill=col) if 0 else None
    hills = lambda b, amp, f, p, col: d.polygon([(0, H)] + [(u, b + amp * math.sin(u / f + p) + amp * .4 * math.sin(u / f * 2.7 + p * 2)) for u in range(0, W + 30, 30)] + [(W, H)], fill=col); hills(1010, 60, 520, .4, (44, 66, 116)); hills(1110, 50, 380, 2.0, (34, 56, 96))
    # a little castle far away
    for u, h, w in ((900, 250, 44), (960, 340, 54), (1040, 300, 50), (1100, 220, 40), (1000, 200, 120)): d.rectangle((u - w / 2, 1090 - h, u + w / 2, 1120), fill=(40, 52, 100)); d.polygon([(u - w * .62, 1090 - h), (u + w * .62, 1090 - h), (u, 1090 - h - w * 1.5)], fill=(62, 40, 92)) if w < 100 else None; [d.rectangle((u - 5, 1090 - h + 40 + 52 * i, u + 5, 1090 - h + 60 + 52 * i), fill=(252, 214, 130)) for i in range(2)] if w < 100 else None
    hills(1210, 30, 300, 1.0, (26, 62, 70)); hills(1300, 24, 260, 3.0, (20, 50, 52))
    def tree(u, b, s, col, c2): d.rectangle((u - 9 * s, b - 60 * s, u + 9 * s, b), fill=(60, 40, 44)); [(d.ellipse((u - w * s, b - (h + w * 1.05) * s, u + w * s, b - (h - w * .75) * s), fill=col), d.ellipse((u - w * s * .8, b - (h + w * .98) * s, u + w * s * .35, b - (h - w * .1) * s), fill=c2)) for h, w in ((96, 62), (178, 46), (240, 28))]
    for u, b, s in ((120, 1330, 1.5), (420, 1300, 1.1), (700, 1290, .9), (1420, 1290, .9), (1900, 1300, 1.0), (2230, 1310, 1.2), (2560, 1330, 1.5), (2920, 1350, 1.7)): tree(u, b, s, (24, 78, 76), (44, 112, 98))
    for u in range(-20, W, 210): d.line([(u, 1404), (u + 210, 1404)], fill=(216, 208, 196), width=22); [d.polygon([(v - 11, 1404), (v + 11, 1404), (v + 17, 1452), (v + 11, 1500), (v - 11, 1500), (v - 17, 1452)], fill=(206, 198, 188)) for v in range(u + 35, u + 210, 35)]; d.rectangle((u - 22, 1374, u + 22, 1516), fill=(226, 218, 204)); d.ellipse((u - 24, 1326, u + 24, 1376), fill=(226, 218, 204))
    d.rectangle((0, 1496, W, H), fill=(216, 208, 196)); b = np.asarray(im.filter(ImageFilter.MedianFilter(5)), 'f4') / 255; g = cloudy(W, H, (60, 20, 7), 5); rgb(b * (.90 + .20 * g)[..., None]).save(f'{G}/thea_scene.jpg', quality=93)


def front():
    """One repeat of the front of a balcony: cream and gold, with masks, swags and roses. Shaded as if it stood out."""
    W, H = 1024, 512; h = np.zeros((H, W), 'f4'); im = Image.new('L', (W, H), 0); d = ImageDraw.Draw(im); m = Image.new('L', (W, H), 0); g = ImageDraw.Draw(m)
    def both(f, v): f(d, v); f(g, 255)
    for y0, y1, v in ((0, 34, 150), (34, 52, 90), (460, 480, 90), (480, 512, 160)): d.rectangle((0, y0, W, y1), fill=v); g.rectangle((0, y0, W, y1), fill=255 if v > 100 else 0)
    for ox in (-W, 0, W):
        for k in range(2):
            x = ox + 256 + 512 * k
            for t in np.linspace(0, math.pi, 46): px, py = x + 180 * math.cos(t), 130 + 190 * math.sin(t); r = 16 + 16 * math.sin(t); both(lambda e, v: e.ellipse((px - r, py - r, px + r, py + r), fill=v), 150 + int(40 * math.sin(t * 26)))
            for q in (-1, 1):
                for s in range(3): both(lambda e, v: e.ellipse((x + q * 196 + (s - 1) * 26 - 34, 96 + (s != 1) * 22, x + q * 196 + (s - 1) * 26 + 34, 164 + (s != 1) * 22), fill=v), 190 + 30 * (s == 1))
                for s in (-1, 1): both(lambda e, v: e.polygon([(x + q * 196, 160), (x + q * 196 + s * 34, 300), (x + q * 196 + s * 12, 280), (x + q * 196 + s * 4, 306)], fill=v), 130)
        x = ox + 256; [both(lambda e, v: e.ellipse((x - a, 232 - b, x + a, 232 + b), fill=v), v) for a, b, v in ((70, 84, 170), (58, 72, 226))]; [d.ellipse((x + q * 24 - 14, 208, x + q * 24 + 14, 226), fill=50) for q in (-1, 1)]; d.chord((x - 32, 232, x + 32, 284), 10, 170, fill=50); d.polygon([(x - 6, 214), (x + 6, 214), (x + 10, 248), (x - 10, 248)], fill=250)
        x = ox + 768; [both(lambda e, v: e.ellipse((x + 62 * math.cos(t) - 46, 236 + 62 * math.sin(t) - 46, x + 62 * math.cos(t) + 46, 236 + 62 * math.sin(t) + 46), fill=v), 190) for t in np.linspace(0, 2 * math.pi, 7)[:-1]]; both(lambda e, v: e.ellipse((x - 44, 192, x + 44, 280), fill=v), 240)
    hh = np.asarray(im.filter(ImageFilter.GaussianBlur(4.5)), 'f4') / 255; gy, gx = np.gradient(np.concatenate([hh, hh, hh], 1)); gy, gx = gy[:, W:2 * W], gx[:, W:2 * W]; lit = np.clip(.92 - gy * 11 - gx * 4.0, .22, 1.45); k = np.asarray(m.filter(ImageFilter.GaussianBlur(1.5)), 'f4')[..., None] / 255; base = np.array((.80, .71, .56)) * (1 - k) + np.array((.88, .62, .25)) * k; rgb(base * lit[..., None] * (.9 + .2 * cloudy(W, H, (256, 64), 2))[..., None]).save(f'{G}/thea_front.jpg', quality=93)


def dome():
    """The ceiling: gold ribs, blue sky with a few clouds between them, and a sunburst in the middle where the chandelier hangs."""
    N = 2048; y, x = np.mgrid[0:N, 0:N].astype('f4'); X, Y = x / N * 2 - 1, y / N * 2 - 1; r = np.hypot(X, Y); t = np.arctan2(Y, X); n = 12; c = cloudy(N, N, (500, 160, 60, 20), 12); k = np.clip((c - .50) * 3.2, 0, 1)[..., None]; a = np.stack([.20 + .22 * r, .36 + .20 * r, .58 + .10 * r], -1) * (1 - k) + np.array((.95, .84, .70)) * k; gold = np.array((.90, .64, .26)); cream = np.array((.86, .78, .62))
    u = np.abs(((t / (2 * math.pi) * n) % 1) - .5) * 2; rib = (1 - u) * r * math.pi / n * 1.0
    def put(mask, col, soft=1.0): nonlocal a; m = np.clip(mask, 0, 1)[..., None] * soft; a = a * (1 - m) + col * m
    put((.040 - rib) * 200, cream); put((.026 - rib) * 200, gold); put((.010 - rib) * 200, gold * .55)
    for r0, w, col in ((.975, .05, gold), (.905, .030, cream), (.865, .014, gold), (.52, .030, gold), (.50, .012, cream), (.255, .030, gold)): put((w / 2 - np.abs(r - r0)) * 260, col)
    put((.24 - r) * 260, np.array((.62, .16, .16))); s = .5 + .5 * np.cos(t * 24); put((.24 - r) * 260 * (s > .5), gold); put((.10 - r) * 260, cream); put((.085 - r) * 260, gold)
    im = rgb(a * (.90 + .2 * cloudy(N, N, (90, 30), 3))[..., None]); d = ImageDraw.Draw(im)
    for i in range(n): q = 2 * math.pi * i / n; star(d, N / 2 * (1 + .70 * math.cos(q + math.pi / n * 0)), N / 2 * (1 + .70 * math.sin(q)), 52, tuple(int(v * 255) for v in gold)); [d.ellipse((N / 2 * (1 + .935 * math.cos(w)) - 15, N / 2 * (1 + .935 * math.sin(w)) - 15, N / 2 * (1 + .935 * math.cos(w)) + 15, N / 2 * (1 + .935 * math.sin(w)) + 15), fill=(250, 224, 160)) for w in (q, q + math.pi / n)]
    im.filter(ImageFilter.GaussianBlur(.8)).save(f'{G}/thea_dome.jpg', quality=93)


def rug():
    """A round-cornered stage rug: midnight and wine with a ring of stars."""
    W, H = 1536, 1024; im = Image.new('RGB', (W, H), PLUM); d = ImageDraw.Draw(im)
    for o, c in ((0, GOLD), (16, NIGHT), (120, GOLD), (130, (112, 26, 44))): d.rectangle((o, o, W - o, H - o), fill=c)
    for i in range(19): u = 68 + (W - 136) * i / 18; [(star if i % 2 else spark)(d, u, v, 34 if i % 2 else 40, GOLD if i % 2 else CREAM) for v in (68, H - 68)]
    for i in range(1, 12): v = 68 + (H - 136) * i / 12; [(star if i % 2 else spark)(d, u, v, 34 if i % 2 else 40, GOLD if i % 2 else CREAM) for u in (68, W - 68)]
    for r, c in ((330, GOLD), (318, NIGHT), (214, GOLD), (206, (112, 26, 44))): d.ellipse((W / 2 - r * 1.35, H / 2 - r, W / 2 + r * 1.35, H / 2 + r), fill=c)
    for k in range(16): t = 2 * math.pi * k / 16; (star if k % 2 else spark)(d, W / 2 + 266 * 1.35 * math.cos(t), H / 2 + 266 * math.sin(t), 36, GOLD if k % 2 else CREAM)
    hatpic(d, W / 2, H / 2 + 20, 104); a = np.asarray(im.filter(ImageFilter.GaussianBlur(1)), 'f4') / 255; y, x = np.mgrid[0:H, 0:W]; rgb(a * (.86 + .14 * ((x // 3 + y // 3) % 2))[..., None] * (.86 + .28 * cloudy(W, H, (240, 60, 14), 9))[..., None]).save(f'{G}/thea_rug.jpg', quality=93)


def notes():
    """An open book of music for the stands in the orchestra: two pages of it, all the same tune."""
    W, H = 1024, 704; im = Image.new('RGB', (W, H), (246, 238, 218)); d = ImageDraw.Draw(im); R = random.Random(8); k = (34, 26, 30)
    for px in (0, W // 2):
        d.text((px + W // 4, 52), 'THE VANISHING WALTZ' if not px else 'AND BACK AGAIN', font=font('Cinzel', 27), fill=(150, 30, 40), anchor='mm')
        for s in range(5):
            y = 112 + s * 114; x0, x1 = px + 44, px + W // 2 - 44
            for l in range(5): d.line((x0, y + l * 13, x1, y + l * 13), fill=(96, 84, 84), width=2)
            for x in (x0, (x0 + x1) // 2, x1): d.line((x, y, x, y + 52), fill=k, width=3)
            d.arc((x0 + 8, y - 8, x0 + 32, y + 34), 90, 400, fill=k, width=4); d.line((x0 + 21, y - 14, x0 + 21, y + 64), fill=k, width=3); last = 3
            for i in range(11):
                x = x0 + 62 + i * 33; last = max(0, min(8, last + R.choice((-2, -1, -1, 0, 1, 1, 2)))); ny = y + 52 - last * 6.5; d.ellipse((x - 8, ny - 6, x + 8, ny + 6), fill=k); up = last < 4; d.line((x + (7 if up else -7), ny, x + (7 if up else -7), ny + (-38 if up else 38)), fill=k, width=3)
                if i % 3 == 1: yy = ny + (-38 if up else 38); d.line((x + (7 if up else -7), yy, x + (20 if up else 6), yy + (14 if up else -14)), fill=k, width=5)
    sh = np.asarray(im, 'f4'); x = np.abs(np.arange(W) - W / 2); sh *= (1 - .38 * np.exp(-(x / 26) ** 2))[None, :, None]; Image.fromarray(sh.clip(0, 255).astype('u1')).save(f'{G}/thea_notes.jpg', quality=93)


def make():
    for f, n in ((posters, 'posters'), (cards, 'cards'), (paper, 'paper'), (stars, 'stars'), (scene, 'scene'), (front, 'front'), (dome, 'dome'), (rug, 'rug'), (notes, 'notes')):
        if not os.path.exists(f'{G}/thea_{n}.jpg'): f()
if __name__ == '__main__': make()
