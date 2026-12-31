"""Painted things for the Giant's Kitchen: Delft tiles, a wooden ruler, gingham, a cereal packet, cookbook spines, tins, toast and gingerbread, and the two huge views."""
import os, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
A = os.environ['ASSETS']; G = f'{A}/gen'; F = os.environ['FONTS']
def font(n, s): return ImageFont.truetype(f'{F}/{n}', s)
def fit(D, t, n, s, w):
    while s > 12:
        f = font(n, s)
        if D.textlength(t, font=f) <= w: return f
        s -= 3
    return font(n, s)
def fuzz(w, h, k, seed=1, lo=0., hi=1.):
    """Soft blotches, k across."""
    r = np.random.default_rng(seed); a = Image.fromarray((r.random((max(2, k * h // w), k)) * 255).astype('uint8')).resize((w, h), Image.BICUBIC); return lo + (hi - lo) * np.asarray(a, 'float32') / 255
def wrap(a, k=.18):
    """Blend a picture's far edges into its near ones, so it repeats without a join."""
    for ax in (0, 1):
        a = np.moveaxis(a, ax, 0); n = a.shape[0]; m = int(n * k); t = np.linspace(0, 1, m)[(slice(None),) + (None,) * (a.ndim - 1)]; b = a[:n - m].copy(); b[:m] = a[:m] * t + a[n - m:] * (1 - t); a = np.moveaxis(b, 0, ax)
    return a
def grain(im, amt=.06, seed=1):
    a = np.asarray(im.convert('RGB'), 'float32'); h, w = a.shape[:2]; n = fuzz(w, h, 7, seed) * .5 + fuzz(w, h, 31, seed + 1) * .3 + fuzz(w, h, 160, seed + 2) * .2; return Image.fromarray(np.clip(a * (1 + amt * 2 * (n[..., None] - .5)), 0, 255).astype('uint8'))

BLUE = (38, 74, 146); PALE = (112, 146, 200)
def tiles():
    """Four different Delft tiles; the picture repeats."""
    S = 1024; W = Image.new('RGB', (2 * S, 2 * S), (240, 238, 228)); D = ImageDraw.Draw(W); r = random.Random(4)
    def leaf(x, y, a, L, w, c=BLUE): p = [(x + L * t * math.cos(a) + w * math.sin(math.pi * t) * s * math.sin(a), y + L * t * math.sin(a) - w * math.sin(math.pi * t) * s * math.cos(a)) for s, T in ((1, range(0, 13)), (-1, range(12, -1, -1))) for t in [q / 12 for q in T]]; D.polygon(p, fill=c)
    def stem(P, w=9): D.line(P, fill=BLUE, width=w, joint='curve')
    def tulip(x, y, s):
        for a in (-.42, .42, 0): leaf(x, y, -math.pi / 2 + a, s, s * .22, PALE if a else BLUE)
        [D.line([(x, y - 8), (x + s * .28 * q, y - s * .62)], fill=(240, 238, 228), width=4) for q in (-.5, .5)]
    def daisy(x, y, s):
        for k in range(12): leaf(x, y, k * math.pi / 6, s, s * .15, PALE if k % 2 else BLUE)
        D.ellipse([x - s * .24, y - s * .24, x + s * .24, y + s * .24], fill=BLUE); D.ellipse([x - s * .13, y - s * .13, x + s * .13, y + s * .13], fill=(240, 238, 228))
    for k in range(4):
        ox, oy = k % 2 * S, k // 2 * S; c = ox + S / 2, oy + S / 2
        for qx in (0, 1):
            for qy in (0, 1):                                                                                   # the little scrolls in every corner
                x, y = ox + (S - 62 if qx else 62), oy + (S - 62 if qy else 62); sx, sy = -1 if qx else 1, -1 if qy else 1
                for a, L, w in ((.785, 150, 24), (.30, 118, 17), (1.27, 118, 17)): leaf(x, y, math.atan2(math.sin(a) * sy, math.cos(a) * sx), L, w)
                D.ellipse([x + sx * 128 - 13, y + sy * 128 - 13, x + sx * 128 + 13, y + sy * 128 + 13], fill=PALE)
        cx, cy = c
        if k == 0: stem([(cx, cy + 250), (cx - 10, cy + 60), (cx, cy - 60)], 12); [leaf(cx - 4, cy + 210, a, 190, 34) for a in (-math.pi / 2 - .62, -math.pi / 2 + .62)]; tulip(cx, cy - 40, 210)
        elif k == 1: [stem([(cx, cy + 250), (cx + dx * .4, cy + 60), (cx + dx, cy + dy)], 9) for dx, dy in ((-130, -40), (120, -80), (0, -150))]; daisy(cx - 130, cy - 40, 86); daisy(cx + 120, cy - 80, 86); daisy(cx, cy - 170, 100); [leaf(cx, cy + 180, a, 150, 26) for a in (-2.4, -.74)]
        elif k == 2:                                                                                                   # a teapot
            D.ellipse([cx - 170, cy - 90, cx + 170, cy + 170], fill=PALE); D.ellipse([cx - 60, cy - 128, cx + 60, cy - 70], fill=BLUE); D.ellipse([cx - 20, cy - 164, cx + 20, cy - 124], fill=BLUE); D.line([(cx + 140, cy + 60), (cx + 220, cy + 10), (cx + 262, cy - 72)], fill=BLUE, width=34, joint='curve'); D.arc([cx - 276, cy - 60, cx - 116, cy + 120], 80, 280, fill=BLUE, width=26); D.rectangle([cx - 90, cy + 160, cx + 90, cy + 184], fill=BLUE); daisy(cx, cy + 40, 74)
        else:                                                                                                          # a bird on a twig
            stem([(cx - 220, cy + 170), (cx, cy + 130), (cx + 230, cy + 160)], 13); [leaf(cx + dx, cy + 140, a, 96, 18) for dx, a in ((-150, -1.9), (-60, -1.2), (120, -1.8), (180, -.9), (40, 1.2))]; D.ellipse([cx - 130, cy - 70, cx + 110, cy + 120], fill=PALE); D.ellipse([cx + 34, cy - 154, cx + 160, cy - 30], fill=BLUE); D.polygon([(cx + 152, cy - 106), (cx + 206, cy - 84), (cx + 150, cy - 70)], fill=BLUE); leaf(cx - 20, cy + 10, math.pi - .1, 230, 52); D.ellipse([cx + 108, cy - 116, cx + 126, cy - 98], fill=(240, 238, 228))
        g = 11; D.rectangle([ox, oy, ox + S - 1, oy + g], fill=(196, 192, 182)); D.rectangle([ox, oy + S - g, ox + S, oy + S], fill=(196, 192, 182)); D.rectangle([ox, oy, ox + g, oy + S], fill=(196, 192, 182)); D.rectangle([ox + S - g, oy, ox + S, oy + S], fill=(196, 192, 182))
    W = W.filter(ImageFilter.GaussianBlur(1.6)); grain(W, .05, 3).save(f'{G}/gik_tiles.png')

def ruler():
    """Twenty eight centimetres of wooden ruler."""
    W, H = 4096, 560; wood = Image.open(f'{A}/tex/fine_grained_wood_diff.jpg').convert('RGB').resize((1400, 1400)); im = Image.new('RGB', (W, H)); [im.paste(wood.crop((0, 0, 1400, H)) if k % 2 == 0 else wood.crop((0, 700, 1400, 700 + H)), (k * 1400, 0)) for k in range(3)]
    im = Image.blend(im, Image.new('RGB', (W, H), (246, 204, 122)), .66); D = ImageDraw.Draw(im); INK = (58, 34, 14); u = W / 28; f = font('Cinzel.ttf', 104)
    for i in range(281):
        x = i * u / 10; h = 190 if i % 10 == 0 else 140 if i % 5 == 0 else 92; D.rectangle([x - (4 if i % 10 == 0 else 2.4), 0, x + (4 if i % 10 == 0 else 2.4), h], fill=INK)
    for i in range(1, 28): D.text((i * u, 262), str(i), font=f, fill=INK, anchor='mm')
    D.text((W / 2, 440), 'C E N T I M E T R E S', font=font('Cinzel.ttf', 74), fill=INK, anchor='mm'); im.save(f'{G}/gik_ruler.png')

def gingham():
    S = 1024; a = np.ones((S, S, 3), 'float32') * np.array((250, 246, 238)); q = np.arange(S) // 256 % 2; red = np.array((206, 40, 48)); y, x = np.meshgrid(q, q, indexing='ij'); k = (x + y) / 2
    a = a * (1 - k[..., None]) + red * k[..., None]; t = np.arange(S); w = 1 + .055 * np.where((t[None] // 4 + t[:, None] // 4) % 2, 1, -1) * 1.; a *= w[..., None]; grain(Image.fromarray(np.clip(a, 0, 255).astype('uint8')), .04, 5).save(f'{G}/gik_gingham.png')

def packet():
    """The back of a packet of Alphabet Hoops. The middle is left plain for the word search."""
    W, H = 1536, 2048; a = np.zeros((H, W, 3), 'float32'); y, x = np.mgrid[0:H, 0:W]; an = np.arctan2(y - H * .47, x - W / 2); ray = (np.floor(an / (math.pi / 14)) % 2)[..., None]; a[:] = np.array((250, 196, 44)) * ray + np.array((255, 214, 84)) * (1 - ray); im = Image.fromarray(a.astype('uint8')); D = ImageDraw.Draw(im); r = random.Random(9)
    RED, NAVY, CR = (206, 40, 44), (26, 46, 108), (255, 248, 230)
    D.rounded_rectangle([90, 110, W - 90, 520], 90, fill=RED); D.rounded_rectangle([112, 132, W - 112, 498], 74, outline=CR, width=10); D.text((W / 2, 262), 'ALPHABET', font=font('Cinzel.ttf', 188), fill=CR, anchor='mm'); D.text((W / 2, 418), 'HOOPS', font=font('Cinzel.ttf', 158), fill=(255, 214, 84), anchor='mm')
    for i in range(64):
        px, py = r.choice(((r.uniform(40, W - 40), r.uniform(1560, 2010)), (r.choice((r.uniform(20, 110), r.uniform(W - 110, W - 20))), r.uniform(560, 1540)))); s = r.uniform(52, 78); c = r.choice(((222, 150, 60), (206, 118, 44), (236, 176, 84))); D.ellipse([px - s, py - s, px + s, py + s], fill=tuple(int(v * .74) for v in c)); D.ellipse([px - s, py - s - 9, px + s, py + s - 9], fill=c); D.ellipse([px - s * .42, py - s * .42, px + s * .42, py + s * .42], fill=(166, 96, 34)) if i % 3 else D.text((px, py - 6), r.choice('ABCEFGHKMPRST'), font=font('Cinzel.ttf', int(s * 1.3)), fill=(120, 60, 16), anchor='mm')
    D.rounded_rectangle([190, 590, W - 190, 1590], 50, fill=CR, outline=NAVY, width=14); grain(im, .03, 6).save(f'{G}/gik_packet.png')
    im = Image.new('RGB', (512, 2048), (250, 196, 44)); D = ImageDraw.Draw(im); D.rectangle([0, 0, 511, 260], fill=RED); D.rectangle([60, 420, 452, 1500], fill=CR, outline=NAVY, width=8); D.text((256, 480), 'GOOD FOR YOU', font=fit(D, 'GOOD FOR YOU', 'Cinzel.ttf', 50, 350), fill=NAVY, anchor='mm')
    for i, t in enumerate(('Oats', 'Honey', 'Letters', 'More letters', 'A little salt', 'Sunshine')): D.line([(84, 590 + i * 140), (428, 590 + i * 140)], fill=NAVY, width=4); D.text((92, 655 + i * 140), t, font=font('IMFeENrm28P.ttf', 62), fill=NAVY, anchor='lm')
    im.save(f'{G}/gik_packside.png')

SPINES = (('PUDDINGS', 'and how to eat them', (146, 34, 44)), ('SOUP', 'for every weather', (34, 84, 92)), ('PIES', 'large and larger', (196, 138, 40)), ('CAKES', 'for no reason at all', (92, 44, 96)), ('JAM', 'and other sticky things', (170, 60, 30)), ('BREAD', 'its rise and rise', (52, 92, 50)), ('BISCUITS', 'please hide this book', (30, 52, 104)), ('BREAKFAST', 'all day', (178, 92, 104)))
def spines():
    W, H = 384, 1792
    for i, (t, s, c) in enumerate(SPINES):
        im = Image.new('RGB', (H, W), c); D = ImageDraw.Draw(im); g = (238, 202, 120)
        for x in (70, 96, H - 96, H - 70, 330, H - 330): D.rectangle([x - (5 if x in (70, H - 70) else 3), 0, x + (5 if x in (70, H - 70) else 3), W], fill=g)
        D.text((H / 2, W * .42), t, font=fit(D, t, 'Cinzel.ttf', 178, H - 760), fill=g, anchor='mm'); D.text((H / 2, W * .74), s, font=fit(D, s, 'IMFeENit28P.ttf', 74, H - 760), fill=g, anchor='mm')
        for x in (200, H - 200): D.polygon([(x, W / 2 - 62), (x + 62, W / 2), (x, W / 2 + 62), (x - 62, W / 2)], outline=g, width=6); D.ellipse([x - 17, W / 2 - 17, x + 17, W / 2 + 17], fill=g)
        grain(im, .10, 20 + i).rotate(90, expand=True).save(f'{G}/gik_spine{i}.png')
    W, H = 512, 1024; a = np.ones((H, W, 3), 'float32') * np.array((236, 224, 196)); t = np.random.default_rng(2).random(W); a *= (1 - .20 * (np.repeat(t[::3], 3)[:W] > .55))[None, :, None]; a *= (.95 + .05 * fuzz(W, H, 9, 4))[..., None]; Image.fromarray(a.astype('uint8')).save(f'{G}/gik_pages.png')

def tins():
    """Labels that wrap right round three storage tins, and one for the mustard."""
    for i, (t, c, k) in enumerate((('TEA', (40, 104, 96), (246, 240, 220)), ('SUGAR', (190, 66, 60), (250, 242, 226)), ('FLOUR', (44, 74, 132), (246, 240, 224)))):
        W, H = 2048, 1024; im = Image.new('RGB', (W, H), k); D = ImageDraw.Draw(im); D.rectangle([0, 0, W, 130], fill=c); D.rectangle([0, H - 130, W, H], fill=c)
        for x in range(0, W, 128): D.polygon([(x, 130), (x + 64, 196), (x + 128, 130)], fill=c); D.polygon([(x, H - 130), (x + 64, H - 196), (x + 128, H - 130)], fill=c)
        for q in (0, 1): x = W * (q + .5) / 2; D.text((x, H / 2), t, font=fit(D, t, 'Cinzel.ttf', 270, 800), fill=c, anchor='mm'); [D.line([(x - 300, y), (x + 300, y)], fill=c, width=9) for y in (H / 2 - 178, H / 2 + 178)]
        grain(im, .03, 40 + i).save(f'{G}/gik_tin{i}.png')
    W, H = 2048, 512; im = Image.new('RGB', (W, H), (236, 184, 40)); D = ImageDraw.Draw(im); D.rectangle([0, 0, W, 54], fill=(150, 26, 30)); D.rectangle([0, H - 54, W, H], fill=(150, 26, 30))
    for q in range(4): x = W * (q + .5) / 4; D.rounded_rectangle([x - 225, 110, x + 225, H - 110], 40, fill=(250, 240, 210), outline=(150, 26, 30), width=8); D.text((x, H / 2 - 30), 'MUSTARD', font=fit(D, 'MUSTARD', 'Cinzel.ttf', 90, 390), fill=(150, 26, 30), anchor='mm'); D.text((x, H / 2 + 62), 'mild as a lamb', font=font('IMFeENit28P.ttf', 54), fill=(70, 40, 20), anchor='mm')
    im.save(f'{G}/gik_mustard.png'); W, H = 1536, 522; im = Image.new('RGB', (W, H), (250, 240, 214)); D = ImageDraw.Draw(im); D.rounded_rectangle([26, 26, W - 26, H - 26], 40, outline=(176, 34, 40), width=9); D.text((W / 2, H / 2), 'BREAD', font=font('Cinzel.ttf', 330), fill=(176, 34, 40), anchor='mm'); im.save(f'{G}/gik_bread.png')

def toast():
    W = 1024; n = fuzz(W, W, 6, 1) * .45 + fuzz(W, W, 24, 2) * .3 + fuzz(W, W, 90, 3) * .25; a = np.array((236, 190, 116)) * (1 - n[..., None] * .5) + np.array((168, 98, 36)) * (n[..., None] * .5); im = Image.fromarray(a.astype('uint8')); D = ImageDraw.Draw(im); r = random.Random(3)
    for i in range(1500): x, y, s = r.uniform(0, W), r.uniform(0, W), abs(r.gauss(0, 5)) + 2; D.ellipse([x - s, y - s * .8, x + s, y + s * .8], fill=(lambda q: (176 + q, 116 + q, 52 + q // 2))(r.randint(-20, 16))); D.arc([x - s, y - s * .8, x + s, y + s * .8], 20, 170, fill=(246, 212, 150), width=2)
    Image.fromarray(wrap(np.asarray(im.filter(ImageFilter.GaussianBlur(1)), 'float32')).astype('uint8')).resize((1024, 1024)).save(f'{G}/gik_toast.png')
    n = fuzz(W, W, 9, 7) * .5 + fuzz(W, W, 60, 8) * .3 + fuzz(W, W, 260, 9) * .2; a = np.array((176, 98, 42)) * (.80 + .38 * n[..., None]); im = Image.fromarray(np.clip(a, 0, 255).astype('uint8')); D = ImageDraw.Draw(im); [D.ellipse([x - s, y - s, x + s, y + s], fill=(116, 58, 22)) for x, y, s in ((r.uniform(0, W), r.uniform(0, W), r.uniform(1, 3.4)) for _ in range(900))]; Image.fromarray(wrap(np.asarray(im, 'float32')).astype('uint8')).resize((1024, 1024)).save(f'{G}/gik_ginger.png')
    n = fuzz(W, W, 5, 17) * .6 + fuzz(W, W, 200, 18) * .4; a = np.array((232, 186, 112)) * (.90 + .16 * n[..., None]); Image.fromarray(wrap(np.clip(a, 0, 255)).astype('uint8')).resize((1024, 1024)).save(f'{G}/gik_biscuit.png')

def views():
    """The room beyond and the garden outside, both wrapped right round. Soft, because they're a very long way off when you're this small."""
    a = Image.open(f'{A}/hdri/lythwood_lounge.jpg').convert('RGB').resize((4096, 2048), Image.LANCZOS); a = np.roll(np.asarray(a), -int(4096 * .60) + 2048, 1); im = Image.fromarray(a); big = Image.new('RGB', (4096 + 400, 2048)); big.paste(im.crop((4096 - 200, 0, 4096, 2048)), (0, 0)); big.paste(im, (200, 0)); big.paste(im.crop((0, 0, 200, 2048)), (4296, 0)); im = big.filter(ImageFilter.GaussianBlur(11)).crop((200, 0, 4296, 2048)); im = ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(1.12)).enhance(.92); im.resize((2048, 1024), Image.LANCZOS).save(f'{G}/gik_lounge.jpg', quality=93)
    a = Image.open(f'{A}/hdri/suburban_garden.jpg').convert('RGB').resize((4096, 2048), Image.LANCZOS); a = np.roll(np.asarray(a), -int(4096 * .57) + 2048, 1); im = Image.fromarray(a).filter(ImageFilter.GaussianBlur(2.4)); im = ImageEnhance.Color(ImageEnhance.Brightness(im).enhance(1.10)).enhance(1.12); im.save(f'{G}/gik_garden.jpg', quality=93)

def make():
    for n, f in (('tiles.png', tiles), ('ruler.png', ruler), ('gingham.png', gingham), ('packside.png', packet), ('pages.png', spines), ('mustard.png', tins), ('biscuit.png', toast), ('garden.jpg', views)):
        if not os.path.exists(f'{G}/gik_{n}'): f()
if __name__ == '__main__': [os.remove(f'{G}/{f}') for f in os.listdir(G) if f.startswith('gik_')]; make()
