"""Paintings for the Midnight Museum."""
import os, math, random, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps
from art2d import noise as _noise
def noise(w, h, c, seed=0): return _noise(w, h, (c,), seed)
G = os.environ['ASSETS'] + '/gen'; FO = os.environ['FONTS']
def arr(im): return np.asarray(im).astype(np.float32)
def save(a, p): Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(p)
def grad(W, H, stops):
    y = np.linspace(0, 1, H); ks = [s[0] for s in stops]; c = np.stack([np.interp(y, ks, [s[1][i] for s in stops]) for i in range(3)], 1); return np.repeat(c[:, None, :], W, 1).astype(np.float32)
def oil(a, amt=9, seed=1):
    H, W = a.shape[:2]; n = noise(W, H, 90, seed) + .6 * noise(W, H, 260, seed + 1); s = np.linspace(0, 1, W)[None, :] * 0; return a + ((n - n.mean()) * amt * 2)[:, :, None] + s[:, :, None]

def moon(p, W=1200, H=1980):
    """The picture that hides the way on: a great moon over a night sea."""
    R = random.Random(4); a = grad(W, H, [(0, (10, 18, 46)), (.32, (26, 48, 92)), (.60, (92, 118, 150)), (.62, (24, 46, 78)), (1, (8, 16, 36))]); Y, X = np.mgrid[0:H, 0:W].astype(np.float32); cx, cy, r = W * .5, H * .305, W * .30; d = np.hypot(X - cx, Y - cy)
    a += (np.exp(-np.maximum(d - r, 0) / 170) * (d >= r))[:, :, None] * np.array([110, 112, 96]); m = np.clip((r - d) / 3, 0, 1); n = noise(W, H, 5, 3) * .55 + noise(W, H, 12, 5) * .30 + noise(W, H, 40, 6) * .15; n = (n - n.min()) / np.ptp(n); body = np.array([250, 240, 208])[None, None] - (np.clip(n - .48, 0, 1) * 190)[:, :, None] * np.array([1, .92, .72]); body *= (1 - .22 * (d / r) ** 3)[:, :, None]; a = a * (1 - m[:, :, None]) + body * m[:, :, None]
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); D = ImageDraw.Draw(im, 'RGBA')
    for _ in range(170):
        x, y = R.random() * W, R.random() ** 1.3 * H * .56
        if math.hypot(x - cx, y - cy) > r * 1.16: s = R.choice((1.4, 1.8, 2.6)); D.ellipse([x - s, y - s, x + s, y + s], fill=(255, 250, 226, R.randint(110, 230)))
    # long flat clouds across the moon
    for y, x0, x1, h, al in ((.385, .12, .66, 15, 170), (.402, .30, .92, 11, 150), (.248, .52, 1.02, 11, 105), (.235, -.02, .34, 9, 90)):
        D.polygon([(W * x0, H * y)] + [(W * (x0 + (x1 - x0) * t / 20), H * y - h * math.sin(math.pi * t / 20) * (1 + .4 * math.sin(t * 1.9))) for t in range(21)] + [(W * (x1 - (x1 - x0) * t / 20), H * y + h * .55 * math.sin(math.pi * t / 20)) for t in range(21)], fill=(34, 52, 92, al))
    # sea with the moon's road on it
    hz = int(H * .615)
    for k in range(230):
        t = (k / 230) ** 1.5; y = hz + 6 + t * (H - hz - 30); w = (30 + 210 * t) * (.45 + .75 * R.random()); x = cx + (R.random() - .5) * (50 + 270 * t); h = 1.6 + 6.5 * t; D.ellipse([x - w / 2, y - h / 2, x + w / 2, y + h / 2], fill=(248, 236, 196, int(210 - 110 * t)))
    for k in range(120): t = R.random(); y = hz + 10 + t * (H - hz - 20); x = R.random() * W; w = 50 + 260 * t; D.arc([x - w / 2, y - 5 - 12 * t, x + w / 2, y + 8 + 16 * t], 200, 340, fill=(120, 158, 196, 90), width=int(2 + 4 * t))
    # cliffs, a lighthouse, and a little boat
    D.polygon([(0, H * .50), (W * .08, H * .492), (W * .15, H * .515), (W * .22, H * .55), (W * .27, H * .60), (W * .34, H * .628), (0, H * .64)], fill=(12, 20, 38, 255)); D.polygon([(W, H * .555), (W * .90, H * .56), (W * .82, H * .592), (W * .72, H * .622), (W, H * .632)], fill=(14, 24, 44, 255)); lx = W * .085; ly = H * .494; D.polygon([(lx - 19, ly), (lx - 13, ly - 150), (lx + 13, ly - 150), (lx + 19, ly)], fill=(226, 220, 204, 255)); [D.polygon([(lx - 18 + i * 1.6, ly - 12 - i * 46), (lx + 18 - i * 1.6, ly - 12 - i * 46), (lx + 17 - i * 1.6, ly - 34 - i * 46), (lx - 17 + i * 1.6, ly - 34 - i * 46)], fill=(150, 52, 44, 255)) for i in range(3)]; D.rectangle([lx - 15, ly - 180, lx + 15, ly - 150], fill=(255, 226, 140, 255)); D.polygon([(lx - 20, ly - 180), (lx, ly - 206), (lx + 20, ly - 180)], fill=(60, 34, 34, 255)); D.polygon([(lx + 12, ly - 170), (W * .62, ly - 250), (W * .62, ly - 150)], fill=(255, 238, 180, 26))
    bx, by = W * .63, H * .735; D.polygon([(bx - 92, by), (bx + 96, by), (bx + 66, by + 36), (bx - 66, by + 36)], fill=(28, 20, 26, 255)); D.polygon([(bx - 4, by - 8), (bx - 4, by - 206), (bx + 86, by - 18)], fill=(226, 214, 188, 255)); D.polygon([(bx - 12, by - 8), (bx - 12, by - 180), (bx - 72, by - 16)], fill=(196, 180, 154, 255)); D.line([(bx - 8, by), (bx - 8, by - 216)], fill=(40, 28, 24, 255), width=6)
    a = oil(arr(im.filter(ImageFilter.GaussianBlur(.8))), 8, 9); save(a, p)

def skylight(p, W=2048, H=1024):
    """Straight up through the roof: stars, a faint milky way and a bright moon behind thin cloud."""
    Y, X = np.mgrid[0:H, 0:W].astype(np.float32); a = np.zeros((H, W, 3), np.float32) + np.array([15, 27, 66]); b = np.exp(-((Y - (H * .22 + X * .30)) / 150) ** 2); n = noise(W, H, 60, 2) * .6 + noise(W, H, 22, 3) * .4; a += (b * (.35 + n * 1.0))[:, :, None] * np.array([38, 44, 78]); R = random.Random(4)
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); D = ImageDraw.Draw(im)
    for i in range(1500): x, y, r = R.random() * W, R.random() * H, R.choice((.6, .6, .9, .9, 1.3, 1.9)); v = R.randint(130, 255); D.ellipse((x - r, y - r, x + r, y + r), fill=(v, v, min(255, v + 20)))
    a = arr(im); cx, cy, r = W * .64, H * .40, 62; d = np.hypot(X - cx, Y - cy); a += (np.exp(-np.maximum(d - r, 0) / 120) * (d >= r))[:, :, None] * np.array([92, 102, 120]); m = np.clip((r - d) / 2, 0, 1); k = noise(W, H, 16, 7); a = a * (1 - m[:, :, None]) + m[:, :, None] * (np.array([250, 246, 224]) * (1 - .30 * np.clip(k - .45, 0, 1))[:, :, None])
    c = np.clip((noise(W, H, 200, 5) * .6 + noise(W, H, 70, 6) * .4 - .50) * 3.0, 0, .60); c = np.asarray(Image.fromarray((c * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(26))).astype(np.float32) / 255 * .8; lit_ = 70 + 120 * np.exp(-d / 260); a = a * (1 - c[:, :, None]) + c[:, :, None] * (lit_[:, :, None] * np.array([.78, .88, 1.12])); save(a, p)
def star(D, x, y, r, col, a0=-90): D.polygon([(x + (r if k % 2 == 0 else r * .40) * math.cos(math.radians(a0 + k * 36)), y + (r if k % 2 == 0 else r * .40) * math.sin(math.radians(a0 + k * 36))) for k in range(10)], fill=col)
def tombsky(p, N=1024):
    """The ceiling of an Egyptian tomb: rows of gold stars on deep blue."""
    im = Image.new('RGB', (N, N), (22, 44, 98)); D = ImageDraw.Draw(im); s = N / 8
    for r in range(8):
        for c in range(9): star(D, (c + (.5 if r % 2 else 0)) * s, (r + .5) * s, s * .27, (222, 178, 84))
    a = arr(im); n = noise(N, N, 10, 2) * .6 + noise(N, N, 50, 3) * .4; w = noise(N, N, 34, 8); a *= (1 + (n - n.mean()) * .75)[:, :, None]; k = np.clip((w - np.quantile(w, .90)) * 9, 0, .55)[:, :, None]; a = a * (1 - k) + np.array([172, 142, 102]) * k; save(a, p)

RED, BLUE, OCH, GRN, INK, SKIN = (158, 58, 34), (36, 84, 128), (204, 150, 58), (62, 112, 82), (48, 30, 20), (150, 84, 48)
def glyph(D, k, x, y, s, col=INK):
    P = lambda *q: [(x + a * s, y + b * s) for a, b in q]; w = max(2, int(s * .075)); el = lambda a, b, c, d, **k2: D.ellipse([x + a * s, y + b * s, x + c * s, y + d * s], **k2)
    if k == 0: D.arc([x + .05 * s, y + .22 * s, x + .95 * s, y + .82 * s], 200, 340, fill=col, width=w); D.arc([x + .05 * s, y + .10 * s, x + .95 * s, y + .66 * s], 20, 160, fill=col, width=w); el(.38, .30, .62, .54, fill=BLUE); D.line(P((.42, .62), (.36, .92), (.24, .86)), fill=col, width=w); D.line(P((.62, .60), (.86, .84)), fill=col, width=w)
    elif k == 1: el(.33, .04, .67, .46, outline=RED, width=w + 1); D.line(P((.5, .44), (.5, .96)), fill=RED, width=w + 2); D.line(P((.20, .54), (.80, .54)), fill=RED, width=w + 2)
    elif k == 2: [D.line(P(*[(i / 8, .5 + q + (.09 if i % 2 else -.09)) for i in range(9)]), fill=BLUE, width=w) for q in (-.24, 0, .24)]
    elif k == 3: D.polygon(P((.5, .05), (.72, .30), (.62, .95), (.40, .95), (.32, .34)), fill=GRN); D.line(P((.5, .2), (.51, .95)), fill=col, width=max(1, w // 2))
    elif k == 4: el(.18, .18, .82, .82, fill=RED); el(.42, .42, .58, .58, fill=OCH)
    elif k == 5: D.polygon(P((.12, .44), (.30, .22), (.46, .24), (.60, .42), (.96, .76), (.62, .72), (.42, .70), (.26, .54)), fill=BLUE); el(.18, .10, .42, .36, fill=BLUE); D.polygon(P((.20, .20), (.04, .28), (.20, .30)), fill=OCH); D.line(P((.44, .68), (.44, .94), (.34, .94)), fill=col, width=w); D.line(P((.54, .70), (.54, .94), (.44, .94)), fill=col, width=w)
    elif k == 6: el(.26, .34, .74, .92, fill=GRN); el(.34, .14, .66, .42, fill=col); D.line(P((.5, .4), (.5, .9)), fill=col, width=max(1, w // 2)); [D.line(P((.5 + q * .22, z), (.5 + q * .46, z - .10), (.5 + q * .44, z - .22)), fill=col, width=w) for q in (-1, 1) for z in (.50, .66, .82)]
    elif k == 7: D.line(P((.06, .80), (.22, .62), (.38, .80), (.54, .62), (.68, .78), (.80, .52), (.74, .26)), fill=GRN, width=w + 3, joint='curve'); el(.62, .12, .86, .34, fill=GRN)
    elif k == 8: D.polygon(P((.5, .12), (.94, .88), (.06, .88)), fill=OCH); D.polygon(P((.5, .12), (.94, .88), (.62, .88)), fill=(162, 112, 40))
    elif k == 9: D.pieslice([x + .08 * s, y + .10 * s, x + .92 * s, y + .96 * s], 200, 340, fill=RED); D.line(P((.5, .5), (.5, .96)), fill=GRN, width=w + 1); [D.polygon(P((.5, .56), (.5 + q * .40, .28), (.5 + q * .20, .12)), fill=OCH) for q in (-1, 1)]
def stone(W, H, base=(206, 172, 122), seed=1):
    n = noise(W, H, 7, seed) * .5 + noise(W, H, 34, seed + 1) * .3 + noise(W, H, 150, seed + 2) * .2; return np.array(base, np.float32)[None, None] * (1 + (n - n.mean()) * .62)[:, :, None]
def worn(im, W, H, seed, base=(206, 172, 122), q=.86):
    b = stone(W, H, base, seed); a = arr(im); m = arr(im.getchannel('A') if im.mode == 'RGBA' else Image.new('L', (W, H), 255))[:, :, None] / 255 if im.mode == 'RGBA' else 1; w = noise(W, H, 60, seed + 5); m = m * (1 - np.clip((w - np.quantile(w, q)) * 10, 0, .85))[:, :, None] * .92; return b * (1 - m) + a[:, :, :3] * m * (b / np.array(base))
def person(D, x, y, h, kilt, prop, flip=1):
    """A walking figure in the flat Egyptian way: head and legs sideways, shoulders square."""
    s = h; P = lambda *q: [(x + flip * a * s, y + b * s) for a, b in q]
    D.polygon(P((-.05, .52), (.02, .52), (-.10, .97), (-.17, .97)), fill=SKIN); D.polygon(P((-.02, .52), (.06, .52), (.13, .97), (.06, .97)), fill=SKIN); D.polygon(P((-.17, .97), (-.03, .97), (-.03, 1.0), (-.17, 1.0)), fill=SKIN); D.polygon(P((.06, .97), (.20, .97), (.20, 1.0), (.06, 1.0)), fill=SKIN)
    D.polygon(P((-.13, .20), (.13, .20), (.06, .46), (-.06, .46)), fill=SKIN); D.polygon(P((-.07, .42), (.07, .42), (.15, .68), (-.10, .66)), fill=kilt); D.line(P((-.07, .435), (.07, .435)), fill=OCH, width=max(2, int(s * .02))); D.polygon(P((-.14, .19), (.14, .19), (.09, .25), (-.09, .25)), fill=OCH); D.line(P((-.10, .215), (.10, .215)), fill=BLUE, width=max(2, int(s * .013)))
    D.line(P((.12, .22), (.24, .34), (.33, .22)), fill=SKIN, width=int(s * .035), joint='curve'); D.line(P((-.12, .22), (-.17, .38), (-.12, .52)), fill=SKIN, width=int(s * .035), joint='curve')
    cx, cy = x + flip * .01 * s, y + .10 * s; D.ellipse([cx - .062 * s, cy - .070 * s, cx + .062 * s, cy + .070 * s], fill=SKIN); D.polygon(P((-.075, .02), (.03, .015), (.045, .06), (-.01, .075), (-.02, .185), (-.095, .185)), fill=INK); D.line(P((.022, .095), (.060, .095)), fill=INK, width=max(2, int(s * .011))); D.line(P((-.07, .055), (.045, .045)), fill=OCH, width=max(2, int(s * .014)))
    glyph(D, prop, x + flip * .33 * s - .085 * s, y + .055 * s, .17 * s)
def frieze(p, W=4096, H=1024):
    """Painted wall: a procession between bands of colour and signs. Runs on without a join."""
    R = random.Random(12); im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); D = ImageDraw.Draw(im)
    for y, h, c in ((0, 22, INK), (22, 26, RED), (48, 26, OCH), (74, 26, BLUE), (100, 10, INK), (H - 126, 10, INK), (H - 116, 30, BLUE), (H - 86, 30, OCH), (H - 56, 34, RED), (H - 22, 22, INK)): D.rectangle([0, y, W, y + h], fill=c + (255,))
    for i in range(64): x = i * 64; D.rectangle([x, 50, x + 30, 72], fill=(230, 214, 170, 255)); D.rectangle([x + 32, H - 84, x + 62, H - 58], fill=(230, 214, 170, 255))
    K = [RED, (232, 222, 196), BLUE, GRN, (232, 222, 196), OCH]
    for i in range(10):
        x = (i + .5) * W / 10; person(D, x - 40, 200, 660, K[i % 6], (1, 9, 4, 3, 8, 1, 5, 9, 3, 6)[i]); D.line([(x + 172, 130), (x + 172, H - 140)], fill=INK + (190,), width=4); [glyph(D, R.randrange(10), x + 116 - 0 if 0 else x - 212, 170 + k * 100, 78) for k in range(7) if k != 9]; D.line([(x - 222, 130), (x - 222, H - 140)], fill=INK + (0,), width=1)
    save(worn(im, W, H, 21), p)
def signs(p, W=1024, H=1024):
    """Rows of carved and painted signs, for columns and lintels. Tiles both ways."""
    R = random.Random(7); im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); D = ImageDraw.Draw(im)
    for c in range(6):
        x = c * W / 6; D.line([(x, 0), (x, H)], fill=INK + (200,), width=5)
        last = -1
        for r in range(7):
            k = R.choice([q for q in range(10) if q != last]); last = k; glyph(D, k, x + 27, r * H / 7 + 16, 116)
    save(worn(im, W, H, 31, q=.82), p)
def boxes(p, W=2048, H=2048):
    """A wall of safe deposit boxes. Tiles."""
    from PIL import ImageFont; f = ImageFont.truetype(f'{FO}/Cinzel.ttf', 40); a = np.zeros((H, W, 3), np.float32) + np.array([92, 96, 102]); streak = np.repeat(noise(256, H, 200, 5)[:, :1], W, 1) if 0 else noise(W, H, 240, 4); a *= (1 + (streak - streak.mean()) * .35)[:, :, None]; im = Image.fromarray(a.astype(np.uint8)); D = ImageDraw.Draw(im, 'RGBA'); R = random.Random(3); n = 100; cw, ch = W // 4, H // 8
    for r in range(8):
        for c in range(4):
            n += 1; x, y = c * cw, r * ch; k = R.randint(-10, 10); D.rectangle([x + 7, y + 7, x + cw - 8, y + ch - 8], fill=(118 + k, 122 + k, 128 + k, 200)); D.line([(x + 7, y + 7), (x + cw - 8, y + 7)], fill=(206, 210, 214, 190), width=5); D.line([(x + 7, y + 7), (x + 7, y + ch - 8)], fill=(186, 190, 196, 160), width=5); D.line([(x + 7, y + ch - 9), (x + cw - 8, y + ch - 9)], fill=(24, 26, 30, 220), width=7); D.line([(x + cw - 9, y + 7), (x + cw - 9, y + ch - 8)], fill=(30, 32, 36, 210), width=7); D.rectangle([x, y, x + cw, y + 5], fill=(18, 19, 22, 255)); D.rectangle([x, y, x + 5, y + ch], fill=(18, 19, 22, 255))
            D.rounded_rectangle([x + 44, y + 92, x + 184, y + 158], 9, fill=(196, 150, 66, 255)); D.text((x + 114, y + 125), str(n), font=f, fill=(48, 30, 12, 255), anchor='mm')
            for q in (300, 390): D.ellipse([x + q - 34, y + 91, x + q + 34, y + 159], fill=(204, 158, 74, 255)); D.ellipse([x + q - 26, y + 99, x + q + 26, y + 151], outline=(140, 98, 36, 255), width=4); D.ellipse([x + q - 9, y + 111, x + q + 9, y + 129], fill=(20, 14, 10, 255)); D.polygon([(x + q - 4, y + 122), (x + q + 4, y + 122), (x + q + 8, y + 143), (x + q - 8, y + 143)], fill=(20, 14, 10, 255))
    save(arr(im), p)
def plates(p, N=2048):
    """Riveted vault steel. Tiles."""
    n = noise(N, N, 5, 1) * .5 + noise(N, N, 22, 2) * .3 + noise(N, N, 190, 3) * .2; a = np.array([104, 110, 118], np.float32)[None, None] * (1 + (n - n.mean()) * .55)[:, :, None]; im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); D = ImageDraw.Draw(im, 'RGBA')
    for i in range(2):
        for j in range(2):
            x, y, s = i * N // 2, j * N // 2, N // 2; D.rectangle([x, y, x + s, y + 7], fill=(24, 26, 30, 255)); D.rectangle([x, y, x + 7, y + s], fill=(24, 26, 30, 255)); D.rectangle([x + 7, y + 7, x + s, y + 13], fill=(190, 196, 204, 130)); D.rectangle([x + 7, y + 7, x + 13, y + s], fill=(180, 186, 194, 110))
            for k in range(9):
                t = 62 + k * (s - 124) / 8
                for u, v in ((t, 58), (t, s - 52), (58, t), (s - 52, t)): X, Y = x + u, y + v; D.ellipse([X - 17, Y - 15, X + 19, Y + 21], fill=(22, 24, 28, 170)); D.ellipse([X - 16, Y - 16, X + 16, Y + 16], fill=(132, 138, 146, 255)); D.ellipse([X - 11, Y - 12, X + 4, Y + 2], fill=(206, 212, 220, 200))
    save(arr(im), p)
def checker(p, N=2048):
    """Black and white marble, laid square. Tiles."""
    Y, X = np.mgrid[0:N, 0:N]; s = N // 2; dark = ((X // s + Y // s) % 2).astype(bool); L = np.zeros((N, N, 3), np.float32); v = np.abs(noise(N, N, 6, 11) - .5) * 2; v2 = np.abs(noise(N, N, 14, 14) - .5) * 2; vein = np.clip(1 - v * 14, 0, 1) * .7 + np.clip(1 - v2 * 18, 0, 1) * .35; c = noise(N, N, 9, 17); L[:] = np.array([226, 220, 208]); L -= (vein * 74)[:, :, None]; L += ((c - .5) * 26)[:, :, None]; B = np.zeros_like(L) + np.array([30, 32, 36]); B += (vein * 92)[:, :, None] * np.array([1, .96, .88]); B += ((c - .5) * 14)[:, :, None]; a = np.where(dark[:, :, None], B, L)
    for q in (0, s): a[max(0, q - 2):q + 3, :] = (70, 66, 60); a[:, max(0, q - 2):q + 3] = (70, 66, 60)
    save(a * np.array([.80, .775, .725]), p)
def dawncity(p, W=4096, H=1536):
    """The city waking up over the river, seen from the back of the museum."""
    R = random.Random(9); a = grad(W, H, [(0, (58, 92, 150)), (.22, (128, 138, 176)), (.42, (236, 176, 150)), (.56, (255, 208, 142)), (.62, (255, 224, 170)), (.625, (150, 132, 140)), (1, (54, 62, 88))]); Y, X = np.mgrid[0:H, 0:W].astype(np.float32); sx, sy = W * .5, H * .565; d = np.hypot(X - sx, (Y - sy) * 1.15); a += (np.exp(-d / 330) * 120)[:, :, None] * np.array([1, .78, .42]); a += (np.exp(-np.maximum(d - 62, 0) / 40) * 160)[:, :, None] * np.array([1, .92, .7]); n = noise(W, H, 9, 3) * .6 + noise(W, H, 30, 4) * .4; k = np.clip((n - .52) * 5, 0, 1) * np.clip(1 - np.abs(Y / H - .30) * 4.2, 0, 1); a = a * (1 - k[:, :, None] * .45) + np.array([255, 196, 172]) * k[:, :, None] * .45
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); D = ImageDraw.Draw(im, 'RGBA'); hz = H * .622
    for lay, (col, hmin, hmax, wmin, wmax) in enumerate((((196, 158, 160), 60, 210, 50, 120), ((140, 116, 138), 50, 170, 60, 140), ((78, 70, 98), 40, 120, 70, 170))):
        x = -40
        while x < W:
            w = R.randint(wmin, wmax); h = R.randint(hmin, hmax) * (.45 if abs(x + w / 2 - sx) < 260 else 1); t = R.random(); D.rectangle([x, hz - h, x + w, hz + 4], fill=col + (255,))
            if t < .20: D.polygon([(x, hz - h), (x + w / 2, hz - h - w * .5), (x + w, hz - h)], fill=col + (255,))
            elif t < .30: D.pieslice([x + w * .1, hz - h - w * .4, x + w * .9, hz - h + w * .4], 180, 360, fill=col + (255,)); D.line([(x + w / 2, hz - h - w * .4), (x + w / 2, hz - h - w * .4 - 30)], fill=col + (255,), width=4)
            elif t < .38: D.polygon([(x + w * .3, hz - h), (x + w * .5, hz - h - w * 1.7), (x + w * .7, hz - h)], fill=col + (255,))
            if lay: [D.rectangle([x + 10 + i * 17, hz - h + 14 + j * 22, x + 17 + i * 17, hz - h + 24 + j * 22], fill=(255, 214, 130, 210)) for i in range(max(0, (w - 14) // 17)) for j in range(max(0, int(h - 20) // 22)) if R.random() < .30]
            x += w + R.randint(-8, 14)
    # a clock tower and a bridge
    tx = W * .335; D.rectangle([tx - 34, hz - 330, tx + 34, hz], fill=(66, 60, 88, 255)); D.polygon([(tx - 40, hz - 330), (tx, hz - 450), (tx + 40, hz - 330)], fill=(66, 60, 88, 255)); D.ellipse([tx - 24, hz - 312, tx + 24, hz - 264], fill=(255, 230, 170, 255)); D.line([(tx, hz - 288), (tx, hz - 306)], fill=(60, 40, 40, 255), width=4); D.line([(tx, hz - 288), (tx + 12, hz - 282)], fill=(60, 40, 40, 255), width=4)
    b0, b1 = W * .60, W * .80; D.rectangle([b0, hz + 26, b1, hz + 42], fill=(60, 54, 80, 255)); [D.rectangle([q - 20, hz - 130, q + 20, hz + 78], fill=(60, 54, 80, 255)) for q in (b0 + 210, b1 - 210)]; m = (b0 + b1) / 2; r = (b1 - b0) / 2 - 210; D.line([(m + r * t / 20, hz - 118 + 128 * (1 - (t / 20) ** 2)) for t in range(-20, 21)], fill=(60, 54, 80, 255), width=9)
    for k in range(520): t = R.random() ** 1.6; y = hz + 14 + t * (H - hz - 20); x = sx + R.gauss(0, 1) * (70 + 620 * t); w = 24 + 150 * t; D.ellipse([x - w / 2, y - 1.5 - 3 * t, x + w / 2, y + 1.5 + 3 * t], fill=(255, 216, 150, int(170 - 90 * t)))
    for k in range(380): t = R.random(); y = hz + 40 + t * (H - hz - 40); x = R.random() * W; w = 40 + 170 * t; D.line([(x, y), (x + w, y)], fill=(214, 184, 190, 46), width=int(1 + 3 * t))
    for x, y, s in ((.44, .22, 26), (.47, .25, 20), (.415, .26, 17), (.60, .19, 22)): X0, Y0 = x * W, y * H; D.arc([X0 - 2 * s, Y0 - s, X0, Y0 + s], 200, 340, fill=(60, 54, 80, 220), width=4); D.arc([X0, Y0 - s, X0 + 2 * s, Y0 + s], 200, 340, fill=(60, 54, 80, 220), width=4)
    im.save(p)
def oils(folder):
    """Paintings of the other rooms, for the gallery walls."""
    for n, src, box in (('jungle', 'jungle', None), ('lake', 'pal_lake', (2900, 200, 4900, 1700)), ('saturn', 'spc_saturn', None), ('dusk', 'sunset', None), ('garden', 'pal_garden', (1200, 100, 2800, 1300))):
        im = Image.open(f'{G}/{src}.png').convert('RGB'); im = im.crop(box) if box else im; w = 1000; im = im.resize((w, int(w * im.height / im.width)), Image.LANCZOS); a = oil(arr(im.filter(ImageFilter.MedianFilter(5))), 12, 5); a = a * np.array([1.02, .97, .86]); save(a, f'{folder}/mus_oil_{n}.png')
J = {'mus_dawn': dawncity, 'mus_moon': moon, 'mus_sky': tombsky, 'mus_roof': skylight, 'mus_frieze': frieze, 'mus_signs': signs, 'mus_boxes': boxes, 'mus_boxesm': lambda p: ImageOps.mirror(Image.open(p.replace('boxesm', 'boxes'))).save(p), 'mus_plates': plates, 'mus_checker': checker}
def make(only=None, force=False):
    for k, f in J.items():
        p = f'{G}/{k}.png'
        if (only is None or k in only) and (force or not os.path.exists(p)): f(p); print('painted', k)
    if force or not os.path.exists(f'{G}/mus_oil_garden.png'): oils(G)
if __name__ == '__main__': make(force=True)
