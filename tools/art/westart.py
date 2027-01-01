"""Painted things for the Wild West Bank: the mural of wild horses, damask wallpaper, a pressed tin ceiling, shop signs, notices, a woven rug and the doormat."""
import math, os, random, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from samart import cloudy, rgb, noise, lerp
G = os.environ['ASSETS'] + '/gen'; F = os.environ['FONTS']; font = lambda n, s: ImageFont.truetype(f'{F}/{n}.ttf', int(s)); HERE = os.path.dirname(os.path.abspath(__file__))
INK, RUST, TAN, TEAL, GOLD, CREAM = (42, 24, 14), (168, 57, 28), (237, 215, 166), (29, 106, 116), (232, 184, 84), (251, 240, 210)


def fit(d, x, y, t, s, fill, most, name='Rye', stroke=0, sc=None):
    while s > 8 and d.textlength(t, font=font(name, s)) > most: s -= 2
    d.text((x, y), t, font=font(name, s), fill=fill, anchor='mm', stroke_width=stroke, stroke_fill=sc or fill); return s


def grain(w, h, seed, amt=.10, cells=(240, 70, 18, 5)): return (1 - amt / 2 + amt * cloudy(w, h, cells, seed))[..., None]


def horse(k, w, tones, flip=False):
    """One of the modelled horses, coloured in. tones are for the darkest grey to the lightest."""
    p = f'{G}/_horse_{k}.png'
    if not os.path.exists(p): subprocess.run([sys.executable, '-W', 'ignore', f'{HERE}/westhorse.py', str(k)], check=True, stdout=subprocess.DEVNULL)
    a = np.asarray(Image.open(p).convert('RGBA'), 'f4') / 255; g = a[..., 0]; g = np.where(a[..., 3] > .02, g, 0); x = [0, .09, .25, .36, .58, .86, 1]; out = np.stack([np.interp(g, x, [t[c] for t in tones]) for c in range(3)] + [a[..., 3] * 255], -1); im = Image.fromarray(np.clip(out, 0, 255).astype('uint8'))
    if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    return im.resize((w, round(w * im.height / im.width)), Image.LANCZOS)


#         ink        mane          shade         mane sheen     coat          light          shine
COATS = dict(bay=((24, 12, 8), (34, 16, 10), (92, 36, 18), (110, 52, 26), (166, 74, 34), (236, 140, 70), (255, 226, 190)), black=((10, 8, 14), (16, 12, 20), (36, 28, 44), (84, 54, 66), (72, 52, 70), (226, 126, 84), (255, 226, 190)), cream=((40, 22, 16), (92, 52, 34), (176, 116, 82), (196, 140, 96), (238, 200, 150), (255, 238, 204), (255, 255, 244)),
             chestnut=((30, 12, 6), (70, 26, 12), (122, 44, 18), (180, 84, 36), (204, 92, 40), (250, 164, 84), (255, 226, 190)), grey=((24, 20, 30), (52, 42, 58), (98, 78, 96), (140, 112, 124), (160, 130, 138), (240, 196, 170), (255, 236, 214)), far=((96, 40, 36), (104, 44, 38), (128, 56, 44), (140, 64, 48), (158, 72, 52), (226, 128, 78), (255, 226, 190)))


def dust(im, x, y, w, h, n, seed, col=(246, 196, 138), a=70):
    r = random.Random(seed); t = Image.new('L', im.size, 0); d = ImageDraw.Draw(t)
    for i in range(n): u, v = r.gauss(0, .42), abs(r.gauss(0, .42)); q = h * r.uniform(.18, .46) * (1 - .4 * v); d.ellipse([x + u * w - q * 1.7, y - v * h - q, x + u * w + q * 1.7, y - v * h + q * .8], fill=min(255, int(a * r.uniform(.6, 1.4) * 2)))
    im.paste(Image.new('RGB', im.size, col), (0, 0), t.filter(ImageFilter.GaussianBlur(h * .07)).point(lambda v: int(v * .62)))


def mural():
    """Wild horses pouring out of the canyon, in the flat style of an old railway poster. 3.44 by 2.20 metres, painted straight on to planks."""
    w, h = 4096, 2620; yy, xx = np.mgrid[0:h, 0:w].astype('f4'); a = np.zeros((h, w, 3), 'f4'); hz = h * .50; stops = [(0, (.10, .30, .38)), (.16, (.20, .44, .48)), (.30, (.72, .66, .50)), (.42, (.96, .70, .38)), (.52, (.98, .58, .26))]
    for i, v in enumerate((0, .09, .17, .24, .31, .37, .43)): m = yy / h >= v; c = [np.interp(v + .03, [s[0] for s in stops], [s[1][k] for s in stops]) for k in range(3)]; a[m] = c        # bands of flat colour, like a printed poster
    im = rgb(a); d = ImageDraw.Draw(im, 'RGBA'); cx, cy, R = w * .5, h * .375, h * .205
    for i in range(36): t = math.radians(i * 10); d.polygon([(cx, cy), (cx + 4000 * math.cos(t), cy + 4000 * math.sin(t)), (cx + 4000 * math.cos(t + .085), cy + 4000 * math.sin(t + .085))], fill=(255, 226, 150, 34))
    for q, c in ((1.16, (255, 214, 130, 90)), (1.0, (255, 236, 176, 255))): d.ellipse([cx - R * q, cy - R * q, cx + R * q, cy + R * q], fill=c)
    for x, y, L, c in ((.20, .13, 760, (236, 200, 150, 150)), (.34, .165, 520, (236, 200, 150, 120)), (.72, .10, 900, (236, 200, 150, 150)), (.86, .145, 560, (236, 200, 150, 120)), (.60, .30, 620, (214, 106, 58, 200)), (.36, .335, 540, (214, 106, 58, 170))): X, Y = x * w, y * h; d.rounded_rectangle([X - L / 2, Y - 15, X + L / 2, Y + 15], 15, fill=c); d.rounded_rectangle([X - L * .22, Y - 42, X + L * .36, Y - 14], 14, fill=c)
    r = random.Random(4)
    def butte(x0, x1, top, base, col, lit, side=1, steps=3):
        """A flat-topped rock with a sunny side and a shaded one."""
        W_ = x1 - x0; L = [(x0 - W_ * .22, base), (x0 - W_ * .06, base - (base - top) * .34), (x0, base - (base - top) * .40)]; q = x0
        for i in range(steps): q += W_ * r.uniform(.010, .026); y = base - (base - top) * (.40 + .60 * (i + 1) / steps); L += [(q, L[-1][1]), (q + W_ * .008, y)]
        T = [(q + (x1 - q - W_ * .06) * t, top + (base - top) * r.uniform(-.018, .018)) for t in np.linspace(.12, .88, 7)]; Rr = [(x1 + (x0 - p[0]) * 1.0, p[1]) for p in L[::-1]]; P = L + T + Rr; d.polygon(P, fill=col)
        for i in range(9): u = r.uniform(.05, .95); gx = x0 + W_ * u; g0, g1 = top + (base - top) * r.uniform(.03, .2), base - (base - top) * r.uniform(.34, .48); ww = W_ * r.uniform(.014, .05); d.polygon([(gx, g0), (gx + ww, g0), (gx + ww * .8, g1), (gx - ww * .1, g1)], fill=lit)
        for i in range(2): y = base - (base - top) * (.52 + .2 * i); d.rectangle([x0 + W_ * .12, y, x1 - W_ * .12, y + (base - top) * .012], fill=lit)
    butte(w * .02, w * .17, h * .345, h * .53, (172, 86, 62), (214, 122, 78)); butte(w * .83, w * .985, h * .330, h * .53, (172, 86, 62), (214, 122, 78)); butte(w * .255, w * .305, h * .300, h * .53, (184, 92, 64), (224, 132, 82)); butte(w * .70, w * .745, h * .315, h * .53, (184, 92, 64), (224, 132, 82))
    butte(-w * .10, w * .135, h * .225, h * .60, (116, 44, 36), (168, 70, 44), steps=4); butte(w * .875, w * 1.12, h * .205, h * .60, (116, 44, 36), (168, 70, 44), steps=4)
    d.polygon([(0, h * .535), (w * .24, h * .520), (w * .5, h * .512), (w * .76, h * .520), (w, h * .535), (w, h), (0, h)], fill=(206, 104, 54)); d.polygon([(0, h * .60), (w * .3, h * .575), (w * .62, h * .59), (w, h * .565), (w, h), (0, h)], fill=(222, 128, 66)); d.polygon([(0, h * .74), (w * .35, h * .70), (w * .7, h * .725), (w, h * .69), (w, h), (0, h)], fill=(196, 94, 46)); d.polygon([(0, h * .90), (w * .28, h * .872), (w * .66, h * .892), (w, h * .865), (w, h), (0, h)], fill=(122, 48, 30))
    def put(k, x, y, W_, coat, flip=False): t = horse(k, int(W_), COATS[coat], flip); im.paste(t, (int(x * w - t.width / 2), int(y * h - t.height * .95)), t)
    # the far end of the herd, then nearer and nearer
    for i, (x, y, s) in enumerate(((.26, .592, 300), (.33, .600, 330), (.405, .594, 300), (.475, .603, 340), (.55, .596, 310), (.625, .604, 350), (.70, .598, 320), (.77, .606, 340))): put((0, 2, 1, 4)[i % 4], x, y, s, 'far')
    dust(im, w * .5, h * .612, w * .62, h * .060, 90, 1)
    for k, x, y, s, c in ((2, .18, .735, 760, 'chestnut'), (1, .375, .728, 720, 'grey'), (4, .60, .732, 760, 'bay'), (0, .825, .738, 800, 'chestnut')): put(k, x, y, s, c)
    dust(im, w * .48, h * .752, w * .74, h * .085, 120, 2, (250, 190, 122))
    put(4, .115, .935, 1320, 'bay'); put(3, .50, .945, 1560, 'black'); put(0, .885, .930, 1330, 'cream'); dust(im, w * .5, h * .975, w * .80, h * .085, 130, 3, (240, 162, 96)); d = ImageDraw.Draw(im, 'RGBA')
    for i in range(70): x = r.uniform(0, w); y = h * r.uniform(.955, 1.0); s = r.uniform(26, 74); [d.polygon([(x + j * s * .16, y), (x + j * s * .5 + r.uniform(-8, 8), y - s * r.uniform(.8, 1.6)), (x + j * s * .16 + s * .13, y)], fill=(70, 62, 30)) for j in range(-2, 3)]
    # old paint on old planks: seams every 20 cm, a little wear
    a = np.asarray(im, 'f4') / 255 * grain(w, h, 9, .16); pw = w * .62 / 3 / 3.44; xc = xx - w / 2 + 40 * pw; seam = np.minimum(np.mod(xc, pw), pw - np.mod(xc, pw)); a *= (1 - .55 * np.exp(-(seam / 3.2) ** 2))[..., None]; a *= (1 + .06 * (np.sin(np.floor(xc / pw) * 12.9) * 43758.5 % 1 - .5))[..., None]; fib = np.asarray(Image.fromarray((np.random.default_rng(2).random((h // 40, w // 2)) * 255).astype('uint8')).resize((w, h), Image.BICUBIC), 'f4') / 255; a *= (.955 + .09 * fib)[..., None]; rgb(a).save(f'{G}/west_mural.jpg', quality=94)


def damask(base=(104, 122, 92), pale=(146, 160, 122), gold=(196, 170, 104), out='west_paper.jpg'):
    """Sage green wallpaper with a paler leafy pattern. Repeats every way."""
    n = 1024; im = Image.new('RGB', (n * 2, n * 2), base); d = ImageDraw.Draw(im)
    def leaf(x, y, a, L, w, c): P = [(x, y)] + [(x + math.cos(a) * L * t - math.sin(a) * w * s * math.sin(math.pi * t) ** .8, y + math.sin(a) * L * t + math.cos(a) * w * s * math.sin(math.pi * t) ** .8) for s, T in ((1, np.linspace(.1, 1, 9)), (-1, np.linspace(1, .1, 9))) for t in T]; d.polygon(P, fill=c)
    def motif(cx, cy):
        for s in (-1, 1):
            for i in range(26): t = i / 25; a = math.pi * (.5 + t * .98); X, Y = cx + s * 330 * math.cos(a) * -1 * (1 - .12 * t), cy + 430 - 860 * t; leaf(X * 1 + 0, Y, math.pi / 2 * (1 if i % 2 else -1) * .8 + (0 if s > 0 else math.pi) * 0 + s * .6, 66, 19, pale)
            for a, L, w in ((-1.15, 250, 62), (-.72, 230, 56), (-.28, 200, 50), (.20, 160, 42)): leaf(cx, cy + 40, -math.pi / 2 + s * (1.57 + a) * .98, L, w, pale); leaf(cx, cy + 40, -math.pi / 2 + s * (1.57 + a) * .98, L * .72, w * .32, base)
            leaf(cx, cy + 90, math.pi / 2 - s * .62, 210, 46, pale); leaf(cx, cy + 90, math.pi / 2 - s * .62, 150, 16, base)
        leaf(cx, cy + 60, -math.pi / 2, 330, 74, pale); leaf(cx, cy + 40, -math.pi / 2, 240, 34, base); leaf(cx, cy + 20, -math.pi / 2, 180, 15, gold); leaf(cx, cy + 90, math.pi / 2, 250, 44, pale); d.ellipse([cx - 34, cy + 40, cx + 34, cy + 108], fill=gold); d.ellipse([cx - 18, cy + 56, cx + 18, cy + 92], fill=base)
    for cx, cy in ((n, n), (0, 0), (2 * n, 0), (0, 2 * n), (2 * n, 2 * n)): motif(cx, cy)
    im = im.resize((n, n), Image.LANCZOS); a = np.asarray(im, 'f4') / 255 * (.96 + .08 * cloudy(n, n, (256, 64, 16), 3, True))[..., None]; x = np.arange(n)[None, :]; a *= (1 + .012 * np.sin(x / n * 2 * np.pi * 128))[..., None]; rgb(a).save(f'{G}/{out}', quality=93)


def tin():
    """One pressed tin ceiling tile, lit from the corner so it looks stamped. Repeats."""
    n = 1024; y, x = np.mgrid[0:n, 0:n].astype('f4') / n * 2 - 1; r = np.hypot(x, y); q = np.maximum(abs(x), abs(y)); th = np.arctan2(y, x); s = lambda e, v, k=90: 1 / (1 + np.exp(-(v - e) * k)); z = .5 * s(.90, q) - .35 * s(.965, q) + .55 * np.exp(-((q - .80) / .030) ** 2) + .8 * np.exp(-((r - .60) / .035) ** 2); pet = np.clip(.44 + .10 * np.cos(8 * th) - r, 0, .25) * 4; z += np.sqrt(np.clip(pet, 0, 1)) * .9 - .5 * np.exp(-((np.mod(th + np.pi / 8, np.pi / 4) - np.pi / 8) * r / .018) ** 2) * (r < .50) * (r > .13); z += .9 * np.sqrt(np.clip(1 - (r / .12) ** 2, 0, 1))
    for cx, cy in ((-1, -1), (-1, 1), (1, -1), (1, 1)):
        dx, dy = x - cx * .74, y - cy * .74; rr = np.hypot(dx, dy); tt = np.arctan2(dy, dx); z += .7 * np.sqrt(np.clip(1 - (rr / (.085 + .025 * np.cos(4 * tt))) ** 2, 0, 1))
    b = np.mod(np.arctan2(y, x) / (2 * np.pi) * 48, 1) - .5; z += .35 * np.sqrt(np.clip(1 - (b / .42) ** 2 - ((r - .70) / .026) ** 2, 0, 1)); [z := (np.roll(z, k, x_) + 2 * z + np.roll(z, -k, x_)) / 4 for k in (1, 2, 1) for x_ in (0, 1)]; gx, gy = np.gradient(z, axis=1) * n / 24, np.gradient(z, axis=0) * n / 24; l = np.clip((-gx * -.5 - gy * -.62 + 1.0) / np.sqrt(gx ** 2 + gy ** 2 + 1), 0, 2.2); a = np.array((.80, .745, .63)) * (.30 + .66 * l)[..., None]; rust = np.clip(cloudy(n, n, (128, 32, 8), 5, True) - .60, 0, 1) * 1.6; a = lerp(a, np.array((.52, .36, .22)), rust[..., None] * .5); rgb(a).save(f'{G}/west_tin.jpg', quality=93)


def boards(w, h, col, seed, planks=5):
    """Painted planks to letter a sign on."""
    yy = np.arange(h)[:, None]; ph = h / planks; s = np.minimum(np.mod(yy, ph), ph - np.mod(yy, ph)); a = np.ones((h, w, 3), 'f4') * np.array(col) / 255; a *= grain(w, h, seed, .22, (300, 90, 26, 7)); f = np.asarray(Image.fromarray((np.random.default_rng(seed).random((h // 2, w // 60 + 2)) * 255).astype('uint8')).resize((w, h), Image.BICUBIC), 'f4') / 255; a *= (.93 + .14 * f)[..., None]; a *= (1 - .5 * np.exp(-(s / 2.2) ** 2))[..., None]; worn = np.clip((cloudy(w, h, (90, 24, 8), seed + 7) - .63) * 7, 0, 1) * f; return rgb(lerp(a, np.array((.55, .42, .30)), (worn * .75)[..., None]))


def signs():
    """Six shop fronts down one picture, each 2048 by 512: what the town across the street is called."""
    im = Image.new('RGB', (2048, 3072)); rows = (('SALOON', 'SARSAPARILLA AND SONGS', (128, 36, 24), (250, 214, 130)), ('GENERAL STORE', 'BEANS, BOOTS AND BUTTONS', (36, 84, 88), (248, 232, 190)), ('SHERIFF', 'BACK SOON', (222, 200, 150), (96, 34, 18)), ('GRAND HOTEL', 'THE BATH IS ON TUESDAYS', (70, 84, 52), (248, 226, 170)), ('BLACKSMITH', 'SHOES FOR HORSES ONLY', (60, 50, 46), (236, 176, 88)), ('TELEGRAPH', 'DOT DOT DASH', (64, 30, 18), (244, 200, 104)))
    for i, (t, u, bg, fg) in enumerate(rows):
        b = boards(2048, 512, bg, 20 + i); d = ImageDraw.Draw(b); dk = tuple(int(v * .42) for v in bg); d.rectangle([22, 22, 2025, 489], outline=fg, width=9); d.rectangle([40, 40, 2007, 471], outline=fg, width=3); s = fit(d, 1030, 222, t, 262, dk, 1800); d.text((1022, 212), t, font=font('Rye', s), fill=fg, anchor='mm'); fit(d, 1024, 410, u, 78, fg, 1500, 'Rye')
        for x in (120, 1928): d.regular_polygon((x, 410, 32), 5, rotation=0, fill=fg)
        im.paste(b, (0, 512 * i))
    im.save(f'{G}/west_signs.jpg', quality=93)


def paper(w, h, seed=0, tone=(238, 218, 170)):
    a = np.ones((h, w, 3), 'f4') * np.array(tone) / 255 * grain(w, h, seed, .14); x = np.linspace(-1, 1, w)[None, :]; y = np.linspace(-1, 1, h)[:, None]; e = np.maximum(abs(x), abs(y)); return rgb(a * (1 - .30 * np.clip((e - .72) / .28, 0, 1)[..., None] ** 2 * np.array((.6, .9, 1.3))))


def notices():
    """Four notices that get pinned up here and there, in a 2 by 2 picture."""
    im = Image.new('RGB', (2048, 2048)); K = 1024
    def head(t, c=RUST, y=150, s=150): fit(d, K / 2, y, t, s, c, K * .84)
    def body(L, y, s=66, gap=86, c=INK): [fit(d, K / 2, y + i * gap, t, s, c, K * .84, 'IMFeENrm28P') for i, t in enumerate(L)]
    for i in range(4):
        p = paper(K, K, 30 + i); d = ImageDraw.Draw(p); d.rectangle([34, 34, K - 35, K - 35], outline=INK, width=8); d.rectangle([52, 52, K - 53, K - 53], outline=INK, width=2)
        if i == 0:
            head('LOST'); body(['one left boot'], 262, 84); x, y = 512, 560; d.polygon([(x - 120, y - 190), (x + 40, y - 210), (x + 44, y + 30), (x + 190, y + 96), (x + 210, y + 150), (x - 20, y + 150), (x - 36, y + 120), (x - 60, y + 160), (x - 124, y + 160), (x - 128, y + 60)], fill=(122, 62, 30)); d.polygon([(x - 120, y - 190), (x - 60, y - 168), (x + 40, y - 210), (x + 41, y - 150), (x - 60, y - 112), (x - 121, y - 140)], fill=(190, 120, 64)); d.line([(x - 60, y - 60), (x + 10, y - 20), (x - 40, y + 20), (x + 20, y + 50)], fill=(236, 196, 130), width=8); d.ellipse([x - 150, y + 84, x - 106, y + 128], outline=(150, 130, 90), width=9); body(['If found, please hop over', 'to the General Store.'], 806)
        elif i == 1:
            head('GRAND DANCE', TEAL, 150, 130); body(['Saturday, when the cows', 'have gone to bed'], 270, 70)
            for j, (x, y) in enumerate(((330, 560), (512, 520), (694, 560))): d.ellipse([x - 52, y + 60, x + 30, y + 122], fill=INK); d.line([(x + 24, y + 88), (x + 24, y - 92)], fill=INK, width=13); d.polygon([(x + 18, y - 98), (x + 96, y - 50), (x + 84, y + 4), (x + 18, y - 52)], fill=INK)
            body(['Two fiddles and a washboard.', 'Kindly leave your spurs at the door.'], 800, 62)
        elif i == 2:
            head('BANK RULES', RUST, 140, 124); body(['1. No spitting.', '2. No singing before noon.', '3. Horses wait outside.', '4. Cows may come in if they', '    are paying something back.', '5. Be nice to the armadillo.'], 290, 70, 108)
        else:
            head('COPPER CREEK', TEAL, 150, 120); body(['and all stops to the sea'], 250, 66); P = [(130, 760), (240, 700), (330, 620), (440, 640), (540, 560), (660, 540), (760, 440), (880, 400)]; d.line(P, fill=INK, width=16); [d.line([(x - 9, y - 20), (x + 9, y + 20)], fill=INK, width=6) for a, b in zip(P, P[1:]) for t in np.linspace(0, 1, 7) for x, y in [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)]]; [d.ellipse([x - 17, y - 17, x + 17, y + 17], fill=CREAM, outline=RUST, width=8) for x, y in P[::2]]; [d.polygon([(x - 60, y + 46), (x - 18, y - 40), (x + 8, y), (x + 30, y - 24), (x + 74, y + 46)], fill=(176, 104, 62)) for x, y in ((250, 470), (420, 430), (700, 760), (560, 800))]; body(['The train comes on Mondays. Usually.'], 890, 58)
        im.paste(p, ((i % 2) * K, (i // 2) * K))
    im.save(f'{G}/west_notices.jpg', quality=93)


def rug():
    """A wool rug in bold stripes and stepped diamonds."""
    w, h = 1536, 2304; U = 24; im = Image.new('RGB', (w // U, h // U)); c = [(142, 38, 24), (232, 206, 154), (30, 34, 40), (206, 128, 48), (34, 92, 98)]; a = np.zeros((h // U, w // U, 3), 'uint8'); H_, W_ = a.shape[:2]
    for y in range(H_):
        for x in range(W_):
            m = abs(x - (W_ - 1) / 2); e = min(y, H_ - 1 - y); k = 0
            if e < 3: k = 2
            elif e < 5: k = 1
            elif e < 12: k = 4 if (abs((x % 8) - 3.5) + (e - 5)) < 5 else 0
            elif e < 14: k = 1
            elif e < 16: k = 2
            else:
                q = (y - 16) % 32 - 15.5 if H_ - 32 >= 32 else 0; t = abs(q) + m * .62; k = 3 if t < 3.2 else 2 if t < 5.2 else 1 if t < 9.2 else 4 if t < 11.2 else 0
                if t > 15: k = 1 if (int(t) % 4 == 0) else 0
            a[y, x] = c[k]
    im = Image.fromarray(a).resize((w, h), Image.NEAREST); b = np.asarray(im, 'f4') / 255; y, x = np.mgrid[0:h, 0:w]; weave = .86 + .14 * np.abs(np.sin(y * np.pi / 6)) * (.8 + .2 * np.sin(x * np.pi / 4 + (y // 6 % 2) * np.pi)); rgb(b * weave[..., None] * grain(w, h, 6, .16)).save(f'{G}/west_rug.jpg', quality=92)


def mat_():
    w, h = 1024, 640; r = np.random.default_rng(3); a = np.ones((h, w, 3), 'f4') * np.array((.60, .43, .235)); n = np.asarray(Image.fromarray((r.random((h, w)) * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.1)), 'f4') / 255; im = rgb(a); d = ImageDraw.Draw(im); d.rectangle([34, 34, w - 35, h - 35], outline=(52, 30, 18), width=20); fit(d, w / 2, 236, 'WIPE YOUR', 170, (52, 30, 18), w * .8); fit(d, w / 2, 424, 'FEET', 200, (52, 30, 18), w * .7); b = np.asarray(im.filter(ImageFilter.GaussianBlur(1.2)), 'f4') / 255; rgb(b * (.55 + .9 * n)[..., None]).save(f'{G}/west_mat.jpg', quality=92)


def boxes():
    """A wall of little numbered deposit boxes, 6 across and 5 up. Repeats."""
    w, h = 1536, 1280; s = 256; im = Image.new('RGB', (w, h), (30, 27, 26)); d = ImageDraw.Draw(im); r = random.Random(8)
    for j in range(5):
        for i in range(6): x, y = i * s, j * s; t = r.uniform(.88, 1.10); c = tuple(int(v * t) for v in (150, 132, 104)); d.rounded_rectangle([x + 9, y + 9, x + s - 10, y + s - 10], 9, fill=c, outline=(216, 190, 142), width=4); d.rounded_rectangle([x + 26, y + 26, x + s - 27, y + s - 27], 5, outline=(96, 80, 58), width=4); d.ellipse([x + 58, y + 142, x + 98, y + 182], fill=(214, 166, 84), outline=(90, 60, 26), width=3); d.rectangle([x + 75, y + 152, x + 81, y + 174], fill=(40, 24, 12)); d.ellipse([x + 158, y + 142, x + 198, y + 182], fill=(214, 166, 84), outline=(90, 60, 26), width=3); d.rectangle([x + 175, y + 152, x + 181, y + 174], fill=(40, 24, 12)); d.rounded_rectangle([x + 68, y + 50, x + 188, y + 118], 8, fill=(232, 212, 164), outline=(90, 60, 26), width=3); d.text((x + 128, y + 84), str(101 + j * 6 + i), font=font('Rye', 50), fill=INK, anchor='mm')
    rgb(np.asarray(im, 'f4') / 255 * grain(w, h, 5, .16)).save(f'{G}/west_boxes.jpg', quality=93)


def glass():
    """Gold letters for the bank's windows, back to front as you see them from inside, with nothing behind them."""
    w, h = 1024, 512; im = Image.new('RGBA', (w, h), (222, 168, 72, 0)); d = ImageDraw.Draw(im)
    for dx, c in ((5, (74, 40, 16, 255)), (0, (240, 190, 88, 255))): fit(d, w / 2 + dx, 190 + dx, 'BANK', 300, c, w * .92); fit(d, w / 2 + dx, 420 + dx // 2, 'COPPER CREEK', 104, c, w * .92)
    a = np.asarray(im.transpose(Image.FLIP_LEFT_RIGHT)).copy(); a[..., 3] = np.where(a[..., 3] > 110, 255, 0); Image.fromarray(a).save(f'{G}/west_glass.png')


def damask2(): damask((84, 112, 138), (118, 146, 168), (232, 196, 124), 'west_paper2.jpg')      # the same pattern in dusky blue, for the office


def cowhide():
    """Big soft-edged patches of brown on cream, with the hair showing."""
    n = 1024; z = cloudy(n, n, (512, 256, 128), 12, True); k = 1 / (1 + np.exp(-(z - .50) * 95)); r = np.random.default_rng(4); hair = np.asarray(Image.fromarray((r.random((n // 10, n)) * 255).astype('uint8')).resize((n, n), Image.BICUBIC), 'f4') / 255; a = lerp(np.array((.86, .78, .64)), np.array((.30, .135, .06)), k[..., None]) * (.80 + .36 * hair)[..., None] * grain(n, n, 8, .16); rgb(a).save(f'{G}/west_hide.jpg', quality=92)


def cameo():
    """Miss Clementine Hart, cut out of black paper, in an oval. 4 by 5."""
    w, h = 1024, 1280; im = paper(w, h, 44, (240, 224, 186)); d = ImageDraw.Draw(im); cx, cy = w / 2, h * .46; P = [(-.02, -.60), (.10, -.585), (.20, -.53), (.265, -.45), (.285, -.36), (.283, -.30), (.300, -.255), (.345, -.185), (.352, -.165), (.335, -.150), (.303, -.145), (.300, -.125), (.318, -.100), (.312, -.082), (.298, -.074), (.308, -.055), (.300, -.034), (.278, -.022), (.276, .010), (.262, .046), (.225, .062), (.170, .050), (.125, .055), (.110, .110), (.120, .190), (.160, .235), (.270, .300), (.350, .390), (.390, .500), (.420, .90), (-.46, .90), (-.42, .46), (-.36, .34), (-.24, .255), (-.145, .20), (-.110, .12), (-.120, .03), (-.170, -.03), (-.235, -.12), (-.262, -.24), (-.245, -.36), (-.19, -.47), (-.11, -.56)]
    Q = []; n = len(P)
    for i in range(n):      # smooth the corners a little
        for t in np.linspace(0, 1, 6)[:-1]: p0, p1, p2, p3 = (P[(i + k) % n] for k in (-1, 0, 1, 2)); Q.append(tuple(.5 * (2 * p1[c] + (p2[c] - p0[c]) * t + (2 * p0[c] - 5 * p1[c] + 4 * p2[c] - p3[c]) * t * t + (3 * p1[c] - p0[c] - 3 * p2[c] + p3[c]) * t ** 3) for c in (0, 1)))
    m = Image.new('L', (w, h), 0); e = ImageDraw.Draw(m); S = 620; e.polygon([(cx - 20 + x * S, cy + 30 + y * S) for x, y in Q], fill=255); e.ellipse([cx - 20 - .33 * S, cy + 30 - .66 * S, cx - 20 - .02 * S, cy + 30 - .38 * S], fill=255); ov = Image.new('L', (w, h), 0); ImageDraw.Draw(ov).ellipse([cx - 400, cy - 470, cx + 400, cy + 470], fill=255); im.paste(INK, (0, 0), Image.fromarray(np.minimum(np.asarray(m), np.asarray(ov))))
    for i in range(7): x, y = cx - 20 - .175 * S + 60 * math.cos(i * .9), cy + 30 - .52 * S + 50 * math.sin(i * .9); d.arc([x - 40, y - 34, x + 40, y + 34], 200, 330, fill=(96, 62, 40), width=4)
    d.ellipse([cx - 404, cy - 474, cx + 404, cy + 474], outline=RUST, width=10); d.ellipse([cx - 424, cy - 494, cx + 424, cy + 494], outline=INK, width=3); fit(d, cx, h * .905, 'MISS CLEMENTINE HART', 74, INK, w * .80); im.save(f'{G}/west_cameo.jpg', quality=93)


def strata():
    """Layers of red sandstone, 10 m wide (repeats without a join) and 16 m high, for the cliff round the porch and the boulders."""
    w, h = 2048, 3072; r = np.random.default_rng(8); tx = os.environ['ASSETS'] + '/tex/'; g = lambda f, a, b: np.tile(np.asarray(Image.open(tx + f).convert('L').resize((w // a, h // b), Image.LANCZOS), 'f4') / 255, (b, a)); d = g('rock_wall_10_diff.jpg', 2, 3); d /= d.mean(); e = g('red_sandstone_wall_diff.jpg', 4, 6); e /= e.mean()
    x = np.arange(w) / w * 2 * np.pi; wob = sum(r.uniform(4, 15) / k * np.sin(k * x + r.uniform(0, 6.28)) for k in range(1, 7)); rows = np.arange(h)[:, None] + wob[None]
    def layers(n, lo): q = np.sort(r.uniform(0, h, n)); v = r.random(n + 1); i = np.searchsorted(q, rows); return lo + (1 - lo) * v[i]
    a = layers(26, 0) * .55 + layers(110, 0) * .30 + .15 * np.sin(rows * .21) ** 2; lo, hi = np.array([.50, .245, .150]), np.array([.90, .57, .37]); c = lo + (hi - lo) * np.clip(a, 0, 1)[..., None]; edge = np.abs(np.diff(layers(26, 0), axis=0, prepend=0)) > .05; dark = np.asarray(Image.fromarray((edge * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(5)), 'f4') / 255; c = c * (1 - .9 * dark[..., None]) * (d ** .75)[..., None] * (1 + (e - 1) * .25)[..., None]
    Image.fromarray((np.clip(c, 0, 1) * 255).astype('uint8')).save(f'{G}/west_strata.jpg', quality=93); c = c * .55 + c.mean(-1, keepdims=True) * .45; Image.fromarray((np.clip(c * np.array([1.06, 1.06, 1.04]) + .12, 0, 1) * 255).astype('uint8')).resize((512, 768), Image.LANCZOS).save(f'{G}/west_strata_pale.jpg', quality=92)


def make():
    for n, f in (('mural.jpg', mural), ('paper.jpg', damask), ('paper2.jpg', damask2), ('hide.jpg', cowhide), ('cameo.jpg', cameo), ('tin.jpg', tin), ('strata.jpg', strata), ('signs.jpg', signs), ('notices.jpg', notices), ('rug.jpg', rug), ('mat.jpg', mat_), ('boxes.jpg', boxes), ('glass.png', glass)):
        if not os.path.exists(f'{G}/west_{n}'): f()


if __name__ == '__main__':
    for n in sys.argv[1:]: globals()[n]()
    make()
