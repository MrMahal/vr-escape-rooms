"""Painted things for the Sky Airship: the two halves of the world map, the carpet, stitched canvas, the festival poster and the brass name plate."""
import json, math, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from samart import cloudy, rgb, noise
G = os.environ['ASSETS'] + '/gen'; F = os.environ['FONTS']; font = lambda n, s: ImageFont.truetype(f'{F}/{n}.ttf', s)
SEA, SEA2, LAND, LAND2, INKY, GOLD, CREAM, CORAL = (46, 104, 116), (30, 78, 92), (232, 208, 158), (206, 170, 112), (30, 44, 52), (214, 166, 84), (246, 234, 206), (205, 84, 58)


def bold(d, xy, t, f, fill, w=2, anchor='mm'): d.text(xy, t, font=f, fill=fill, anchor=anchor, stroke_width=w, stroke_fill=fill)
def centred(d, x, y, t, size, fill, most, name='Cinzel', w=2):
    while size > 8:
        f = font(name, size)
        if d.textlength(t, font=f) <= most: break
        size -= 2
    bold(d, (x, y), t, f, fill, w)


def star(d, x, y, r, a, b, turn=0):
    for k in range(8):
        q = r if k % 2 == 0 else r * .58; t = turn + k * math.pi / 4; p = (x + q * math.sin(t), y - q * math.cos(t))
        for s, c in ((-1, a), (1, b)): u = t + s * math.pi / 8; v = r * .20; d.polygon([(x, y), (x + v * math.sin(u) * 1.0, y - v * math.cos(u)), p], fill=c)


def half(lon0, name, title, side):
    """One half of the world as a globe in a gold ring, w by h pixels."""
    k = 2; w, h = 1360 * k, 1960 * k; im = Image.new('RGB', (w, h), CREAM); d = ImageDraw.Draw(im); cx, cy, R = w // 2, int(h * .53), int(w * .425)
    def put(lon, lat, clamp=True):
        a, b = math.radians(lon - lon0), math.radians(lat); c = math.cos(b) * math.cos(a); x, y = math.cos(b) * math.sin(a), math.sin(b)
        if c < 0:
            if not clamp: return None
            q = math.hypot(x, y) or 1e-6; return cx + R * x / q, cy - R * y / q
        return cx + R * x / (1 + c), cy - R * y / (1 + c)
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=SEA); globe = Image.new('L', (w, h), 0); ImageDraw.Draw(globe).ellipse([cx - R, cy - R, cx + R, cy + R], fill=255)
    land = Image.new('L', (w, h), 0); dl = ImageDraw.Draw(land)
    for r in json.load(open(os.path.dirname(os.path.abspath(__file__)) + '/land.json')):
        P = list(zip(r[::2], r[1::2])); Q = []
        for (a, b), (c, e) in zip(P, P[1:] + P[:1]):
            n = max(1, int(max(abs(c - a), abs(e - b)) / 3)) if abs(c - a) < 180 else 1
            Q += [(a + (c - a) * i / n, b + (e - b) * i / n) for i in range(n)]
        if not any(math.cos(math.radians(b)) * math.cos(math.radians(a - lon0)) > 0 for a, b in Q): continue
        dl.polygon([put(*q) for q in Q], fill=255)
    land = Image.fromarray((np.asarray(land) * (np.asarray(globe) > 0)).astype('uint8')); near = land.filter(ImageFilter.GaussianBlur(26 * k)); A = np.asarray(im, 'f4'); g = (np.asarray(globe) > 0)[..., None]; t = np.clip(np.asarray(near, 'f4') / 255 * 2.2, 0, 1)[..., None]; sea = np.array(SEA2, 'f4') * (1 - t) + np.array(SEA, 'f4') * 1.16 * t
    A = np.where(g, sea, A); n = cloudy(w // 8, h // 8, (60, 24, 9, 4), 3); n = np.asarray(Image.fromarray((n * 255).astype('uint8')).resize((w, h), Image.BICUBIC), 'f4')[..., None] / 255; l = np.asarray(land, 'f4')[..., None] / 255; A = A * (1 - l) + (np.array(LAND, 'f4') * (1 - np.clip(n * 1.9 - .55, 0, 1)) + np.array(LAND2, 'f4') * np.clip(n * 1.9 - .55, 0, 1)) * l; im = Image.fromarray(A.clip(0, 255).astype('uint8')); d = ImageDraw.Draw(im)
    e = np.asarray(land.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.MaxFilter(3))) > 60; A = np.array(im); A[e & (np.asarray(globe.resize((w, h))) > 0)] = (104, 72, 40); im = Image.fromarray(A); d = ImageDraw.Draw(im)
    for lat in range(-75, 90, 15): d.line([put(lon0 - 90 + i * 2, lat) for i in range(91)], fill=(150, 160, 128) if lat else GOLD, width=k if lat else 3 * k)
    for i in range(-6, 7): d.line([put(lon0 + i * 15, -90 + j * 2) for j in range(91)], fill=(150, 160, 128), width=k)
    d.line([(cx, cy - R), (cx, cy + R)], fill=GOLD, width=2 * k)
    # the airship's old journeys, dotted, with a little balloon at each stop
    for way in side['ways']:
        P = [put(*q, clamp=False) for q in way]
        for (a, b), (c, e_) in zip(P, P[1:]):
            L = math.hypot(c - a, e_ - b); n = int(L / (17 * k)); bow = .16 * L
            for i in range(n + 1): u = i / max(1, n); x, y = a + (c - a) * u, b + (e_ - b) * u - bow * math.sin(math.pi * u); d.ellipse([x - 3.6 * k, y - 3.6 * k, x + 3.6 * k, y + 3.6 * k], fill=CORAL)
        for a, b in P: d.ellipse([a - 9 * k, b - 9 * k, a + 9 * k, b + 9 * k], fill=CREAM, outline=CORAL, width=3 * k)
    for x, y, t, s in side['words']: x, y = put(x, y); f = font('Cinzel', s * k); bold(d, (x, y), t, f, side.get('ink', (240, 230, 200)), k)
    for r, q, c in ((0, 10, GOLD), (16, 3, INKY), (40, 5, GOLD)): d.ellipse([cx - R - (r + q) * k, cy - R - (r + q) * k, cx + R + (r + q) * k, cy + R + (r + q) * k], outline=c, width=q * k)
    for i in range(72): a = math.radians(i * 5); p, q = R + 21 * k, R + (36 if i % 3 else 40) * k; d.line([(cx + p * math.sin(a), cy - p * math.cos(a)), (cx + q * math.sin(a), cy - q * math.cos(a))], fill=INKY, width=(2 if i % 3 else 4) * k)
    centred(d, cx, int(h * .085), title, 118 * k, (24, 66, 80), w * .90, w=3); centred(d, cx, int(h * .150), side['sub'], 50 * k, CORAL, w * .86, w=1)
    # corners: compass roses below, clouds with puffed cheeks above
    star(d, int(w * (.14 if side['left'] else .86)), int(h * .905), 122 * k, CORAL, (24, 66, 80)); d.ellipse([w * (.14 if side['left'] else .86) - 14 * k, h * .905 - 14 * k, w * (.14 if side['left'] else .86) + 14 * k, h * .905 + 14 * k], fill=GOLD)
    bx, by, s = int(w * (.80 if side['left'] else .20)), int(h * .900), 1.0 * k; ship(d, bx, by, s, 1 if side['left'] else -1)
    edge = [(0, 18), (30, 6)] if side['left'] else [(0, 18), (30, 6)]
    for m, q in edge: d.line([(m * k, m * k), (w - m * k, m * k)], fill=(24, 66, 80), width=q * k); d.line([(m * k, h - m * k), (w - m * k, h - m * k)], fill=(24, 66, 80), width=q * k); x = m * k if side['left'] else w - m * k; d.line([(x, m * k), (x, h - m * k)], fill=(24, 66, 80), width=q * k)
    a = np.asarray(im.resize((w // k, h // k), Image.LANCZOS), 'f4') / 255; hh, ww = a.shape[:2]; n = cloudy(ww, hh, (300, 90, 24, 6), 11 + side['left']); a *= (.88 + .20 * n)[..., None]; rgb(a).save(f'{G}/{name}', quality=95)


def ship(d, x, y, s, f=1, body=(206, 92, 62), belly=(246, 224, 176), dark=(30, 44, 52)):
    """A little airship, side on, pointing left (f 1) or right (f -1). About 260 s long."""
    P = lambda a, b: (x - f * a * s, y - b * s); L, r = 128, 38; T = [math.pi * i / 30 for i in range(31)]; up = [(L * math.cos(t) * (1 if math.cos(t) > 0 else 1.06), r * math.sin(t) ** .8) for t in T]; dn = [(a, -b) for a, b in up[::-1]]; d.polygon([P(*q) for q in up + dn], fill=body)
    for lo, hi in ((-.30, .30),): d.polygon([P(a, max(-r, min(r, b)) * hi) for a, b in up] + [P(a, b * -hi if b < 0 else b * lo) for a, b in up[::-1]], fill=belly)
    for q in ([(-94, 6), (-142, 46), (-150, 44), (-126, 4)], [(-94, -6), (-142, -46), (-150, -44), (-126, -4)]): d.polygon([P(*p) for p in q], fill=dark)
    d.rounded_rectangle([min(P(44, 0)[0], P(-34, 0)[0]), P(0, -r - 5)[1], max(P(44, 0)[0], P(-34, 0)[0]), P(0, -r - 23)[1]], 7 * s, fill=dark); [d.rectangle([P(a, 0)[0] - 4 * s, P(0, -r - 9)[1], P(a, 0)[0] + 4 * s, P(0, -r - 17)[1]], fill=(255, 226, 150)) for a in range(-24, 40, 13)]
    for a in (-24, 34): d.line([P(a, -r * .92), P(a, -r - 6)], fill=dark, width=max(1, int(3 * s)))


def balloon(d, x, y, r, cols, dark=(44, 40, 44)):
    n = len(cols); ov = [(math.sin(t) * (1 - .20 * max(0, -math.cos(t)) ** 2), math.cos(t)) for t in [math.pi * i / 40 for i in range(41)]]
    for i in range(n): a, b = -1 + 2 * i / n, -1 + 2 * (i + 1) / n; a, b = math.sin(a * math.pi / 2), math.sin(b * math.pi / 2); d.polygon([(x + r * a * p, y - r * q * 1.12) for p, q in ov] + [(x + r * b * p, y - r * q * 1.12) for p, q in ov[::-1]], fill=cols[i])
    for s in (-1, 1): d.line([(x + s * r * .24, y + r * 1.02), (x + s * r * .15, y + r * 1.50)], fill=dark, width=max(1, int(r * .025)))
    d.rounded_rectangle([x - r * .19, y + r * 1.48, x + r * .19, y + r * 1.76], r * .05, fill=(146, 94, 48))


def poster():
    w, h = 1200, 1680; a = np.zeros((h, w, 3), 'f4'); y = np.linspace(0, 1, h)[:, None, None]; a[:] = np.array((.12, .32, .42)) * (1 - y) ** 1.2 + np.array((1.0, .70, .42)) * (1 - (1 - y) ** 1.2); im = rgb(a); d = ImageDraw.Draw(im)
    for i in range(18): t = math.radians(-80 + i * 9.4); d.polygon([(w / 2, h * .80), (w / 2 + 1900 * math.sin(t), h * .80 - 1900 * math.cos(t)), (w / 2 + 1900 * math.sin(t + .08), h * .80 - 1900 * math.cos(t + .08))], fill=tuple(int(v) for v in np.asarray(im.getpixel((w // 2, int(h * (.35 + .02 * i))))) * .96 + 12))
    d.ellipse([w / 2 - 190, h * .80 - 190, w / 2 + 190, h * .80 + 190], fill=(255, 226, 150)); r = random.Random(4)
    for row in range(4):
        yy = h * (.80 + row * .055); c = tuple(int(v) for v in np.array((250, 226, 206)) * (1 - row * .02) - np.array((0, 26, 20)) * (3 - row) * .5)
        for i in range(16): x = i * 86 + r.randint(-20, 20) - 40; q = r.randint(56, 104); d.ellipse([x - q, yy - q * .72, x + q, yy + q], fill=c)
        d.rectangle([0, yy + 30, w, h], fill=c)
    for x, yy, q, C in ((.50, .455, 210, ((196, 66, 48), (244, 224, 180)) * 4), (.17, .375, 104, ((38, 104, 118), (240, 190, 84)) * 3), (.845, .355, 118, ((240, 190, 84), (196, 66, 48)) * 3), (.20, .665, 84, ((112, 74, 126), (244, 224, 180)) * 3), (.82, .650, 92, ((66, 128, 84), (244, 224, 180)) * 3)): balloon(d, w * x, h * yy, q, C)
    d.rectangle([0, 0, w, 300], fill=(18, 50, 62)); centred(d, w / 2, 108, 'FESTIVAL OF', 104, (244, 224, 180), w * .86, w=2); centred(d, w / 2, 222, 'BALLOONS', 132, (240, 186, 84), w * .88, w=3); d.rectangle([0, h - 160, w, h], fill=(18, 50, 62)); centred(d, w / 2, h - 80, 'AT SUNSET, ABOVE THE CLOUDS', 72, (244, 224, 180), w * .88, w=1)
    for m, q in ((16, 10), (38, 4)): d.rectangle([m, m, w - m, h - m], outline=(240, 186, 84), width=q)
    a = np.asarray(im, 'f4') / 255 * (.93 + .12 * cloudy(w, h, (200, 40, 5), 8))[..., None]; rgb(a).save(f'{G}/air_poster.jpg', quality=94)


def carpet():
    w, h = 1024, 1536; im = Image.new('RGB', (w, h), (24, 74, 84)); d = ImageDraw.Draw(im)
    for m, q, c in ((0, 60, (150, 60, 44)), (60, 12, (226, 190, 118)), (92, 6, (226, 190, 118))): d.rectangle([m, m, w - 1 - m, h - 1 - m], outline=c, width=q)
    for i in range(24): x = 30; y = 32 + i * (h - 64) / 23; [star(d, X, y, 22, (226, 190, 118), (240, 214, 160)) for X in (30, w - 30)]
    for i in range(1, 15): [star(d, 32 + i * (w - 64) / 15, Y, 22, (226, 190, 118), (240, 214, 160)) for Y in (30, h - 30)]
    for j in range(7):
        for i in range(4 + j % 2): x = w / 2 + (i - (3 + j % 2) / 2) * 200; y = 214 + j * 185; (star(d, x, y, 58, (226, 190, 118), (190, 142, 76)) if (i + j) % 2 else [d.arc([x - 44 + 26 * q, y - 26 - 14 * (q == 1), x + 8 + 26 * q, y + 26], 180, 360, fill=(120, 176, 178), width=7) for q in range(3)])
    a = np.asarray(im, 'f4') / 255; n = noise(w, h, 2, 5); a *= (.80 + .30 * n + .05 * np.sin(np.arange(h) / 2.0 * math.pi)[:, None])[..., None]; rgb(a).save(f'{G}/air_carpet.jpg', quality=93)


def canvas():
    w = 1024; a = np.zeros((w, w, 3), 'f4'); a[:] = (.80, .735, .585); x = np.arange(w)[None, :] * np.ones((w, 1)); y = np.arange(w)[:, None] * np.ones((1, w)); a *= (.90 + .055 * np.sin(x * math.pi / 2) + .055 * np.sin(y * math.pi / 2) + .16 * (cloudy(w, w, (256, 90, 30), 21, True) - .5))[..., None]
    for c in (256, 768): a *= (1 - .20 * np.exp(-((x - c) / 5) ** 2) + .10 * np.exp(-((x - c - 16) / 7) ** 2))[..., None]
    im = rgb(a); d = ImageDraw.Draw(im); [d.line([(c + s, j), (c + s, j + 9)], fill=(120, 92, 56), width=3) for c in (256, 768) for s in (-15, 15) for j in range(4, w, 18)]; im.save(f'{G}/air_canvas.png')


def plate():
    w, h = 1024, 256; a = np.zeros((h, w, 3), 'f4'); a[:] = (.76, .53, .22); a *= (.90 + .22 * noise(w, h, 3, 2) * .5 + .10 * np.sin(np.linspace(0, 5, w))[None])[..., None]; im = rgb(a); d = ImageDraw.Draw(im); d.rounded_rectangle([14, 14, w - 14, h - 14], 26, outline=(70, 42, 12), width=7); d.rounded_rectangle([30, 30, w - 30, h - 30], 16, outline=(70, 42, 12), width=3); centred(d, w / 2, h / 2 - 2, 'MARIGOLD', 138, (50, 28, 8), w * .84, w=3); im.save(f'{G}/air_plate.png')


def stickers():
    """Labels for the trunks: places that never were."""
    im = Image.new('RGB', (1024, 512), (0, 0, 0)); d = ImageDraw.Draw(im)
    for i, (t, b, c, e) in enumerate((('PORT CIRRUS', 'BY AIR', (28, 84, 98), (244, 224, 180)), ('GRAND HOTEL', 'CLOUD PEAK', (190, 66, 46), (246, 232, 200)), ('MOON BAY', 'FIRST CLASS', (232, 180, 78), (40, 48, 60)), ('THIS WAY UP', 'EXTRA LIGHT', (70, 116, 84), (246, 232, 200)))):
        x, y = i % 2 * 512, i // 2 * 256; d.rectangle([x, y, x + 511, y + 255], fill=c); d.rectangle([x + 14, y + 14, x + 497, y + 241], outline=e, width=6); centred(d, x + 256, y + 98, t, 74, e, 440, w=2); centred(d, x + 256, y + 182, b, 44, e, 420, w=1)
    im.save(f'{G}/air_labels.png')


def make():
    if os.path.exists(f'{G}/air_done2'): return
    half(-95, 'air_map0.jpg', 'THE WORLD', dict(left=1, sub='THE WESTERN HALF', ways=[[(-74, 41), (-43, -23), (-70, -33)], [(-122, 38), (-157, 21)], [(-74, 41), (-122, 38)]], words=[(-150, -20, 'PACIFIC', 40), (-38, 30, 'ATLANTIC', 34)]))
    half(75, 'air_map1.jpg', 'BY AIR', dict(left=0, sub='THE EASTERN HALF', ways=[[(0, 51), (31, 30), (77, 28), (104, 1), (151, -34)], [(0, 51), (37, 56), (105, 52), (140, 36)], [(31, 30), (18, -34)]], words=[(78, -22, 'INDIAN OCEAN', 34), (150, 8, 'PACIFIC', 26)]))
    poster(); carpet(); canvas(); plate(); stickers(); open(f'{G}/air_done2', 'w').write('ok')


if __name__ == '__main__': make()
