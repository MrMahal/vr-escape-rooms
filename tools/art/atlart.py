"""Pictures for the Lost City of Atlantis: mosaics, sea views and a city of windows. Everything goes to gen/atl_*."""
import math, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from samart import cloudy
A = os.environ['ASSETS']; G = f'{A}/gen'; T = f'{A}/tex'; rad = math.radians
NAVY, SEA, AQUA, SKY, GOLD, AMBER, CREAM, CORAL, PINK, GREEN, WHITE = (10, 32, 62), (16, 72, 112), (70, 178, 184), (128, 208, 222), (236, 186, 78), (200, 136, 44), (240, 226, 190), (232, 112, 84), (240, 158, 150), (54, 140, 110), (250, 248, 240)
C = lambda c: tuple(int(max(0, min(255, v))) for v in c)
def mix(a, b, t): return C([p + (q - p) * t for p, q in zip(a, b)])
def save(a, n, q=93): (a if isinstance(a, Image.Image) else Image.fromarray((np.clip(a, 0, 1) * 255).astype('uint8'))).save(f'{G}/atl_{n}', quality=q)
def spline(P, n=10, closed=True):
    P = [np.array(p, 'f8') for p in P]; out = []; N = len(P)
    for i in range(N if closed else N - 1):
        a, b, c, d = (P[(i + k) % N] if closed else P[max(0, min(N - 1, i + k))] for k in (-1, 0, 1, 2))
        for t in np.linspace(0, 1, n, endpoint=False): out.append(tuple(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)))
    return out
def put(P, x, y, s, rot=0, flip=False): c, k = math.cos(rot), math.sin(rot); return [(x + s * ((-p if flip else p) * c - q * k), y + s * ((-p if flip else p) * k + q * c)) for p, q in P]


def tesserae(im, s, seed=1, grout=(.020, .065, .10), jit=.10, shine=.10):
    """Turn a flat picture into little square stones about s pixels across."""
    im = im.convert('RGB'); w, h = im.size; nx, ny = round(w / s), round(h / s); R = np.random.RandomState(seed); a = np.asarray(im.resize((nx, ny), Image.BOX), 'f4') / 255; a = np.clip(a * (1 + R.uniform(-jit, jit, (ny, nx, 1))) + R.uniform(-.018, .018, (ny, nx, 3)), 0, 1)
    k = 1; X = (np.arange(w) + .5) / w * nx; Y = (np.arange(h) + .5) / h * ny; ix, iy = X.astype(int), Y.astype(int); fx, fy = X - ix, Y - iy; gap = R.uniform(.045, .11, (4, ny, nx)).astype('f4'); big = a[iy][:, ix]; e = np.minimum(np.minimum(fx[None] - gap[0][iy][:, ix], 1 - fx[None] - gap[1][iy][:, ix]), np.minimum(fy[:, None] - gap[2][iy][:, ix], 1 - fy[:, None] - gap[3][iy][:, ix])); m = np.clip(e * s / 1.6 + .5, 0, 1)[..., None]; lit = (1 + shine * (1 - 2 * fy))[:, None, None] * np.ones((1, w, 1), 'f4'); return np.clip(big * lit * m + np.array(grout, 'f4') * (1 - m), 0, 1)

DOLPH = spline([(-1.0, .10), (-.86, -.02), (-.50, -.26), (-.10, -.36), (-.02, -.62), (.14, -.38), (.50, -.26), (.70, -.12), (.98, -.02), (.96, .05), (.66, .06), (.34, .10), (.28, .34), (.12, .12), (-.30, .06), (-.66, .10), (-.84, .22), (-.98, .48), (-1.06, .36), (-1.24, .26), (-1.10, .18)], 6)
FISH = spline([(1, 0), (.55, -.34), (.0, -.36), (-.45, -.10), (-.95, -.42), (-.80, 0), (-.95, .42), (-.45, .10), (.0, .36), (.55, .34)], 6)
def dolphin(d, x, y, s, rot=0, flip=False, c=SEA, belly=SKY, edge=NAVY):
    P = put(DOLPH, x, y, s, rot, flip); d.polygon(P, fill=c); B = put(spline([(.86, .03), (.40, .02), (-.10, -.06), (-.60, .02), (-.30, .055), (.34, .09), (.66, .05)], 5), x, y, s, rot, flip); d.polygon(B, fill=belly); e = put([(.62, -.10)], x, y, s, rot, flip)[0]; d.ellipse([e[0] - s * .035, e[1] - s * .035, e[0] + s * .035, e[1] + s * .035], fill=WHITE); d.line(P + P[:1], fill=edge, width=max(2, int(s * .035)))
def fish(d, x, y, s, rot=0, flip=False, c=CORAL, stripe=CREAM, edge=NAVY):
    P = put(FISH, x, y, s, rot, flip); d.polygon(P, fill=c)
    for k in (-.05, .30): d.line(put([(k, -.27), (k + .05, 0), (k, .27)], x, y, s, rot, flip), fill=stripe, width=max(2, int(s * .09)))
    e = put([(.66, -.08)], x, y, s, rot, flip)[0]; d.ellipse([e[0] - s * .07, e[1] - s * .07, e[0] + s * .07, e[1] + s * .07], fill=WHITE); d.line(P + P[:1], fill=edge, width=max(2, int(s * .05)))
def star(d, x, y, r, c=GOLD, n=5, k=.42, a0=-math.pi / 2, edge=None):
    P = [(x + (r if i % 2 == 0 else r * k) * math.cos(a0 + i * math.pi / n), y + (r if i % 2 == 0 else r * k) * math.sin(a0 + i * math.pi / n)) for i in range(2 * n)]; d.polygon(P, fill=c); d.line(P + P[:1], fill=edge, width=max(2, int(r * .06))) if edge else None
def shell(d, x, y, r, c=PINK, edge=CORAL, up=True):
    s = 1 if up else -1; d.pieslice([x - r, y - r, x + r, y + r], 205 if up else 25, 335 if up else 155, fill=c); P = [(x, y + s * r * .55)] + [(x + r * (1 + .06 * math.cos(k * 9)) * math.sin(rad(a)), y + s * r * .55 - s * 1.42 * r * (1 + .05 * math.cos(k * 9)) * math.cos(rad(a))) for k, a in enumerate(np.linspace(-52, 52, 28))]; d.polygon(P, fill=c)
    for a in np.linspace(-44, 44, 7): d.line([(x, y + s * r * .5), (x + r * .98 * math.sin(rad(a)), y + s * r * .55 - s * 1.36 * r * math.cos(rad(a)))], fill=edge, width=max(2, int(r * .05)))
    d.line(P + P[:1], fill=edge, width=max(2, int(r * .07)))
def waves(d, x0, x1, y, p, h, c, w, n=None, up=1):
    """A running wave border. It repeats every p pixels."""
    n = n or round((x1 - x0) / p); p = (x1 - x0) / n
    for i in range(n): X = x0 + i * p; d.line([(X + p * u, y - up * h * v) for u, v in spline([(0, 0), (.30, .10), (.46, .55), (.70, .92), (.96, .74), (.94, .36), (.72, .30), (.68, .50)], 7, False)], fill=c, width=w, joint='curve'); d.line([(X, y), (X + p, y)], fill=c, width=w)
def weed(d, x, y, h, c, seed=0, w=8): R = random.Random(seed); P = spline([(x + math.sin(i * 1.3 + seed) * h * .09, y - h * i / 6) for i in range(7)], 5, False); d.line(P, fill=c, width=w, joint='curve'); [d.ellipse([q[0] + k * w * .5 - w * 1.2, q[1] - w * .7, q[0] + k * w * .5 + w * 1.2, q[1] + w * .7], fill=c) for i, q in enumerate(P[4::4]) for k in (-2.0, 2.0)]


def vault():
    """The ceiling, 7 m along by 7.3 m round: gold stars on midnight blue, a great sun star, and the sea along both sides."""
    w = h = 4096; im = Image.new('RGB', (w, h)); a = np.zeros((h, w, 3), 'f4'); y = np.abs(np.linspace(-1, 1, h))[:, None]; t = np.clip((y - .10) / .80, 0, 1); a[:] = (np.array((9, 24, 66))[None, None] * (1 - t[..., None]) + np.array((18, 104, 140))[None, None] * t[..., None]); im = Image.fromarray(a.astype('uint8')); d = ImageDraw.Draw(im); R = random.Random(4); P = []
    for _ in range(4000):
        x, q = R.uniform(0, w), R.gauss(0, .26) * h / 2 + h / 2
        if abs(q - h / 2) < h * .31 and math.hypot(x - w / 2, q - h / 2) > 760 and all(math.hypot(x - u, q - v) > 150 for u, v, _ in P): P.append((x, q, R.choice((30, 38, 56, 74))))
    for x, q, r in P: star(d, x, q, r, R.choice((GOLD, GOLD, CREAM)), 5 if r < 60 else 8, .42 if r < 60 else .45)
    c = w / 2
    for r, col in ((720, GOLD), (690, NAVY), (640, GOLD), (620, (20, 90, 128))): d.ellipse([c - r, c - r, c + r, c + r], fill=col)
    for i in range(16): u = i * math.pi / 8; fish(d, c + 505 * math.cos(u), c + 505 * math.sin(u), 92, u + math.pi / 2, False, (CORAL, AQUA, GOLD, PINK)[i % 4])
    star(d, c, c, 380, AMBER, 16, .62); star(d, c, c, 350, GOLD, 16, .60, -math.pi / 2 + math.pi / 16); star(d, c, c, 240, CREAM, 8, .5); d.ellipse([c - 92, c - 92, c + 92, c + 92], fill=CORAL); d.ellipse([c - 56, c - 56, c + 56, c + 56], fill=GOLD)
    for s in (0, 1):
        Y = lambda v: v if not s else h - v
        for i in range(8): X = (i + .5) * w / 8; (dolphin(d, X, Y(560 + 50 * (i % 2)), 200, (.10 if i % 2 else -.10) + (math.pi if not s else 0), bool(i % 2) != (not s), SEA, SKY, CREAM) if i % 4 < 2 else fish(d, X, Y(540 + 60 * (i % 2)), 150, math.pi if not s else 0, False, (CORAL, GOLD)[i % 2]))
        for k, (v, c1) in enumerate(((330, AQUA), (270, SKY))): waves(d, 0, w, Y(v), w / 24, 92, c1, 17, 24, up=1 if s else -1)
        for v0, v1, col in ((0, 150, NAVY), (150, 176, GOLD), (0, 26, GOLD)): d.rectangle([0, min(Y(v0), Y(v1)), w, max(Y(v0), Y(v1))], fill=col)
        for i in range(32): X = (i + .5) * w / 32; (shell(d, X, Y(90), 44, CREAM, AMBER, bool(s)) if i % 2 else star(d, X, Y(88), 44, AQUA, 5, .45))
    save(tesserae(im, 17, 3), 'vault.jpg')


def band():
    """A strip of leaping dolphins that repeats, 2.4 m by .30 m."""
    w, h = 4096, 512; im = Image.new('RGB', (w, h), (18, 84, 122)); d = ImageDraw.Draw(im)
    for i in range(8): X = (i + .5) * w / 8; dolphin(d, X, 236, 168, -.12, False, NAVY, SKY, CREAM) if i % 2 else fish(d, X + 12, 232, 104, 0, False, (CORAL, GOLD)[i // 2 % 2])
    for i in range(16): X = i * w / 16; weed(d, X, 404, 120 + 30 * (i % 3), GREEN, i, 9)
    waves(d, 0, w, 432, w / 32, 54, AQUA, 12, 32)
    for y0, y1, c in ((0, 40, GOLD), (40, 62, NAVY), (450, 472, NAVY), (472, 512, GOLD)): d.rectangle([0, y0, w, y1], fill=c)
    save(tesserae(im, 12.8, 5), 'band.jpg')


def medallion(im, x, y, r, seed=0):
    d = ImageDraw.Draw(im); Z = lambda k, c: d.ellipse([x - r * k, y - r * k, x + r * k, y + r * k], fill=c); Z(1, GOLD); Z(.965, NAVY); n = max(20, round(r / 16)); w = max(6, int(r * .016))
    for i in range(n):
        a = 2 * math.pi * i / n; p = 2 * math.pi / n; Q = [(x + r * (.865 + .070 * v) * math.cos(a + p * u), y + r * (.865 + .070 * v) * math.sin(a + p * u)) for u, v in spline([(0, 0), (.30, .10), (.46, .55), (.70, .92), (.96, .74), (.94, .36), (.72, .30)], 6, False)]; d.line(Q, fill=AQUA, width=w, joint='curve')
    Z(.845, GOLD); Z(.825, (22, 96, 128)); return d


def floor(name, W, H, hole=None, star_r=None, octo=False, px=560):
    """A whole marble floor W by H metres. hole = (x, y, r) where a pool stands; stones of pale marble with blue and gold let in."""
    w, h = min(4096, round(W * px)), 0; px = w / W; h = round(H * px); m = Image.open(f'{T}/genmarble_diff.jpg').convert('RGB'); k = round(2.4 * px); m = m.resize((k, k), Image.LANCZOS); base = Image.new('RGB', (w, h)); [base.paste(m, (i, j)) for i in range(0, w, k) for j in range(0, h, k)]; a = np.asarray(base, 'f4') / 255; a = a / a.mean((0, 1)); R = np.random.RandomState(len(name)); s = .50 * px; nx, ny = round(w / s), round(h / s); iy, ix = (np.arange(h) * ny // h), (np.arange(w) * nx // w); chk = ((ix[None] + iy[:, None]) % 2)[..., None]; tone = R.uniform(.94, 1.05, (ny, nx))[iy][:, ix][..., None]; col = np.where(chk, np.array((.66, .76, .76)), np.array((.83, .83, .80))); a = np.clip(a * col * tone, 0, 1); gx = np.abs(((np.arange(w) * nx / w + .5) % 1) - .5) * s; gy = np.abs(((np.arange(h) * ny / h + .5) % 1) - .5) * s; g = np.clip(np.minimum(gx[None], gy[:, None]) / 1.5, 0, 1)[..., None]; a = a * (.45 + .55 * g)
    for i in range(nx + 1):       # little blue lozenges where four stones meet
        for j in range(ny + 1): X, Y = i * w / nx, j * h / ny; r = .050 * px; x0, x1, y0, y1 = (int(max(0, X - r)), int(min(w, X + r)), int(max(0, Y - r)), int(min(h, Y + r))); yy, xx = np.mgrid[y0:y1, x0:x1]; q = (np.abs(xx - X) + np.abs(yy - Y)); a[y0:y1, x0:x1] = np.where((q < r)[..., None], np.where((q < r * .82)[..., None], np.array((.07, .22, .33)), np.array((.86, .66, .26))), a[y0:y1, x0:x1])
    base = Image.fromarray((a * 255).astype('uint8')); mos = Image.new('RGB', (w, h), (22, 96, 128)); mask = Image.new('L', (w, h), 0); dm = ImageDraw.Draw(mask)
    if hole:
        x, y, r = hole[0] * px, hole[1] * px, hole[2] * px; d = medallion(mos, x, y, r, 1); dm.ellipse([x - r, y - r, x + r, y + r], fill=255); n = hole[3] if len(hole) > 3 else 12
        for i in range(n): u = 2 * math.pi * i / n; q = r * .69; (dolphin(d, x + q * math.cos(u), y + q * math.sin(u), r * .135, u + math.pi / 2, False, NAVY, SKY, CREAM) if i % 2 else fish(d, x + q * math.cos(u), y + q * math.sin(u), r * .085, u + math.pi / 2, False, (CORAL, GOLD, PINK)[i // 2 % 3]))
    if not octo:
        b = round(.34 * px); d = ImageDraw.Draw(mos); S = Image.new('RGB', (w, b), (22, 96, 128)); e = ImageDraw.Draw(S); t = round(.045 * px); waves(e, 0, w, b - t * 1.9, .26 * px, b * .46, AQUA, max(5, int(.020 * px)))
        e.rectangle([0, 0, w, t], fill=GOLD); e.rectangle([0, b - t, w, b], fill=GOLD); [mos.paste(q, p) for q, p in ((S.transpose(Image.ROTATE_180), (0, 0)), (S, (0, h - b)))]; V = S.resize((w, b)).rotate(90, expand=True).resize((b, w)).crop((0, 0, b, h)) if w >= h else S.rotate(90, expand=True).resize((b, h)); mos.paste(V, (w - b, 0)); mos.paste(V.transpose(Image.ROTATE_180), (0, 0)); inner = (b, b, w - b, h - b); M2 = Image.new('L', (w, h), 255); ImageDraw.Draw(M2).rectangle(inner, fill=0); mask = Image.fromarray(np.maximum(np.asarray(mask), np.asarray(M2)))
        for X in (0, w - b):
            for Y in (0, h - b): d.rectangle([X, Y, X + b, Y + b], fill=NAVY); d.rectangle([X, Y, X + b, Y + b], outline=GOLD, width=t); star(d, X + b / 2, Y + b / 2, b * .32, GOLD, 8, .5)
    t = tesserae(mos, .0185 * px, 7, grout=(.10, .14, .16)); k = np.asarray(mask, 'f4')[..., None] / 255; save(np.asarray(base, 'f4') / 255 * (1 - k) + t * k, f'floor_{name}.jpg')


def shellrib():
    """One rib of the great shell door: pearly pink, with rings of growth. Across is the width, up is the length."""
    w, h = 512, 2048; x = np.linspace(-1, 1, w)[None]; y = np.linspace(0, 1, h)[:, None]; r = .5 + .5 * np.sin((y * 46 + .9 * x * x) * 2 * math.pi / 2.0 + 2 * np.sin(y * 9)); big = .5 + .5 * np.sin((y * 7 + .25 * x * x) * 2 * math.pi); P = np.array((.99, .90, .84)); Q = np.array((.93, .55, .48)); D = np.array((.70, .30, .36)); t = np.clip(.15 + .62 * y + .22 * big - .10, 0, 1)[..., None]; a = P * (1 - t) + Q * t; a = a * (1 - .30 * (big[..., None] ** 6)) + D * .30 * (big[..., None] ** 6); a = a * (.90 + .10 * r[..., None]) * (1 - .30 * np.abs(x[..., None]) ** 5); save(a, 'rib.jpg')


def water():
    """Looking down into the moon pool: bright water with light dancing in it."""
    n = 1024; y, x = np.mgrid[0:n, 0:n] / n; R = np.random.RandomState(8); k = 90; P = R.rand(k, 2); d1 = np.full((n, n), 9.); d2 = d1.copy()
    for p in P:
        dx = np.abs(x - p[0]); dy = np.abs(y - p[1]); q = np.hypot(np.minimum(dx, 1 - dx) + .012 * np.sin(y * 40), np.minimum(dy, 1 - dy) + .012 * np.sin(x * 34)); m = q < d1; d2 = np.where(m, d1, np.minimum(d2, q)); d1 = np.where(m, q, d1)
    e = np.exp(-((d2 - d1) * 34) ** 1.1); r = np.hypot(x - .5, y - .5) * 2; a = np.array((.10, .62, .70)) * (1 - .55 * np.clip(r, 0, 1)[..., None] ** 2) + np.array((.02, .16, .26)) * .4; a = a + e[..., None] * np.array((.55, .95, .90)) * .62; save(a, 'water.jpg')


def panorama(name, top, mid, low, rays, seed, ridge, w=4096, h=1536, glow=None):
    """The open sea all the way round: bright above, dim below, with shafts of light and far-off shapes. It joins up with itself."""
    y = np.linspace(1, 0, h)[:, None]; top, mid, low = (np.array(c, 'f4') / 255 for c in (top, mid, low)); t = np.clip(y * 2 - 1, 0, 1)[..., None] ** 1.3; b = np.clip(1 - y * 2, 0, 1)[..., None] ** .8; a = np.ones((h, w, 3), 'f4') * mid * (1 - t) * (1 - b) + top * t + low * b; R = np.random.RandomState(seed); X = np.arange(w)[None] / w * 2 * math.pi
    for _ in range(rays): c = R.uniform(0, 2 * math.pi); s = R.uniform(.012, .05); lean = R.uniform(-.10, .10); q = np.angle(np.exp(1j * (X - c - lean * (1 - y)))); a += (np.exp(-(q / (s * (1.6 - y * .8))) ** 2) * np.clip(y * 1.25 - .15, 0, 1) ** 1.4 * np.clip((1 - y) * 5, 0, 1))[..., None] * top * R.uniform(.10, .30)
    for k, (H0, amp, tone) in enumerate(ridge):
        f = sum(R.uniform(.3, 1) / (j ** .8) * np.sin(j * X[0] + R.uniform(0, 7)) for j in range(1, 60)); f = f / np.abs(f).max(); f = H0 + amp * f; m = np.clip((f[None] - y) * h / 3, 0, 1)[..., None]; fade = np.clip((f[None] - y) / .30, 0, 1)[..., None]; c = np.array(tone, 'f4') / 255; a = a * (1 - m) + m * (c * (1 - fade) + low * fade)
    n = np.asarray(Image.fromarray(R.randint(0, 255, (12, 40)).astype('uint8')).resize((w, h), Image.BICUBIC), 'f4')[..., None] / 255 - .5; n[:, :64] = n[:, :64] * np.linspace(0, 1, 64)[None, :, None] + n[:, -1:] * np.linspace(1, 0, 64)[None, :, None]; a *= 1 + .07 * n; a += R.normal(0, .004, a.shape); save(a, name, 95)


def surface():
    """The top of the sea from underneath."""
    n = 2048; y, x = np.mgrid[0:n, 0:n] / n; R = np.random.RandomState(3); f = np.zeros((n, n)); 
    for j in range(46): k = R.uniform(6, 60); a = R.uniform(0, 7); f += np.sin(2 * math.pi * k * (x * math.cos(a) + y * math.sin(a)) + R.uniform(0, 7) + 2 * np.sin(7 * x + 5 * y)) / k ** .45
    f = (f - f.min()) / (f.max() - f.min()); r = np.hypot(x - .5, y - .5) * 2; g = np.clip(1 - r, 0, 1); a = np.array((.20, .66, .78)) * (.70 + .5 * f[..., None]) + np.clip(f - .62, 0, 1)[..., None] * 2.2 * np.array((1, 1, .95)) * (.35 + g[..., None]) + (g ** 3)[..., None] * np.array((.6, .6, .5)); e = np.clip(r * 1.02, 0, 1)[..., None] ** 2; a = a * (1 - e) + np.array((.440, .824, .870)) * e; save(a, 'surface.jpg', 94)


NB = 10          # directions in the tower shading chart
def chart():
    """Colours for the far-off city. Across: three distances, each with ten ways a wall can face. Up: the height."""
    w, h = 3 * NB * 16, 512; a = np.zeros((h, w, 3), 'f4'); y = np.linspace(1, 0, h)[:, None]
    for k in range(3):
        fog = np.array([(.030, .085, .165), (.034, .098, .190), (.040, .115, .215)][k]); stone = np.array([(.150, .285, .400), (.110, .225, .345), (.080, .180, .295)][k])
        for i in range(NB): L = (.30 + .70 * max(0, math.cos(2 * math.pi * i / (NB - 1) - 2.2)) if i < NB - 1 else 1.18); c = fog + (stone * (.45 + .85 * L) - fog) * np.clip(.12 + y * 1.05, 0, 1); a[:, (k * NB + i) * 16:(k * NB + i + 1) * 16] = c[:, None]
    save(a, 'chart.png')


def detail():
    """A neutral grain for the scenery outside, which gets its colour and light from the game's own paint."""
    a = np.asarray(Image.open(f'{T}/dense_sand_diff.jpg').convert('L').resize((1024, 1024), Image.LANCZOS), 'f4') / 255; b = np.asarray(Image.open(f'{T}/rock_wall_10_diff.jpg').convert('L').resize((1024, 1024), Image.LANCZOS), 'f4') / 255; f = (a / a.mean()) ** .9 * (b / b.mean()) ** .45; f = f / f.mean(); f = np.clip(.80 * (1 + (f - 1) * .9), .30, 1)[..., None] * np.ones(3); save(f, 'detail.jpg', 92)
    a = np.asarray(Image.open(f'{G}/atl_brain.jpg').convert('L'), 'f4') / 255; save(np.clip(.78 * (a / a.mean()) ** .9, .12, 1)[..., None] * np.ones(3), 'braingrain.jpg', 92)


def brain():
    """The skin of a brain coral, all winding ridges. It repeats."""
    n = 1024; R = np.random.RandomState(2); f = np.fft.fftfreq(n) * n; q = np.hypot(*np.meshgrid(f, f)); z = np.fft.ifft2(np.fft.fft2(R.randn(n, n)) * np.exp(-((q - 22) / 2.6) ** 2)).real; z = z / z.std(); m = .5 + .5 * np.tanh(z * 2.2); a = np.array((.86, .58, .30)) * m[..., None] + np.array((.34, .17, .14)) * (1 - m[..., None]); gy, gx = np.gradient(z); save(a * (1 - .9 * (gx + gy)[..., None]), 'brain.jpg')


def canopy():
    """The round board the glass hangs from, seen from below: the stars and the signs of the sea."""
    n = 1536; im = Image.new('RGB', (n, n), (22, 96, 128)); d = medallion(im, n / 2, n / 2, n / 2); c = n / 2
    for i in range(8): u = i * math.pi / 4; X, Y = c + .60 * c * math.cos(u), c + .60 * c * math.sin(u); (dolphin(d, X, Y, 124, u + math.pi / 2, False, NAVY, SKY, CREAM) if i % 2 else star(d, X, Y, 84, CORAL, 5, .45, u, CREAM))
    star(d, c, c, .40 * c, AMBER, 16, .62); star(d, c, c, .36 * c, GOLD, 8, .5); d.ellipse([c - 70, c - 70, c + 70, c + 70], fill=CORAL); save(tesserae(im, 15, 9), 'canopy.jpg')


def jar():
    """A big sea jar with an octopus on it, the way they painted them on Crete. Wraps round; 2 wide to 1 tall."""
    w, h = 2048, 1024; im = Image.new('RGB', (w, h), (226, 188, 130)); d = ImageDraw.Draw(im); ink = (70, 34, 22)
    for X in (w * .25, w * .75):
        for s in (-1, 1):
            for k in range(4):
                P = spline([(X + s * 20, h * .46 + k * 16), (X + s * (110 + 34 * k), h * (.34 + .11 * k)), (X + s * (210 + 30 * k), h * (.24 + .155 * k)), (X + s * (330 - 20 * k), h * (.25 + .17 * k)), (X + s * (400 - 30 * k), h * (.34 + .15 * k)), (X + s * (350 - 20 * k), h * (.39 + .13 * k)), (X + s * (316 - 20 * k), h * (.345 + .14 * k))], 12, False)
                for i, p in enumerate(P): r = 17 * (1 - i / len(P) * .72); d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=ink)
                for i, p in enumerate(P[8::7]): d.ellipse([p[0] - 5, p[1] - 5, p[0] + 5, p[1] + 5], fill=(226, 188, 130))
        d.ellipse([X - 74, h * .24, X + 74, h * .50], fill=ink); d.ellipse([X - 92, h * .40, X + 92, h * .56], fill=ink)
        for s in (-1, 1): d.ellipse([X + s * 36 - 24, h * .43 - 24, X + s * 36 + 24, h * .43 + 24], fill=(244, 222, 176)); d.ellipse([X + s * 36 - 11, h * .43 - 11, X + s * 36 + 11, h * .43 + 11], fill=ink)
    for i in range(10): X = (i + .5) * w / 10; weed(d, X, h * .90, h * .11, ink, i, 7)
    waves(d, 0, w, h * .955, w / 22, 40, ink, 11, 22); waves(d, 0, w, h * .11, w / 22, 40, ink, 11, 22)
    for y0, y1 in ((.0, .035), (.122, .142), (.965, 1)): d.rectangle([0, y0 * h, w, y1 * h], fill=ink)
    a = np.asarray(im, 'f4') / 255; n = np.asarray(Image.fromarray(np.random.RandomState(1).randint(0, 255, (64, 128)).astype('uint8')).resize((w, h), Image.BICUBIC), 'f4')[..., None] / 255; save(a * (.90 + .16 * n), 'jar.jpg')


def mural():
    """The city as it was, in mosaic: 2.0 m by .84 m."""
    w, h = 2800, 1176; a = np.zeros((h, w, 3), 'f4'); y = np.linspace(0, 1, h)[:, None, None]; a[:] = np.array(SKY) * (1 - y) + np.array((24, 110, 148)) * y; im = Image.fromarray(a.astype('uint8')); d = ImageDraw.Draw(im); R = random.Random(6)
    for i in range(-8, 9): d.polygon([(w / 2 + i * 50, 0), (w / 2 + i * 60 + 40, 0), (w / 2 + i * 300 + 110, h), (w / 2 + i * 300 - 30, h)], fill=mix(SKY, WHITE, .35)) if i % 2 else None
    def tower(x, b, ww, hh, c, kind):
        dk = mix(c, NAVY, .35); d.rectangle([x - ww / 2, b - hh, x + ww / 2, b], fill=c); d.rectangle([x + ww * .22, b - hh, x + ww / 2, b], fill=dk); d.rectangle([x - ww * .58, b - hh - 16, x + ww * .58, b - hh + 6], fill=GOLD)
        if kind == 0: d.pieslice([x - ww * .46, b - hh - 16 - ww * .5, x + ww * .46, b - hh - 16 + ww * .5], 180, 360, fill=CORAL); d.line([(x, b - hh - ww * .5), (x, b - hh - ww * .5 - 60)], fill=GOLD, width=9)
        elif kind == 1: d.polygon([(x - ww * .56, b - hh - 14), (x, b - hh - ww * .46), (x + ww * .56, b - hh - 14)], fill=AMBER)
        else: shell(d, x, b - hh - ww * .30, ww * .46, PINK, CORAL)
        for r in range(int(hh // 90)):
            for q in (-.26, .0, .26): X = x + q * ww; Y = b - hh + 40 + r * 84; d.rectangle([X - 11, Y, X + 11, Y + 38], fill=NAVY if (r + int(q * 10)) % 3 else GOLD); d.pieslice([X - 11, Y - 11, X + 11, Y + 11], 180, 360, fill=NAVY if (r + int(q * 10)) % 3 else GOLD)
    for x, ww, hh, c, k in ((240, 190, 380, AQUA, 1), (470, 150, 560, CREAM, 0), (700, 220, 430, SKY, 2), (2100, 210, 420, SKY, 2), (2340, 160, 580, CREAM, 0), (2570, 190, 360, AQUA, 1), (980, 170, 620, PINK, 0), (1830, 170, 620, PINK, 0), (1400, 420, 660, CREAM, 2)): tower(x, h - 90, ww, hh, c, k)
    d.rectangle([0, h - 110, w, h], fill=SEA); waves(d, 0, w, h - 60, 110, 50, AQUA, 12); [weed(d, 60 + i * 180, h - 70, 90 + 50 * (i % 3), GREEN, i, 11) for i in range(16)]
    dolphin(d, 1040, 230, 190, .15, False, NAVY, WHITE, CREAM); dolphin(d, 1760, 230, 190, -.15, True, NAVY, WHITE, CREAM); [fish(d, x, y, 70, 0, f, c) for x, y, f, c in ((300, 260, False, CORAL), (420, 180, False, GOLD), (2420, 200, True, CORAL), (2540, 290, True, GOLD), (700, 150, False, PINK), (2120, 130, True, PINK))]
    d.rectangle([0, 0, w, h], outline=GOLD, width=30); d.rectangle([30, 30, w - 30, h - 30], outline=NAVY, width=16); save(tesserae(im, 11, 6), 'mural.jpg')


def make():
    os.makedirs(G, exist_ok=True); me = os.path.getmtime(__file__)
    for f, a in (('vault.jpg', vault), ('band.jpg', band), ('rib.jpg', shellrib), ('water.jpg', water), ('surface.jpg', surface), ('chart.png', chart), ('brain.jpg', brain), ('detail.jpg', detail), ('canopy.jpg', canopy), ('jar.jpg', jar), ('mural.jpg', mural), ('floor_hall.jpg', lambda: floor('hall', 7.0, 6.0, (3.1, 3.0, 1.62, 16))), ('floor_reef.jpg', lambda: floor('reef', 7.0, 5.2, (3.5, 2.6, .92, 8))), ('floor_dome.jpg', lambda: floor('dome', 6.9, 6.9, (3.45, 3.45, 1.80, 20), octo=True)), ('reefview.jpg', lambda: panorama('reefview.jpg', (112, 210, 222), (60, 168, 190), (30, 104, 134), 46, 5, [(.52, .10, (56, 150, 174)), (.44, .09, (40, 122, 146)), (.34, .09, (28, 96, 118))])), ('deepview.jpg', lambda: panorama('deepview.jpg', (54, 118, 172), (16, 48, 92), (6, 18, 40), 24, 9, [(.47, .07, (20, 56, 100)), (.40, .06, (13, 40, 76)), (.33, .05, (9, 28, 56))]))):
        if not os.path.exists(f'{G}/atl_{f}'): a(); print('painted', f, flush=True)


if __name__ == '__main__': make()
