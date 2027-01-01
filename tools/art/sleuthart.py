"""Painted things for the Victorian Detective: two wallpapers, a Turkey rug, a map of the city, the papers pinned up over the desk, lantern-shop labels and a sign for the loft."""
import math, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from santart import fit, speckle, font, cloudy, rgb
import westart
G = os.environ['ASSETS'] + '/gen'; F = os.environ['FONTS']
CREAM, INK, WINE, GOLD, NIGHT, PAPER, SEPIA = (244, 232, 204), (38, 26, 18), (122, 30, 42), (222, 176, 92), (20, 32, 56), (236, 220, 184), (96, 66, 40)


def old(im, amt=.16, seed=3, edge=.35):
    """Yellowed paper, darker and blotchier towards the edges."""
    a = np.asarray(im.convert('RGB'), 'f4') / 255; h, w = a.shape[:2]; y, x = np.mgrid[0:h, 0:w]; e = np.minimum(np.minimum(x, w - x) / w, np.minimum(y, h - y) / h); c = cloudy(w, h, (200, 60, 18, 5), seed); k = (1 - amt / 2 + amt * c) * (1 - edge * np.exp(-e * 26) * (.5 + c)); return rgb(a * np.stack([k, k ** 1.25, k ** 1.7], -1))


def rug():
    """Deep red and navy, with a medallion and a border of little lamps."""
    W, H = 2048, 1400; im = Image.new('RGB', (W, H), (104, 22, 30)); d = ImageDraw.Draw(im); N, R, O, C = (22, 32, 62), (134, 32, 36), (206, 158, 86), (232, 210, 170)
    for o, c in ((0, C), (14, N), (132, O), (142, R), (196, O), (204, (104, 22, 30))): d.rectangle((o, o, W - o, H - o), fill=c)
    def flower(x, y, r, a, b, n=8):
        for k in range(n): t = 2 * math.pi * k / n; d.ellipse((x + r * .58 * math.cos(t) - r * .30, y + r * .58 * math.sin(t) - r * .30, x + r * .58 * math.cos(t) + r * .30, y + r * .58 * math.sin(t) + r * .30), fill=a)
        d.ellipse((x - r * .40, y - r * .40, x + r * .40, y + r * .40), fill=b); d.ellipse((x - r * .17, y - r * .17, x + r * .17, y + r * .17), fill=N)
    def lamp(x, y, s, t):
        c, q = math.cos(t), math.sin(t); P = lambda L: [(x + (a * c - b * q) * s, y + (a * q + b * c) * s) for a, b in L]; d.polygon(P([(-.26, -.5), (.26, -.5), (.42, .25), (-.42, .25)]), fill=O); d.polygon(P([(-.17, -.38), (.17, -.38), (.29, .15), (-.29, .15)]), fill=C); d.polygon(P([(-.5, .25), (.5, .25), (0, .72)][::1]), fill=R); d.polygon(P([(-.12, -.5), (.12, -.5), (.12, -.72), (-.12, -.72)]), fill=R)
    n = 17
    for i in range(n): x = 73 + (W - 146) * i / (n - 1); [lamp(x, yy, 74, t) if i % 2 else flower(x, yy, 46, O, C) for yy, t in ((73, math.pi), (H - 73, math.pi))]
    m = 11
    for i in range(1, m): y = 73 + (H - 146) * i / m; [lamp(xx, y, 74, math.pi) if i % 2 else flower(xx, y, 46, O, C) for xx in (73, W - 73)]
    for i in range(46): x = 169 + (W - 338) * i / 45; [d.polygon([(x - 14, y), (x, y - 15), (x + 14, y), (x, y + 15)], fill=C if i % 2 else N) for y in (169, H - 169)]
    for i in range(31): y = 169 + (H - 338) * i / 30; [d.polygon([(x - 14, y), (x, y - 15), (x + 14, y), (x, y + 15)], fill=C if i % 2 else N) for x in (169, W - 169)]
    cx, cy = W / 2, H / 2; S = lambda r, k, w, c: d.polygon([(cx + 1.42 * r * (1 + w * math.cos(k * t)) * math.cos(t), cy + r * (1 + w * math.cos(k * t)) * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 400)], fill=c)
    for r, k, w, c in ((430, 16, .07, O), (416, 16, .07, N), (330, 16, .05, O), (320, 16, .05, R), (210, 8, .10, O), (200, 8, .10, N), (112, 8, .12, C), (98, 8, .12, R)): S(r, k, w, c)
    for k in range(16): t = 2 * math.pi * k / 16; flower(cx + 1.42 * 372 * math.cos(t), cy + 372 * math.sin(t), 40, O if k % 2 else C, R)
    for k in range(8): t = 2 * math.pi * (k + .5) / 8; flower(cx + 1.42 * 262 * math.cos(t), cy + 262 * math.sin(t), 46, C, N)
    for sx in (-1, 1):
        for sy in (-1, 1):
            X, Y = cx + sx * (W / 2 - 214), cy + sy * (H / 2 - 214); d.polygon([(X, Y), (X - sx * 430, Y), (X - sx * 300, Y - sy * 110), (X - sx * 150, Y - sy * 170), (X - sx * 90, Y - sy * 330), (X, Y - sy * 390)], fill=N); flower(X - sx * 92, Y - sy * 92, 66, O, C); flower(X - sx * 250, Y - sy * 54, 36, C, R); flower(X - sx * 52, Y - sy * 240, 36, C, R)
    a = np.asarray(im.filter(ImageFilter.GaussianBlur(1.1)), 'f4') / 255; y, x = np.mgrid[0:H, 0:W]; a = a * (.88 + .12 * ((x // 3 + y // 3) % 2))[..., None] * (.86 + .28 * cloudy(W, H, (240, 60, 14), 9))[..., None]; rgb(a).save(f'{G}/slu_rug.jpg', quality=93)


def city():
    """The city on one big sheet, with the river winding through it."""
    W, H = 2048, 1456; im = Image.new('RGB', (W, H), (238, 222, 186)); d = ImageDraw.Draw(im); q = random.Random(8); riv = [(x, 830 + 150 * math.sin(x / 300 + .5) + 60 * math.sin(x / 130)) for x in range(-40, W + 60, 16)]; ry = lambda x: 830 + 150 * math.sin(x / 300 + .5) + 60 * math.sin(x / 130)
    for x, y, a, b in ((420, 420, 190, 120), (1560, 380, 150, 90), (980, 1230, 210, 110), (1840, 1120, 120, 130)): d.ellipse((x - a, y - b, x + a, y + b), fill=(190, 200, 142), outline=(120, 130, 80), width=3)
    warp = lambda x, y: (x + 34 * math.sin(y / 170 + .6) + 16 * math.sin(y / 61), y + 30 * math.sin(x / 190) + 14 * math.sin(x / 73 + 2)); step = 46
    for i in range(-2, W // step + 3):
        for j in range(-2, H // step + 3):
            x, y = i * step, j * step; w = step * (2 if q.random() < .22 else 1)
            if q.random() < .05: continue
            P = [warp(x + a, y + b) for a, b in ((5, 5), (w - 4, 5), (w - 4, step - 4), (5, step - 4))]; mx, my = sum(p[0] for p in P) / 4, sum(p[1] for p in P) / 4
            if abs(my - ry(mx)) < 66 or any(((mx - a) / (r + 16)) ** 2 + ((my - b) / (s + 16)) ** 2 < 1 for a, b, r, s in ((420, 420, 190, 120), (1560, 380, 150, 90), (980, 1230, 210, 110), (1840, 1120, 120, 130))): continue
            k = q.uniform(.90, 1.06); d.polygon(P, fill=tuple(int(v * k) for v in (222, 190, 146)), outline=(150, 112, 76))
    for a, b, w, c in ((-.42, 210, 15, (150, 112, 76)), (.32, 760, 15, (150, 112, 76)), (-.42, 210, 10, (248, 238, 210)), (.32, 760, 10, (248, 238, 210))): d.line([(x, b + 420 + a * (x - 400)) for x in range(-20, W + 40, 40)], fill=c, width=w)
    d.line(riv, fill=(74, 104, 120), width=112, joint='curve'); d.line(riv, fill=(146, 184, 190), width=102, joint='curve')
    for k in (-26, 4, 30): d.line([(x, y + k + 4 * math.sin(x / 20)) for x, y in riv], fill=(112, 152, 162), width=2)
    for x in (360, 760, 1080, 1420, 1790): y = ry(x); d.polygon([(x - 13, y - 66), (x + 13, y - 66), (x + 13, y + 66), (x - 13, y + 66)], fill=(244, 232, 200), outline=(96, 66, 40), width=3)
    for x, y, t, s in ((420, 420, 'KING\'S PARK', 34), (1560, 380, 'THE GREEN', 30), (980, 1230, 'GOOSE FAIR', 34)): fit(d, x, y, t, s, (70, 84, 44), 300)
    x0, y0, w, h = 96, 1150, 470, 220; d.rectangle((x0, y0, x0 + w, y0 + h), fill=(244, 232, 200), outline=SEPIA, width=6); d.rectangle((x0 + 14, y0 + 14, x0 + w - 14, y0 + h - 14), outline=SEPIA, width=2); fit(d, x0 + w / 2, y0 + 68, 'LONDON', 72, WINE, w - 70); fit(d, x0 + w / 2, y0 + 130, 'with every street lamp', 42, INK, w - 70, 'IMFeENrm28P'); fit(d, x0 + w / 2, y0 + 176, 'from Bow to Battersea', 36, INK, w - 70, 'IMFeENrm28P')
    X, Y = 1880, 190
    for k in range(16): a = k * math.pi / 8; r = (96, 46, 66, 46)[k % 4]; d.polygon([(X + r * math.sin(a), Y - r * math.cos(a)), (X + 16 * math.sin(a + .39), Y - 16 * math.cos(a + .39)), (X, Y), (X + 16 * math.sin(a - .39), Y - 16 * math.cos(a - .39))], fill=WINE if k % 4 == 0 else SEPIA)
    fit(d, X, Y - 116, 'N', 40, INK, 60); d.rectangle((26, 26, W - 26, H - 26), outline=SEPIA, width=7); d.rectangle((44, 44, W - 44, H - 44), outline=SEPIA, width=2)
    for k in range(1, 4): x = W * k / 4; d.line((x, 0, x, H), fill=(214, 194, 154), width=3)
    d.line((0, H / 2, W, H / 2), fill=(214, 194, 154), width=3); old(im, .18, 5).save(f'{G}/slu_map.jpg', quality=93)


def papers():
    """Eight things pinned up, 640 by 800 each: a newspaper, a poster for a lost cat, fingerprints, a telegram, a drawing of a street lamp, footprints, a portrait with no face, and a list."""
    w, h = 640, 800; im = Image.new('RGB', (w * 4, h * 2), CREAM); q = random.Random(4)
    def sheet(k, c=CREAM): p = Image.new('RGB', (w, h), c); return p, ImageDraw.Draw(p)
    def lines(d, x0, x1, y0, y1, s, c=(90, 78, 64)):
        y = y0
        while y < y1: x = x0; e = x1 if q.random() < .86 else x0 + (x1 - x0) * q.uniform(.3, .8); [d.rectangle((a, y, min(a + b, e), y + s * .42), fill=c) for a, b in ((lambda L: L)([(x0 + sum(t[:i]) + i * s * .5, t[i]) for t in [[q.uniform(1.2, 4.6) * s for _ in range(30)]] for i in range(30)])) if a < e]; y += s
    def put(k, p, seed): im.paste(old(p, .16, seed), ((k % 4) * w, (k // 4) * h))
    p, d = sheet(0, (234, 226, 204)); fit(d, w / 2, 62, 'THE LANTERN', 84, INK, 590); d.line((24, 112, w - 24, 112), fill=INK, width=4); d.line((24, 120, w - 24, 120), fill=INK, width=2); fit(d, w / 2, 148, 'ONE PENNY.  SPECIAL LATE EDITION', 26, INK, 560); fit(d, w / 2, 214, 'LONDON', 92, INK, 580); fit(d, w / 2, 296, 'IN THE DARK', 92, INK, 580); fit(d, w / 2, 362, 'Every lamp goes out at nine o\'clock', 40, INK, 580, 'IMFeENrm28P'); d.rectangle((40, 400, 316, 600), fill=(52, 48, 46)); [d.rectangle((60 + 42 * i, 600 - v, 92 + 42 * i, 600), fill=(20, 18, 18)) for i, v in enumerate((90, 130, 76, 150, 104, 120))]; d.ellipse((240, 424, 278, 462), fill=(226, 220, 200)); lines(d, 334, 602, 404, 600, 15); lines(d, 40, 302, 618, 776, 15); lines(d, 334, 602, 618, 776, 15); put(0, p, 1)
    p, d = sheet(1, (244, 236, 212)); fit(d, w / 2, 76, 'LOST', 110, WINE, 560); d.rectangle((70, 140, w - 70, 560), fill=(206, 180, 132), outline=INK, width=5); cx, cy = w / 2, 400; d.ellipse((cx - 118, cy - 10, cx + 118, cy + 158), fill=(60, 54, 58)); d.ellipse((cx - 92, cy - 150, cx + 92, cy + 20), fill=(72, 64, 68)); [d.polygon([(cx + s * 88, cy - 100), (cx + s * 74, cy - 214), (cx + s * 20, cy - 138)], fill=(72, 64, 68)) for s in (-1, 1)]; [d.ellipse((cx + s * 40 - 21, cy - 92, cx + s * 40 + 21, cy - 46), fill=(226, 206, 84)) for s in (-1, 1)]; [d.ellipse((cx + s * 40 - 7, cy - 90, cx + s * 40 + 7, cy - 48), fill=(16, 12, 12)) for s in (-1, 1)]; d.polygon([(cx - 12, cy - 40), (cx + 12, cy - 40), (cx, cy - 26)], fill=(214, 130, 130)); d.arc((cx - 26, cy - 34, cx, cy - 8), 0, 180, fill=INK, width=4); d.arc((cx, cy - 34, cx + 26, cy - 8), 0, 180, fill=INK, width=4); [d.line((cx + s * 30, cy - 26 + k * 8, cx + s * 108, cy - 40 + k * 16), fill=(236, 226, 206), width=3) for s in (-1, 1) for k in range(3)]; fit(d, w / 2, 612, 'ONE SMALL GREY CAT', 50, INK, 560); fit(d, w / 2, 668, 'Likes: fish, heights, shiny things', 38, INK, 560, 'IMFeENrm28P'); fit(d, w / 2, 734, 'REWARD', 60, WINE, 400); put(1, p, 2)
    p, d = sheet(2, (240, 232, 212)); fit(d, w / 2, 56, 'FINGERS', 52, INK, 520)
    for k in range(6):
        x, y = 130 + 190 * (k % 3), 240 + 290 * (k // 3); t = q.uniform(-.25, .25)
        for i in range(13):
            r = 7 + i * 6.4; P = [(x + (r * .78 * math.cos(a) * (1 + .06 * math.sin(3 * a + k))) * math.cos(t) - (r * 1.14 * math.sin(a) + 9 * math.sin(a * 2 + k)) * math.sin(t), y + (r * .78 * math.cos(a)) * math.sin(t) + (r * 1.14 * math.sin(a) + 9 * math.sin(a * 2 + k)) * math.cos(t)) for a in np.linspace(0, 2 * math.pi, 80)]; d.line(P, fill=(54, 42, 52), width=3)
        d.line((x - 70, y + 122, x + 70, y + 122), fill=SEPIA, width=3)
    put(2, p, 3)
    p, d = sheet(3, (226, 204, 156)); fit(d, w / 2, 62, 'TELEGRAM', 70, INK, 560); d.rectangle((30, 112, w - 30, h - 34), outline=INK, width=4)
    for i, t in enumerate(('HOME LATE  STOP', 'LAMPS ALL OUT  STOP', 'DO NOT LET', 'THE BADGER', 'NEAR THE CAKE', 'STOP', '', 'O. FINCH')): d.text((66, 176 + i * 74), t, font=font('Cinzel', 46), fill=(44, 34, 60), anchor='lm')
    put(3, p, 4)
    p, d = sheet(4, (232, 222, 196)); L = lambda *P, k=5: d.line(P, fill=(60, 44, 34), width=k, joint='curve'); cx = 250; [L((cx + s * 10, 330), (cx + s * 10, 690)) for s in (-1, 1)]; L((cx - 60, 740), (cx - 46, 690), (cx + 46, 690), (cx + 60, 740), (cx - 60, 740)); L((cx - 78, 330), (cx + 78, 330), k=8); L((cx - 44, 320), (cx - 82, 150), (cx + 82, 150), (cx + 44, 320), (cx - 44, 320)); L((cx - 92, 150), (cx, 76), (cx + 92, 150)); L((cx, 76), (cx, 50), k=8); L((cx, 150), (cx, 320), k=3); d.ellipse((cx - 18, 214, cx + 18, 280), outline=WINE, width=5); L((cx + 110, 60), (cx + 110, 740), k=3); [L((cx + 96, y), (cx + 124, y), k=3) for y in (60, 740)]; d.text((cx + 134, 400), '11 feet', font=font('IMFeENit28P', 50), fill=INK, anchor='lm'); d.text((cx + 104, 240), 'no oil?', font=font('IMFeENit28P', 50), fill=WINE, anchor='lm'); d.text((40, 400), 'who?', font=font('IMFeENit28P', 56), fill=WINE, anchor='lm'); put(4, p, 5)
    p, d = sheet(5, (238, 228, 204)); fit(d, w / 2, 54, 'FOUND ON THE ROOF', 42, INK, 570)
    for i in range(6): x = 180 + (i % 2) * 90; y = 700 - i * 104; d.ellipse((x - 22, y - 18, x + 22, y + 20), fill=(70, 56, 46)); [d.ellipse((x + a - 9, y + b - 11, x + a + 9, y + b + 11), fill=(70, 56, 46)) for a, b in ((-28, -24), (-10, -38), (11, -38), (29, -24))]
    for i in range(4): x = 430 + (i % 2) * 90; y = 660 - i * 150; d.ellipse((x - 32, y - 66, x + 32, y + 34), fill=(96, 78, 62)); d.ellipse((x - 24, y + 42, x + 24, y + 88), fill=(96, 78, 62)); [d.line((x - 24, y - 40 + 16 * k, x + 24, y - 40 + 16 * k), fill=(238, 228, 204), width=4) for k in range(4)]
    put(5, p, 6)
    p, d = sheet(6, (36, 30, 30)); d.rectangle((40, 40, w - 40, h - 130), fill=(196, 162, 112)); cx, cy = w / 2, 330; d.polygon([(cx - 210, 670), (cx - 170, 520), (cx - 60, 470), (cx + 60, 470), (cx + 170, 520), (cx + 210, 670)], fill=(54, 40, 34)); d.ellipse((cx - 104, cy - 130, cx + 104, cy + 130), fill=(54, 40, 34)); d.rectangle((cx - 106, 86, cx + 106, 250), fill=(44, 32, 28)); d.rectangle((cx - 162, 236, cx + 162, 262), fill=(44, 32, 28)); fit(d, cx, cy + 10, '?', 190, (236, 214, 166), 200); fit(d, cx, h - 74, 'WHO?', 64, (236, 220, 184), 400); put(6, p, 7)
    p, d = sheet(7, (248, 240, 220)); d.text((56, 80), 'To find:', font=font('IMFeENit28P', 76), fill=WINE, anchor='lm')
    for i, t in enumerate(('one big key', 'one small cat', 'my other glove', 'whoever did it', 'buns')): d.text((84, 190 + i * 106), t, font=font('IMFeENit28P', 66), fill=INK, anchor='lm'); d.line((64, 234 + i * 106, w - 60, 234 + i * 106), fill=(200, 184, 156), width=2)
    d.line((76, 612, 250, 606), fill=WINE, width=8); put(7, p, 8); im.save(f'{G}/slu_papers.jpg', quality=93)


def signs():
    """Long painted boards, 2048 by 320 each."""
    w, h = 2048, 320; im = Image.new('RGB', (w, h * 2)); 
    for k, (t, c) in enumerate((('THE LAMPLIGHTERS\' LOFT', (22, 62, 54)), ('MIND THE LADDER', (106, 28, 40)))):
        p = Image.new('RGB', (w, h), c); d = ImageDraw.Draw(p); d.rectangle((22, 22, w - 22, h - 22), outline=GOLD, width=9); d.rectangle((42, 42, w - 42, h - 42), outline=GOLD, width=3); fit(d, w / 2, h / 2 + 4, t, 168, GOLD, w - 260, stroke=2, sc=(90, 56, 20)); [d.regular_polygon((x, h / 2, 34), 8, 22, fill=GOLD) for x in (100, w - 100)]; im.paste(speckle(p, .16, 4 + k), (0, h * k))
    im.save(f'{G}/slu_signs.jpg', quality=93)


def make(force=()):
    for k, f in dict(slu_rug=rug, slu_map=city, slu_papers=papers, slu_signs=signs).items():
        if k in force or not os.path.exists(f'{G}/{k}.jpg'): f(); print('painted', k, flush=True)
    for o, a in (('slu_paper.jpg', ((26, 66, 60), (44, 92, 80), (176, 138, 74))), ('slu_paper2.jpg', ((84, 26, 36), (112, 40, 48), (196, 148, 80)))):
        if not os.path.exists(f'{G}/{o}'): westart.damask(*a, o)


if __name__ == '__main__': import sys; make(sys.argv[1:])
