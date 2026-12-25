"""Paintings for the space station: hull panels, planets, signs."""
import math, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from art2d import wear, noise
G = os.environ['ASSETS'] + '/gen'; FO = os.environ['FONTS']


def font(s): return ImageFont.truetype(next(f'{FO}/{f}' for f in sorted(os.listdir(FO)) if f.lower().startswith('chakra')), s)


def plate(d, x0, y0, x1, y1, base, lift=14, r=10, w=3):
    """A panel with a lit top edge and a dark gap round it."""
    d.rounded_rectangle([x0, y0, x1, y1], r, fill=tuple(int(v * .42) for v in base)); a = w; d.rounded_rectangle([x0 + a, y0 + a, x1 - a, y1 - a], r, fill=tuple(min(255, v + lift) for v in base)); d.rounded_rectangle([x0 + a, y0 + a + 2, x1 - a, y1 - a], r, fill=base)


def bolts(d, x0, y0, x1, y1, base, m=20, s=6):
    for x in (x0 + m, x1 - m):
        for y in (y0 + m, y1 - m): d.ellipse([x - s, y - s, x + s, y + s], fill=tuple(int(v * .55) for v in base)); d.ellipse([x - s + 2, y - s + 1, x + s - 2, y + s - 3], fill=tuple(min(255, int(v * 1.08)) for v in base))


def hull(path, base, seed, S=2048, accent=(214, 112, 40)):
    """Tiled wall panelling, 1.4 m across: big plates, small hatches, vents, a coloured flash."""
    r = random.Random(seed); im = Image.new('RGB', (S, S), tuple(int(v * .4) for v in base)); d = ImageDraw.Draw(im); g = S // 8; used = [[0] * 8 for _ in range(8)]
    for y in range(8):
        for x in range(8):
            if used[y][x]: continue
            opts = [(3, 2), (2, 3), (2, 2), (4, 1), (2, 1), (1, 2), (1, 1)]; r.shuffle(opts); opts.sort(key=lambda o: -o[0] * o[1] + r.random() * 3)
            for w, h in opts:
                if x + w <= 8 and y + h <= 8 and not any(used[y + j][x + i] for j in range(h) for i in range(w)): break
            for j in range(h):
                for i in range(w): used[y + j][x + i] = 1
            x0, y0, x1, y1 = x * g, y * g, (x + w) * g - 1, (y + h) * g - 1; dv = r.randint(-9, 7); b = tuple(max(0, min(255, v + dv + r.randint(-2, 2))) for v in base); plate(d, x0, y0, x1, y1, b)
            if w * h >= 2: bolts(d, x0, y0, x1, y1, b)
            k = r.random(); cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
            if w * h >= 4 and k < .45: plate(d, x0 + 60, y0 + 60, x1 - 60, y1 - 60, tuple(int(v * .97) for v in b), 10, 18)
            elif k < .60 and w >= 2: [d.rounded_rectangle([x0 + 70, cy - 60 + q * 26, x1 - 70, cy - 48 + q * 26], 5, fill=tuple(int(v * .30) for v in b)) for q in range(5)]
            elif k < .72 and w * h >= 2: d.rounded_rectangle([cx - 90, cy - 14, cx + 90, cy + 14], 6, fill=accent)
            elif k < .84: d.rounded_rectangle([cx - 44, cy - 34, cx + 44, cy + 34], 8, fill=tuple(int(v * .5) for v in b)); d.rounded_rectangle([cx - 36, cy - 26, cx + 36, cy + 26], 6, fill=tuple(int(v * .82) for v in b)); [d.rectangle([cx - 26, cy - 14 + q * 12, cx + 26 - q * 9, cy - 10 + q * 12], fill=tuple(int(v * .5) for v in b)) for q in range(3)]
    wear(im, .13, seed).save(path)


def deck(path, S=1024):
    """Floor: hexagon grip plates."""
    im = Image.new('RGB', (S, S), (30, 34, 40)); d = ImageDraw.Draw(im); n = 8; w = S / n; h = w * math.sqrt(3) / 2; rows = round(S / h); h = S / rows
    for j in range(-1, rows + 2):
        for i in range(-1, n + 2): cx = (i + .5 * (j % 2)) * w; cy = j * h; P = lambda q: [(cx + q * w * .577 * math.cos(math.pi / 6 + k * math.pi / 3), cy + q * w * .577 * math.sin(math.pi / 6 + k * math.pi / 3)) for k in range(6)]; d.polygon(P(.93), fill=(92, 98, 106)); d.polygon([(a, b + 2) for a, b in P(.86)], fill=(64, 70, 78)); d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(98, 104, 112))
    wear(im, .22, 4).save(path)


def fbm(W, H, cells, seed): return noise(W, H, cells, seed)


def space(W, H, seed, tint):
    """Stars and a soft cloud of gas."""
    a = fbm(W, H, (3, 7, 15, 31, 63), seed); b = fbm(W, H, (2, 5, 11, 23, 47), seed + 9); n = np.clip((a - .46) * 3.2, 0, 1) ** 1.5; m = np.clip((b - .44) * 3, 0, 1); im = np.zeros((H, W, 3), np.float32) + np.array((5, 7, 15))
    for c, k in zip(tint, (n * m, n * (1 - m))): im += k[..., None] * np.array(c)
    r = random.Random(seed); st = Image.new('RGB', (W, H)); d = ImageDraw.Draw(st)
    for _ in range(W * H // 3600): x, y = r.uniform(0, W), r.uniform(0, H); s = r.choice((.8, .8, 1, 1, 1.5, 2.2)); c = r.randint(90, 255); t = r.choice(((1, 1, 1), (1, .88, .76), (.8, .9, 1))); d.ellipse([x - s, y - s, x + s, y + s], fill=tuple(int(c * v) for v in t))
    s = np.asarray(st, np.float32); big = np.asarray(st.filter(ImageFilter.GaussianBlur(3)), np.float32); return im + s + big * 1.2


def ball(W, H, cx, cy, R, sun):
    """Per-pixel sphere: mask, normal, light."""
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); nx, ny = (x - cx) / R, (cy - y) / R; q = nx * nx + ny * ny; nz = np.sqrt(np.clip(1 - q, 0, 1)); L = np.array(sun) / np.linalg.norm(sun); lit = np.clip(nx * L[0] + ny * L[1] + nz * L[2], -1, 1); edge = np.clip((1 - np.sqrt(q)) * R / 1.6, 0, 1); return x, y, nx, ny, nz, q, lit, edge


def saturn(path, W=4096, H=4096):
    """The view from the crew deck: a ringed giant, two moons."""
    im = space(W, H, 5, ((60, 34, 96), (16, 62, 92))); cx, cy, R = W * .56, H * .47, W * .112; x, y, nx, ny, nz, q, lit, edge = ball(W, H, cx, cy, R, (-.72, .42, .55)); tl = .36; u = nx * math.cos(tl) + ny * math.sin(tl); v = -nx * math.sin(tl) + ny * math.cos(tl); inc = .30
    lat = v * math.sqrt(1 - inc ** 2) + nz * inc; w = fbm(W, H, (9, 24, 60), 3) - .5; b = lat + w * .05 * (1 - np.abs(lat)); s = .5 + .20 * np.sin(b * 21) + .16 * np.sin(b * 47 + 1) + .10 * np.sin(b * 95 + 2) + w * .25; s = np.clip(s, 0, 1)[..., None]; col = np.array((226, 176, 118)) * s + np.array((150, 92, 66)) * (1 - s); band = np.clip(1 - np.abs(lat + .28) * 9, 0, 1)[..., None]; col = col * (1 - band * .35) + np.array((240, 214, 170)) * band * .35
    sh = np.clip(lit * 1.25 + .03, .012, 1) ** .85 * (.55 + .45 * nz); rx, ry = (x - cx) / R, (cy - y) / R; ru = rx * math.cos(tl) + ry * math.sin(tl); rv = (-rx * math.sin(tl) + ry * math.cos(tl)) / inc; rho = np.sqrt(ru * ru + rv * rv)
    # thin shadow the rings drop on the globe
    rs = np.abs(lat - .10 - .10 * u); sh = sh * (1 - .55 * np.clip(1 - rs * 16, 0, 1)); im = im * (1 - edge[..., None]) + col * sh[..., None] * edge[..., None]
    a = np.where((rho > 1.28) & (rho < 2.25), .30 + .55 * (.5 + .5 * np.sin(rho * 58)) * (.5 + .5 * np.sin(rho * 23 + 1)) + .22, 0); a = a * np.where(np.abs(rho - 1.86) < .035, .08, 1) * np.clip((rho - 1.28) * 22, 0, 1) * np.clip((2.25 - rho) * 22, 0, 1); front = rv < 0; a = np.where((q < 1) & ~front, 0, a); L = np.array((-.72, .42)); al = rx * .864 - ry * .504; pe = np.abs(rx * .504 + ry * .864); dark = np.clip((1.02 - pe) * 9, 0, 1) * np.clip(al * 6, 0, 1) * (.90); a2 = a[..., None]
    rc = (np.array((236, 208, 170)) * (.70 + .3 * np.sin(rho * 31))[..., None]) * (1 - dark)[..., None]; im = im * (1 - a2) + rc * a2; halo = np.exp(-np.clip(np.sqrt(q) - 1, 0, 9) * 26) * (q >= 1) * np.clip(-nx * .72 + ny * .42 + .35, 0, 1); im += halo[..., None] * np.array((150, 108, 70)) * .8
    for mx, my, mr, mc, sd in ((.21, .30, .026, (176, 170, 164), 21), (.86, .66, .015, (150, 176, 196), 22)):
        X0, Y0, k = int(W * mx), int(H * my), int(W * mr * 1.3); _, _, a1, a2_, a3, qq, li, ed = ball(2 * k, 2 * k, k, k, W * mr, (-.72, .42, .55)); t = (.62 + .7 * (noise(2 * k, 2 * k, (4, 9, 22, 45), sd) - .35))[..., None]; c = np.array(mc) * t * np.clip(li * 1.2 + .02, .01, 1)[..., None]; pt = im[Y0 - k:Y0 + k, X0 - k:X0 + k]; pt[:] = pt * (1 - ed[..., None]) + c * ed[..., None]
    Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)).save(path)


def earth(path, W=4096, H=4096):
    """The view from the bridge: home, with the sun just coming round the edge."""
    im = space(W, H, 14, ((22, 50, 110), (70, 30, 84))); cx, cy, R = W * .50, H * .86, W * .40; x, y, nx, ny, nz, q, lit, edge = ball(W, H, cx, cy, R, (.46, .80, .34)); n = fbm(W, H, (4, 9, 19, 40, 90), 8); land = np.clip((n - .515) * 26, 0, 1)[..., None]; hi = np.clip((n - .56) * 9, 0, 1)[..., None]; sea = np.array((10, 44, 104)) + np.array((10, 46, 56)) * np.clip((n - .44) * 12, 0, 1)[..., None]; gr = np.array((44, 92, 48)) * (1 - hi) + np.array((150, 126, 82)) * hi; col = sea * (1 - land) + gr * land
    cl = np.clip((fbm(W, H, (5, 13, 30, 70, 150), 31) - .50) * 5.5, 0, 1)[..., None]; col = col * (1 - cl) + np.array((244, 248, 252)) * cl; sh = np.clip(lit * 1.5 + .06, .0, 1.15)[..., None]; r = np.random.default_rng(2); night = np.clip(-lit * 6 + .25, 0, 1)[..., None] * land * (1 - cl); city = (r.random((H // 4, W // 4)) > .965).astype(np.float32) * np.clip((noise(W // 4, H // 4, (30, 60, 120), 4) - .5) * 6, 0, 1); city = np.asarray(Image.fromarray((city * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32)[..., None] / 255
    g = col * sh + np.array((255, 184, 96)) * city * night * 1.3; rim = (np.clip(1 - nz, 0, 1) ** 3)[..., None] * np.clip(lit + .45, 0, 1)[..., None]; g = g * (1 - rim * .6) + np.array((110, 180, 255)) * rim; im = im * (1 - edge[..., None]) + g * edge[..., None]; d = np.sqrt(q); halo = np.exp(-np.clip(d - 1, 0, 9) * 34) * (q >= 1) * np.clip(nx * .50 + ny * .86 + .25, 0, 1.2); im += halo[..., None] * np.array((90, 160, 255)) * 1.1
    sx, sy = cx + R * .52, cy - R * .885; ds = np.hypot(x - sx, y - sy) / W; im += (np.exp(-ds * 120) * 340)[..., None] * np.array((1, .95, .84)) + (np.exp(-ds * 26) * 95)[..., None] * np.array((1, .82, .60)) + (np.exp(-((y - sy) / W * 320) ** 2) * np.exp(-np.abs(x - sx) / W * 9) * 70)[..., None] * np.array((.8, .9, 1))
    Image.fromarray(np.clip(im, 0, 255).astype(np.uint8)).save(path)


def sign(path, W, H, lines, bg=(226, 228, 230), fg=(26, 32, 42), bar=None):
    im = Image.new('RGB', (W, H), bg); d = ImageDraw.Draw(im); d.rounded_rectangle([6, 6, W - 7, H - 7], 16, outline=fg, width=5)
    if bar: d.rectangle([14, 14, W - 15, 14 + H * .16], fill=bar)
    y = H * (.24 if bar else .10); hh = (H * .94 - y) / len(lines)
    for t in lines:
        s = int(hh * .80)
        while font(s).getlength(t) > W * .86: s -= 2
        d.text((W / 2, y + hh / 2), t, fill=fg, font=font(s), anchor='mm'); y += hh
    im.save(path)


def hazard(path, W=1024, H=128):
    im = Image.new('RGB', (W, H), (232, 168, 30)); d = ImageDraw.Draw(im); s = 64
    for x in range(-H, W + H, s * 2): d.polygon([(x, H), (x + s, H), (x + s + H, 0), (x + H, 0)], fill=(26, 26, 28))
    wear(im, .16, 7).save(path)


J = {'spc_white': lambda p: hull(p, (206, 210, 214), 3), 'spc_grey': lambda p: hull(p, (112, 120, 130), 8, accent=(40, 150, 160)), 'spc_deck': deck, 'spc_saturn': saturn, 'spc_earth': earth, 'spc_hazard': hazard,
     'spc_s1': lambda p: sign(p, 1024, 256, ['HALCYON STATION'], (24, 40, 66), (232, 238, 244)), 'spc_s2': lambda p: sign(p, 512, 256, ['DECK 1', 'CREW'], bar=(214, 112, 40)), 'spc_s3': lambda p: sign(p, 512, 256, ['DECK 2', 'SCIENCE'], bar=(40, 150, 160)), 'spc_s4': lambda p: sign(p, 512, 256, ['DECK 3', 'BRIDGE'], bar=(60, 96, 190))}


def make(only=()):
    for n, f in J.items():
        p = f'{G}/{n}.png'
        if n in only or not os.path.exists(p): f(p); print('painted', n)


if __name__ == '__main__': import sys; make(sys.argv[1:] or tuple(J))
