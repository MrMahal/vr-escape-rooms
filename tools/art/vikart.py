"""Paintings for the Viking Ice Hall: carvings, hangings, a sail and ice. Everything goes to gen/vik_*.jpg."""
import math, os, random, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from samart import cloudy, rgb
A = os.environ['ASSETS']; G = f'{A}/gen'; T = f'{A}/tex'; rad = math.radians
def soft(a, s): return np.asarray(Image.fromarray((np.clip(a, 0, 1) * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(s)), 'f4') / 255
def grain(name, w, h, nx=1, ny=1): a = np.asarray(Image.open(f'{T}/{name}_diff.jpg').convert('RGB').resize((-(-w // nx), -(-h // ny)), Image.LANCZOS), 'f4') / 255; a = np.tile(a, (ny, nx, 1))[:h, :w]; return a / a.mean((0, 1))


def carve(hgt, paint, wood, base=(.30, .165, .085), deep=.55, light=(-.5, -.7), depth=26):
    """Turn a height map (0 to 1) into carved and painted wood, lit from the top left."""
    gy, gx = np.gradient(hgt * depth); shade = np.clip(1 + (gx * -light[0] + gy * -light[1]) * .55, .30, 1.9); ao = np.clip(1 - (soft(hgt, 9) - hgt) * 1.6, .35, 1.15); a = np.array(base)[None, None] * wood; k = paint[..., 3:] * .82; a = a * (1 - k) + paint[..., :3] * (.72 + .28 * wood) * k; return np.clip(a * (shade * ao * (1 - deep * (1 - np.clip(hgt * 3, 0, 1))))[..., None], 0, 1)


def knot():
    """Three straps plaited together, over and under, repeating without a join. 1.2 m by .30 m."""
    w, h = 2048, 512; x = np.arange(w)[None] / w; y = (np.arange(h)[:, None] + .5) / h * 2 - 1; n = 3; Hm = np.zeros((h, w), 'f4'); P = np.zeros((h, w, 4), 'f4'); best = np.full((h, w), -9., 'f4'); cols = ((.86, .58, .17), (.62, .13, .07), (.14, .36, .33)); R = .185
    for i, c in enumerate(cols):
        ph = 2 * math.pi * i / 3; cy = .56 * np.sin(2 * math.pi * n * x + ph); dy = .56 * 2 * math.pi * n * np.cos(2 * math.pi * n * x + ph) * (h / 2) / w; dist = np.abs(y - cy) / np.sqrt(1 + dy * dy); over = np.sin(2 * (2 * math.pi * n * x + ph)) * .5; z = np.where(dist < R, over, -9); m = (dist < R) & (z > best); best = np.where(m, z, best); prof = np.sqrt(np.clip(1 - (dist / R) ** 2, 0, 1)) * .72 + .28 * (np.abs(dist / R - .0) < .22); Hm = np.where(m, .35 + .45 * prof + .14 * over, Hm); edge = dist > R * .80
        for k in range(3): P[..., k] = np.where(m, np.where(edge, c[k] * .35, c[k]), P[..., k])
        P[..., 3] = np.where(m, 1, P[..., 3])
    rim = np.abs(y) > .86; Hm = np.where(rim, .9, Hm); P[..., :3] = np.where(rim[..., None], np.array((.80, .52, .16)), P[..., :3]); P[..., 3] = np.where(rim, .85, P[..., 3]); H2 = np.pad(Hm, ((0, 0), (40, 40)), 'wrap'); H2 = soft(H2, 2.2); P2 = np.pad(P, ((0, 0), (40, 40), (0, 0)), 'wrap'); wood = np.pad(grain('dark_planks', w, h, 2, 1), ((0, 0), (40, 40), (0, 0)), 'wrap'); rgb(carve(H2, P2, wood)[:, 40:-40]).save(f'{G}/vik_knot.jpg', quality=94)


class Relief:
    """Draw shapes one on top of another as if cutting them out of a board: each has a height and a colour."""
    def __init__(s, w, h, k=1): s.w, s.h = w, h; s.H = np.full((h, w), .10, 'f4'); s.P = np.zeros((h, w, 4), 'f4')
    def mask(s, f):
        """Only the piece of the board that the shape touches, with a margin, so that small shapes are quick."""
        m = Image.new('L', (s.w, s.h), 0); f(ImageDraw.Draw(m)); b = m.getbbox() or (0, 0, 1, 1); g = 48; b = (max(0, b[0] - g), max(0, b[1] - g), min(s.w, b[2] + g), min(s.h, b[3] + g)); return np.asarray(m.crop(b).filter(ImageFilter.GaussianBlur(1.2)), 'f4') / 255, b
    def put(s, mb, hgt, col, round_=10, a=1.0, line=True):
        m, b = mb; cut = (slice(b[1], b[3]), slice(b[0], b[2])); H, P = s.H[cut], s.P[cut]; r = soft(m, round_) * m; q = m * (hgt * .55 + hgt * .45 * np.clip(r * 1.6 - .55, 0, 1)); H[:] = H * (1 - m) + q * m; e = np.clip((m - np.clip(soft(m, 4.5) * 2 - 1, 0, 1)) * 1.6, 0, 1) if line else m * 0
        for k in range(3): P[..., k] = P[..., k] * (1 - m) + (col[k] * (1 - .62 * e)) * m
        P[..., 3] = P[..., 3] * (1 - m) + a * m
    def strap(s, pts, r, hgt, col, a=1.0):
        """A tapering strap. r is a number or (start, end)."""
        p = np.array(pts, 'f4'); n = max(24, int(np.hypot(*np.diff(p, axis=0).T).sum() / 5)); t = np.linspace(0, len(p) - 1, n); i = np.clip(t.astype(int), 0, len(p) - 2); f = (t - i)[:, None]; g = lambda j: p[np.clip(i + j, 0, len(p) - 1)]; q = .5 * (2 * g(0) + (g(1) - g(-1)) * f + (2 * g(-1) - 5 * g(0) + 4 * g(1) - g(2)) * f ** 2 + (3 * g(0) - g(-1) - 3 * g(1) + g(2)) * f ** 3); c = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; u = np.linspace(0, c[-1], n); q = np.stack([np.interp(u, c, q[:, 0]), np.interp(u, c, q[:, 1])], 1); R = np.linspace(*(r if isinstance(r, tuple) else (r, r)), n)
        def draw(d): [d.ellipse((x - k, y - k, x + k, y + k), fill=255) for (x, y), k in zip(q, R)]
        s.put(s.mask(draw), hgt, col, max(3, float(np.mean(R)) * .55), a); return q


def spiral(x, y, r, a0, turns, s=1): return [(x + s * r * (1 - k) * math.cos(a0 + k * turns * 6.283), y + r * (1 - k) * math.sin(a0 + k * turns * 6.283)) for k in np.linspace(0, .88, 26)]
GOLD, RED, TEAL, CREAM, RUST, BLUE = (.88, .60, .18), (.64, .12, .07), (.13, .40, .36), (.86, .76, .56), (.66, .28, .10), (.16, .28, .48)


def tree():
    """The great ash tree, with an eagle at the top, four stags eating the leaves and a serpent in the roots. 2.2 m wide, 2.4 high."""
    w, h = 2640, 2880; R = Relief(w, h); r = random.Random(5); X = lambda u: w / 2 + u * w / 2; Y = lambda v: v * h
    # the serpent goes round behind everything
    ser = [(X(-.10), Y(.955)), (X(-.52), Y(.965)), (X(-.86), Y(.90)), (X(-.90), Y(.80)), (X(-.66), Y(.765)), (X(-.40), Y(.82)), (X(-.18), Y(.895)), (X(.14), Y(.900)), (X(.40), Y(.825)), (X(.64), Y(.765)), (X(.89), Y(.80)), (X(.87), Y(.90)), (X(.62), Y(.955)), (X(.38), Y(.930))]; q = R.strap(ser, (14, 50), .55, TEAL)
    for i in range(0, len(q), 15): x, y = q[i]; k = 14 + 36 * i / len(q); R.put(R.mask(lambda d: d.ellipse((x - k * .42, y - k * .42, x + k * .42, y + k * .42), fill=255)), .62, GOLD, 4)
    hx, hy = q[-1]; R.put(R.mask(lambda d: d.polygon([(hx + 60, hy - 62), (hx - 30, hy - 70), (hx - 130, hy - 34), (hx - 178, hy + 4), (hx - 120, hy + 18), (hx - 160, hy + 52), (hx - 60, hy + 62), (hx + 50, hy + 56)], fill=255)), .74, TEAL, 16); R.put(R.mask(lambda d: d.ellipse((hx - 52, hy - 40, hx - 20, hy - 8), fill=255)), .9, GOLD, 4)
    # roots and trunk
    for a, b, c in ((-.30, .90, 24), (-.62, .935, 20), (.28, .955, 24), (.58, .87, 20), (-.05, .975, 22)): R.strap([(X(0), Y(.60)), (X(a * .22), Y(.74)), (X(a * .62), Y(.82)), (X(a), Y(b))], (78, c), .78, RUST)
    for u in (-.060, 0, .060): R.strap([(X(u), Y(.80)), (X(u * .55 + .016), Y(.66)), (X(u * -.5), Y(.53)), (X(u * .8), Y(.40)), (X(u * .5), Y(.26))], (82, 52), .86, (.58, .30, .13))
    # boughs, each ending in a curl, with leaves along it
    B = []
    for s in (-1, 1):
        for v0, u1, v1, c, tw in ((.52, .52, .49, 1, 1.0), (.45, .80, .37, 1, 1.1), (.37, .56, .26, 1, 1.2), (.31, .84, .175, 1, 1.0), (.27, .34, .125, 1, 1.15)): cx, cy = X(s * u1), Y(v1); rr = 118 if u1 > .5 else 98; P = [(X(s * .02), Y(v0)), (X(s * u1 * .42), Y(v0 - .045)), (X(s * u1 * .78), Y(v1 + .050))] + spiral(cx, cy, rr, rad(90), -tw if s > 0 else tw, 1) ; B.append(R.strap(P, (40, 11), .80, (.55, .30, .14)))
    for k, b in enumerate(B):
        for i in range(42, len(b) - 12, 13):
            x, y = b[i]; dx, dy = b[i + 4] - b[i - 4]; L = math.hypot(dx, dy) + 1e-6; sd = 1 if (i // 13) % 2 else -1; nx, ny = -dy / L * sd, dx / L * sd; far = 4 + 29 * (1 - i / len(b)) + 11; g = 78; lx, ly = x + nx * far, y + ny * far; tx, ty = lx + (nx * .8 + dx / L * .6) * g, ly + (ny * .8 + dy / L * .6) * g; px, py = -(ty - ly), tx - lx; pl = math.hypot(px, py); px, py = px / pl * 27, py / pl * 27; mx, my = (lx + tx) / 2, (ly + ty) / 2
            R.put(R.mask(lambda d: d.polygon([(lx, ly), (mx + px, my + py), (tx, ty), (mx - px, my - py)], fill=255)), .70, (TEAL, GOLD, (.34, .46, .16))[(i // 13 + k) % 3], 7)
    # the eagle
    ex, ey = X(0), Y(.150)
    for s in (-1, 1):
        for i in range(6): a = rad(200 - i * 17 if s < 0 else -20 + i * 17); R.strap([(ex + s * 40, ey + 8), (ex + 190 * math.cos(a) * .9, ey + 30 + 110 * math.sin(a) * .2 + i * 3), (ex + (300 - i * 26) * math.cos(a) * (1 if s > 0 else 1), ey + 70 - 250 * (1 - i / 6) * .55 + i * 24)], (24, 11), .84 - i * .02, GOLD if i % 2 == 0 else RED)
    R.put(R.mask(lambda d: d.polygon([(ex, ey - 92), (ex + 62, ey - 10), (ex + 50, ey + 100), (ex + 70, ey + 190), (ex, ey + 168), (ex - 70, ey + 190), (ex - 50, ey + 100), (ex - 62, ey - 10)], fill=255)), .92, GOLD, 22); R.put(R.mask(lambda d: d.ellipse((ex - 46, ey - 142, ex + 46, ey - 50), fill=255)), .96, GOLD, 16); R.put(R.mask(lambda d: d.polygon([(ex + 34, ey - 112), (ex + 104, ey - 84), (ex + 78, ey - 54), (ex + 30, ey - 72)], fill=255)), .94, RED, 8); R.put(R.mask(lambda d: d.ellipse((ex + 2, ey - 112, ex + 26, ey - 88), fill=255)), .5, (.06, .03, .02), 3)
    # stags
    for s in (-1, 1):
        for u, v, k in ((.40, .665, 1.0), (.80, .600, .80)):
            x, y = X(s * u), Y(v); f = lambda P: [(x + s * a * k, y + b * k) for a, b in P]; R.put(R.mask(lambda d: d.polygon(f([(-150, -30), (-96, -62), (40, -56), (74, -96), (96, -170), (150, -176), (128, -120), (112, -20), (92, 34), (-20, 30), (-96, 40), (-156, 14)]), fill=255)), .82, CREAM if k == 1 else GOLD, 18)
            for a, b, c in ((-132, -150, 20), (-104, -84, 10), (66, 48, 14), (92, 112, 6)): R.strap(f([(a, 10), (b, 70), (b + c, 128)]), (17 * k, 9 * k), .76, CREAM if k == 1 else GOLD)
            R.put(R.mask(lambda d: d.polygon(f([(96, -168), (120, -222), (168, -216), (226, -176), (214, -156), (146, -160)]), fill=255)), .86, CREAM if k == 1 else GOLD, 10)
            for a, b in ((-14, -70), (12, -96), (44, -84)): R.strap(f([(128, -214), (128 + a * .6, -262), (128 + a - 16, -214 + b)]), (9 * k, 5 * k), .80, RUST)
            R.put(R.mask(lambda d: d.ellipse((x + s * 152 * k - 8, y - 200 * k - 8, x + s * 152 * k + 8, y - 200 * k + 8), fill=255)), .4, (.05, .03, .02), 3)
    m = np.zeros((h, w), 'f4'); rgb(carve(soft(R.H, 2.0), R.P, grain('dark_planks', w, h, 2, 2), base=(.34, .185, .095), depth=34)).save(f'{G}/vik_tree.jpg', quality=94)


def cloth(w, h, base): a = grain('hessian_230', w, h, max(1, w // 700), max(1, h // 700)); return np.array(base)[None, None] * (.55 + .45 * a) * (.88 + .24 * cloudy(w, h, (700, 260, 90), 7)[..., None])


def hanging(name, seed):
    """Needlework on linen: ships on a stitched sea, or a feast, between two borders. 2.4 m by .8 m."""
    w, h = 3072, 1024; im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); r = random.Random(seed); K = {k: tuple(int(v * 255) for v in c) + (255,) for k, c in dict(r=(.60, .15, .09), b=(.12, .22, .36), g=(.20, .34, .20), o=(.78, .50, .14), k=(.13, .08, .06), c=(.86, .78, .60), t=(.20, .42, .42)).items()}
    def poly(P, c, lw=7): d.polygon(P, fill=K[c]); d.line(P + [P[0], P[1]], fill=K['k'], width=lw, joint='curve')
    def line(P, c, lw): d.line(P, fill=K[c], width=lw, joint='curve'); [d.ellipse((x - lw / 2, y - lw / 2, x + lw / 2, y + lw / 2), fill=K[c]) for x, y in (P[0], P[-1])]
    for y0, y1 in ((26, 150), (h - 150, h - 26)):
        d.rectangle((26, y0, w - 26, y1), fill=K['r'] if y0 < 99 else K['b']); d.line((26, y0, w - 26, y0), fill=K['o'], width=10); d.line((26, y1, w - 26, y1), fill=K['o'], width=10); n = 24
        for i in range(n): x = 26 + (w - 52) * (i + .5) / n; c = ('o', 'c', 't')[i % 3]; ym = (y0 + y1) / 2; d.polygon([(x, y0 + 20), (x + 42, ym), (x, y1 - 20), (x - 42, ym)], fill=K[c], outline=K['k']); d.ellipse((x - 13, ym - 13, x + 13, ym + 13), fill=K['k'])
    def man(x, y, s, c, arm=0, shield=None, flip=1):
        f = lambda P: [(x + flip * a * s, y + b * s) for a, b in P]; line(f([(-10, 0), (-16, 58)]), 'b' if c != 'b' else 'g', int(17 * s)); line(f([(12, 0), (20, 58)]), 'b' if c != 'b' else 'g', int(17 * s)); poly(f([(-24, -74), (24, -74), (34, 12), (-34, 12)]), c, int(6 * s)); d.ellipse((x - 19 * s, y - 116 * s, x + 19 * s, y - 76 * s), fill=K['c'], outline=K['k'], width=int(5 * s)); poly(f([(-21, -98), (0, -134), (21, -98)]), 'o', int(5 * s)); line(f([(8, -84), (16, -66), (4, -60)]), 'o', int(9 * s))
        if arm: line(f([(20, -62), (44, -78 - 20 * arm), (52, -110 - 24 * arm)]), c, int(13 * s)); line(f([(52, -116 - 24 * arm), (78, -142 - 24 * arm), (66, -120 - 24 * arm)]), 'o', int(12 * s))
        if shield: q = 27 * s; cx, cy = x - flip * 16 * s, y - 32 * s; d.ellipse((cx - q, cy - q, cx + q, cy + q), fill=K[shield], outline=K['k'], width=int(6 * s)); d.pieslice((cx - q * .86, cy - q * .86, cx + q * .86, cy + q * .86), 0, 90, fill=K['c']); d.pieslice((cx - q * .86, cy - q * .86, cx + q * .86, cy + q * .86), 180, 270, fill=K['c']); d.ellipse((cx - q * .26, cy - q * .26, cx + q * .26, cy + q * .26), fill=K['o'], outline=K['k'], width=3)
    if name == 'ships':
        for j in range(6):
            P = [(40 + i * 12, 745 + j * 22 + 13 * math.sin(i * .36 + j * 1.9)) for i in range(int((w - 80) / 12))]; d.line(P, fill=K['t' if j % 2 else 'b'], width=9, joint='curve')
        for x0, s, c in ((560, 1.0, 'r'), (1560, 1.12, 'g'), (2560, .96, 'b')):
            f = lambda P: [(x0 + a * s, 700 + b * s) for a, b in P]; hull = f([(-350, -60), (-400, -190), (-360, -236), (-330, -226), (-352, -186), (-290, -84), (0, -42), (290, -84), (362, -206), (338, -262), (372, -300), (436, -290), (452, -256), (402, -250), (392, -190), (340, -30), (220, 52), (0, 76), (-220, 52)]); line(f([(0, -40), (0, -440)]), 'k', int(15 * s)); sail = f([(-190, -430), (190, -430), (214, -150), (0, -120), (-214, -150)]); poly(sail, 'c', 8)
            for i in range(5): a = -190 + i * 76; d.polygon(f([(a, -426), (a + 38, -426), (a * 1.13 + 42, -142 + abs(a + 20) * -.05), (a * 1.13, -142 + abs(a) * -.05)]), fill=K[c])
            d.line(sail + [sail[0]], fill=K['k'], width=8, joint='curve'); line(f([(-214, -434), (214, -434)]), 'k', int(13 * s)); poly(hull, 'o', 9); d.line(f([(-300, -48), (0, -2), (300, -48)]), fill=K['k'], width=6); d.line(f([(-262, 0), (0, 38), (262, 0)]), fill=K['k'], width=6)
            for i in range(7): a = -222 + i * 74; y = -44 + 40 * (1 - (a / 300) ** 2); cx, cy = x0 + a * s, 700 + (y - 22) * s; q = 33 * s; d.ellipse((cx - q, cy - q, cx + q, cy + q), fill=K[('r', 'c', 'b', 'o')[i % 4]], outline=K['k'], width=7); d.ellipse((cx - 9, cy - 9, cx + 9, cy + 9), fill=K['k'])
        for x, y in ((1040, 300), (1110, 340), (2060, 280), (2120, 330), (240, 310)): line([(x - 38, y - 16), (x, y), (x + 38, y - 16)], 'k', 9)
    else:
        d.rectangle((60, 800, w - 60, 838), fill=K['g']); poly([(420, 560), (2650, 560), (2650, 604), (420, 604)], 'o', 8); [line([(x, 606), (x, 800)], 'k', 20) for x in (520, 1060, 1590, 2120, 2560)]
        for i, x in enumerate(range(560, 2600, 226)): man(x, 548, 1.30, ('r', 'b', 'g', 't')[i % 4], arm=(1, 0, 1.2, .6)[i % 4], flip=-1 if i % 3 == 0 else 1)
        d.rectangle((424, 556, 2646, 604), fill=K['o'], outline=K['k'], width=8)
        for i, x in enumerate(range(520, 2600, 148)):
            if i % 3 == 0: d.ellipse((x - 46, 524, x + 46, 560), fill=K['c'], outline=K['k'], width=6)
            elif i % 3 == 1: d.pieslice((x - 52, 500, x + 52, 604), 180, 360, fill=K['r'], outline=K['k'], width=6)
            else: line([(x, 552), (x, 520)], 'k', 10); d.ellipse((x - 20, 494, x + 20, 532), fill=K['t'], outline=K['k'], width=5)
        for x, fl, c in ((240, 1, 'r'), (2840, -1, 'b')): man(x, 738, 1.42, c, shield='o', flip=fl); line([(x + fl * 66, 800), (x + fl * 66, 420)], 'k', 12); poly([(x + fl * 66 - 15, 424), (x + fl * 66, 360), (x + fl * 66 + 15, 424)], 't', 5)
    # stitches: break the colour up along a fine slant
    a = np.asarray(im, 'f4') / 255; al = a[..., 3:] * (.93); yy, xx = np.mgrid[0:h, 0:w]; st = .82 + .18 * np.sin((xx * .55 + yy * 1.0) * .62); base = cloth(w, h, (.80, .70, .52)); out = base * (1 - al) + a[..., :3] * st[..., None] * (.78 + .22 * grain('hessian_230', w, h, 4, 2)) * al; rgb(np.clip(out, 0, 1)).save(f'{G}/vik_{name}.jpg', quality=93)


def ships(): hanging('ships', 3)
def feast(): hanging('feast', 9)


def sail():
    """A striped sail with a raven on it. 2.6 m by 2.2 m."""
    w, h = 2048, 1740; a = cloth(w, h, (.84, .77, .62)); n = 9; x = np.arange(w)[None].repeat(h, 0); k = (x * n // w) % 2 == 0; a[k] = cloth(w, h, (.56, .085, .050))[k]; seam = np.abs((x * n / w) % 1 - .5) > .488; a *= np.where(seam, .72, 1)[..., None]; m = Image.new('L', (w * 2, h * 2), 0); d = ImageDraw.Draw(m); cx, cy, s = w, h * .98, 4.9
    f = lambda P: [(cx + px * s, cy + py * s) for px, py in P]; d.polygon(f([(-10, -128), (16, -150), (52, -146), (78, -128), (132, -112), (80, -102), (62, -84), (58, -40), (40, 30), (8, 88), (-10, 150), (-44, 152), (-46, 96), (-44, 30), (-34, -40), (-26, -96)]), fill=255)
    for i in range(7): t = i / 6; d.polygon(f([(-20, -60 + 46 * t), (-120 - 70 * (1 - t), -150 + 120 * t), (-262 + 88 * t, -168 + 190 * t), (-190 + 76 * t, -96 + 170 * t), (-26, -14 + 40 * t)]), fill=255); d.polygon(f([(36, -56 + 46 * t), (130 + 70 * (1 - t), -140 + 120 * t), (272 - 88 * t, -152 + 190 * t), (200 - 76 * t, -84 + 170 * t), (34, -8 + 40 * t)]), fill=255)
    d.ellipse([*f([(34, -132)])[0], *f([(50, -116)])[0]], fill=0); m = np.asarray(m.resize((w, h), Image.LANCZOS), 'f4')[..., None] / 255; a = a * (1 - m) + np.array((.050, .040, .042)) * (.7 + .5 * grain('hessian_230', w, h, 3, 2)) * m; rgb(np.clip(a, 0, 1)).save(f'{G}/vik_sail.jpg', quality=93)


def ice():
    """Old blue ice, with cracks and bubbles a long way in. Repeats both ways, 2.4 m."""
    n = 2048; z = cloudy(n, n, (1024, 512, 256, 128, 64), 3, True); z2 = cloudy(n, n, (512, 256, 128, 64, 32), 21, True); z = (z - z.min()) / (z.max() - z.min()); lo, hi = np.array((.055, .250, .375)), np.array((.52, .82, .90)); a = lo + (hi - lo) * (z ** 1.25)[..., None]; r = np.random.default_rng(6); im = Image.new('L', (n, n), 0); d = ImageDraw.Draw(im)
    def crack(x, y, a_, L, w_):
        for _ in range(int(L / 22)):
            a_ += r.normal() * .22; nx, ny = x + 22 * math.cos(a_), y + 22 * math.sin(a_)
            for ox in (-n, 0, n):
                for oy in (-n, 0, n): d.line((x + ox, y + oy, nx + ox, ny + oy), fill=int(120 + 110 * r.random()), width=max(1, int(w_)))
            x, y = nx, ny; w_ *= .985
            if r.random() < .05 and w_ > 1.5: crack(x, y, a_ + r.choice((-1, 1)) * r.uniform(.5, 1.1), L * .35, w_ * .6)
    for _ in range(15): crack(r.uniform(0, n), r.uniform(0, n), r.uniform(0, 6.28), r.uniform(500, 1500), r.uniform(2, 5))
    c = np.asarray(im, 'f4') / 255; p = np.pad(c, 60, 'wrap'); glow = soft(p, 16)[60:-60, 60:-60]; a = a + (c * .40 + glow * .75)[..., None] * np.array((.62, .90, 1)); b = np.zeros((n, n), 'f4'); k = 2600; b[r.integers(0, n, k), r.integers(0, n, k)] = r.random(k); b = soft(np.pad(b, 20, 'wrap'), 2.0)[20:-20, 20:-20] * 9; a = a * (.84 + .32 * z2[..., None]) + b[..., None] * np.array((.7, .95, 1)); rgb(np.clip(a, 0, 1)).save(f'{G}/vik_ice.jpg', quality=93)


def fur():
    """A thick white fleece. Repeats, 1 m."""
    n = 1024; r = np.random.default_rng(3); h = np.zeros((n, n), 'f4'); im = Image.new('L', (n, n), 90); d = ImageDraw.Draw(im); z = cloudy(n, n, (256, 128, 64), 5, True)
    for _ in range(26000):
        x, y = r.integers(0, n, 2); a = z[y, x] * 14 + r.normal() * .35; L = r.uniform(14, 34)
        for ox in (-n, 0, n):
            for oy in (-n, 0, n):
                if -40 < x + ox < n + 40 and -40 < y + oy < n + 40: d.line((x + ox, y + oy, x + ox + L * math.cos(a), y + oy + L * math.sin(a)), fill=int(r.uniform(60, 250)), width=2)
    a = np.asarray(im, 'f4')[..., None] / 255; rgb(np.clip(np.array((.50, .43, .35)) + (np.array((.96, .93, .87)) - np.array((.50, .43, .35))) * a, 0, 1)).save(f'{G}/vik_fur.jpg', quality=92)


def shields():
    """Eight painted round shields in one picture, four across and two down. Each is boards, painted, with a rawhide rim."""
    q = 768; out = Image.new('RGB', (q * 4, q * 2)); wood = grain('dark_planks', q, q); c = dict(r=RED, g=(.80, .54, .15), t=TEAL, c=CREAM, b=BLUE, k=(.09, .07, .06)); yy, xx = (np.mgrid[0:q, 0:q] + .5) / q * 2 - 1; r = np.hypot(xx, yy); a = np.arctan2(yy, xx) % (2 * math.pi); D = [('r', 'c', (a // (math.pi / 2)) % 2), ('b', 'g', (a // (math.pi / 4)) % 2), ('t', 'c', ((a + r * 2.4) // (math.pi / 3)) % 2), ('k', 'r', np.abs(xx) < .30), ('g', 'r', ((a - r * 2.0) // (math.pi / 2)) % 2), ('c', 'b', (np.abs(xx) < .17) | (np.abs(yy) < .17)), ('r', 'k', (a // (math.pi / 3)) % 2), ('c', 't', (r * 4.2 // 1) % 2)]
    for i, (p, s, m) in enumerate(D):
        m = np.asarray(m).astype('f4')[..., None]; col = np.array(c[p]) * (1 - m) + np.array(c[s]) * m; e = np.abs(soft(m[..., 0], 3) - m[..., 0]) * 1.5; f = (xx * 3.5 + 20) % 1; seam = np.where(np.minimum(f, 1 - f) < .018, .45, 1); w = soft(np.random.default_rng(i).random((q, q)).astype('f4'), 3); chip = (w > .56) & (w < .58); h = col * (.50 + .50 * wood) * seam[..., None] * (1 - .6 * e[..., None]); h = np.where(chip[..., None], np.array((.34, .20, .11)) * wood, h); h *= (1 - .32 * np.clip((r - .55) / .45, 0, 1) ** 2)[..., None]; rim = r > .93; h = np.where(rim[..., None], np.array((.42, .28, .16)) * (.8 + .2 * np.sin(a * 60))[..., None], h); out.paste(rgb(np.clip(h, 0, 1)), ((i % 4) * q, (i // 4) * q))
    out.save(f'{G}/vik_shields.jpg', quality=93)


def make():
    for n, f in (('knot', knot), ('tree', tree), ('ships', ships), ('feast', feast), ('sail', sail), ('ice', ice), ('fur', fur), ('shields', shields)):
        if not os.path.exists(f'{G}/vik_{n}.jpg'): f()


if __name__ == '__main__':
    for n in sys.argv[1:]: globals()[n]()
    make()
