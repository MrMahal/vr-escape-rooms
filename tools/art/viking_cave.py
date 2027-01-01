"""Viking Ice Hall, section 2: a cave in the glacier, with a shaft up to the northern lights and a wall of sawn ice at the far end."""
from viking import *; from viking import _finish
random.seed(152); reset(); X0, X1, W, H = -11.2, -4.2, W3, 3.55; M = mats(); wood, pale, gold, iron, ice, snow = M['wood'], M['pale'], M['gold'], M['iron'], M['ice'], M['snow']; PW, PH = 1.10, 2.40; BW, BH = 1.12, 2.28; HX = -8.15
SX, RX = -6.42, -7.05; slab(X0, X1, -W, W, 0, snow); calm = [(SX, 1, 1.05), (RX, -1, 1.05), (-5.10, -1, .60), (-9.60, -1, .9)]
pt = icecave(X0, X1, W, H, M, calm, (HX, .56)); icewall(X1, -1, W, H + .1, M, (PW, PH)); icewall(X0, 1, W, H + .1, M, (BW, BH), seed=8.0); drifts(X0, X1, W, M, [(SX, 1, .95), (RX, -1, .95), (-5.10, -1, .55)])
glance('stars', [(HX - 1.1, -.9, H + 2.1), (HX + 1.1, -.9, H + 2.1), (HX + 1.1, .9, H + 2.1), (HX - 1.1, .9, H + 2.1)], M, .36, .74, .60, .96, True)
# the ice is smooth where somebody has carved a puzzle into it
for x, s, w in ((SX, 1, 1.80), (RX, -1, 1.80)):
    y = s * (W - .17); box('ip', (w + .16, .34, 1.92), (x, y, 1.44), ice, bevel=.05, grain=False); box('iq', (w + .36, .40, .52), (x, y, .24), ice, bevel=.06, grain=False)
    board('y', s * (W - .335), x, 1.48, w - .10, 1.66, M, -s, mat='wood', edge='pale'); empty('flake' if s > 0 else 'rings', (x, s * (W - .335 - .0625), 1.48), (0, 0, 0 if s > 0 else 180))
runestone(-5.06, -W + .40, 180, M, 1.22, 1.96); empty('steps', (-5.06, -W + .40 + .124, 1.18), (0, 0, 180))
# timber where the hall breaks in, and round the wall of sawn ice
for x, w, h, f in ((X1, PW, PH, -1), (X0, BW, BH, 1)):
    for q in (-1, 1): box('jp', (.20, .20, h + .02), (x + f * .06, q * (w + .10), h / 2), wood, bevel=.018)
    box('jl', (.36, 2 * w + .62, .24), (x + f * .12, 0, h + .12), wood, bevel=.020); L = 2 * w; plane('jk', L, .17, (x + f * .3015, 0, h + .12), M['knot'], rot=(0, 0, 90 * f), uv=(0, 0, L / .68, 1))
    for q in (-1, 1): beast('jb', x + f * .19, q * (w + .12), h + .23, 90 * q, .46, M)
for q in (-1, 1): wall('y', q * BW, X0 - .70, X0, 0, BH, ice, face=-q)
slab(X0 - .70, X0, -BW, BW, BH, ice, up=False); slab(X0 - .70, X0, -BW, BW, 0, snow)
# things that grew here, and things that were left here
icicles(pt, X0, X1, M, 170, keep=((HX, .75),), boards=((SX, 1, 1.15), (RX, -1, 1.15), (-5.06, -1, .8))); icefall(-8.62, W, 3.0, M, 1.05); crystals(-10.35, 2.42, 0, M, 11, 1.25, 3); crystals(-9.72, 2.66, 0, M, 6, .75, 5); crystals(-4.78, 2.48, 0, M, 9, 1.05, 8); crystals(-10.72, -2.56, 0, M, 7, .95, 11); crystals(-8.30, -2.72, 0, M, 5, .6, 13)
sledge(-9.52, -2.02, 176, M); q = random.Random(9)
for i in range(16): s = q.uniform(.05, .12); sd = q.choice((-1, 1)); x = q.uniform(X0 + .3, X1 - .3); o = box('ch', (s * 1.5, s, s), (x, sd * q.uniform(2.05, 2.45), s * .42), ice, bevel=s * .18, rot=(q.uniform(-14, 14), q.uniform(-14, 14), q.uniform(0, 180)), grain=False) if not (sd < 0 and (-10.5 < x < -8.4 or x > -5.9)) else None
sphere('mound', .46, (-10.42, 1.66, .0), snow, seg=28, scale=(1, .92, .78)); empty('guide', (-10.42, 1.66, .352), (0, 0, 60)); model('hatchet', (-9.02, -2.74, .36), 20, 1.0, budget=3000) if False else None
box('bit', (.20, .20, .20), (-4.0, 0, -2.0), ice, 'dyn', bevel=.012, grain=False).name = 'icebit'
torch('x', X1, 1.62, 1.74, M, -1, 30, .34); torch('x', X1, -1.62, 1.74, M, -1, 30, .34); torch('x', X0, 1.66, 1.74, M, 1, 30, .34); torch('x', X0, -1.66, 1.74, M, 1, 30, .34)
lamp('AREA', (HX, 0, H + 1.7), (.46, 1, .84), 420, .9); lamp('AREA', (-7.7, 0, 3.0), (.62, .84, 1), 62, 2.6, (0, 0, 0), 1.5)
for x, s in ((SX, 1), (RX, -1)): lamp('AREA', (x, s * (W - 1.35), 2.62), (.86, .93, 1), 30, 1.6, (-36 * s, 0, 0), .2)
lamp('AREA', (-5.06, -W + 1.5, 2.5), (.90, .94, 1), 13, .9, (36, 0, 0), .2); lamp('AREA', (X0 + 1.5, 0, 2.62), (.80, .92, 1), 34, .2, (0, -40, 0), 2.0)
for x, y, c, p in ((-10.3, 2.0, (.3, .85, 1), 9), (-4.9, 2.1, (.3, .85, 1), 7)): lamp('POINT', (x, y, .7), c, p, .2)
empty('spawn', (-5.1, 0, 0)); finish_room('viking_cave', 2048, 192)
