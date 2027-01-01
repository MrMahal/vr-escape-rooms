"""The Vanishing Act, section 3: out in front of the curtain, with the footlights at your feet and the whole dark theatre looking back."""
from theatre import *
import airship
_lamp = lamp
def lamp(k, at, col, power, *a, **q): return _lamp(k, at, col, power * 1.9, *a, **q)
airship.lamp = lamp; import theatre; theatre.lamp = lamp
random.seed(213); reset(); X0, X1, W = -18.8, -11.9, WS; M = mats(); wood, gold, gilt, oak = M['wood'], M['gold'], M['gilt'], M['oak']; HE, TE, XM = 1.15, 2.50, -11.55; R = random.Random(4); HA = 6.6
# ---- the boards, out to a bowed edge
n = 28; edge = lambda y: X0 - .10 - .55 * (1 - (y / W) ** 2); E_ = [(edge(W - 2 * W * i / n), W - 2 * W * i / n) for i in range(n + 1)]; mesh('fs', [(X1, W, 0)] + [(a, b, 0) for a, b in E_] + [(X1, -W, 0)], [tuple(range(n + 3))], M['stage']); ribbon('fe', [[(a, b, 0) for a, b in E_], [(a - .035, b, -.02) for a, b in E_], [(a - .035, b, -.10) for a, b in E_], [(a, b, -.12) for a, b in E_], [(a, b, PIT) for a, b in E_]], M['oak'], smooth=30, flip=True)
# footlights, each behind a gilt shell
for i in range(13):
    y = (W - .30) * (1 - 2 * i / 12); x = edge(y) + .085; lathe('fo', [(0, 0), (.055, 0), (.055, .012), (0, .012)], (x, y, 0), gold, seg=16); sphere('fb', .034, (x + .012, y, .045), M['glow'], seg=12).visible_shadow = False; P = [(x - .030, y, .004)] + [(x - .035 - .030 * (1 - abs(t) / 1.6), y + .105 * math.sin(t), .012 + .125 * math.cos(t * .92)) for t in np.linspace(-1.45, 1.45, 13)]; mesh('fh', P, [(0, k, k + 1) for k in range(1, 13)], gilt, smooth=40); mesh('fj', [(a - .004, b, c) for a, b, c in P], [(0, k + 1, k) for k in range(1, 13)], gilt, smooth=40)
# ---- the curtain behind you, with its gold fringe, and the arch it hangs in
for s in (-1, 1): a, b = sorted((s * (HE + .01), s * (W - .02))); fall('x', X1 - .16, a, b, .015, HA - .2, M, 'velvet', .070, .27, .25, 9, s + 6, face=-1); fr = [(X1 - .16 - .095, a + (b - a) * i / 40) for i in range(41)]
fall('x', X1 - .16, -HE - .10, HE + .10, TE - .01, HA - .2, M, 'velvet', .070, .27, .2, 7, 2, face=-1); [swag((X1 - .289, W - .25 - i * (2 * W - .5) / 5, HA - .28), (X1 - .289, W - .25 - (i + 1) * (2 * W - .5) / 5, HA - .28), .52, M, w=.62) for i in range(5)]; box('sv', (.10, 2 * W - .3, .30), (X1 - .26, 0, HA - .15), M['velvet'], bevel=.01, grain=False)
for s in (-1, 1): wall('y', s * HE, X1, XM, 0, TE, M['velvet'], face=-s); tube('tb', [(X1 - .27, s * (HE + .02), 1.02), (X1 - .31, s * (HE + .14), .96), (X1 - .30, s * (HE + .26), 1.04), (X1 - .20, s * (HE + .34), 1.16)], .018, gilt, seg=2)
slab(X1, XM, -HE, HE, TE, M['velvet'], up=False); slab(X1, XM, -HE, HE, 0, M['stage']); wall('x', X1, -W, W, 0, 9.7, M['plum'], [(-HE, HE, -1, TE)], face=-1)
def arch(s):
    """One side of the gold frame round the stage: fluted, with roses, and a wall that opens out to meet the balconies."""
    wall('y', s * W, X0 + .2, X1, 0, 9.7, M['cream'], face=-s); [box('pp', (.46, .13, 5.5), (x, s * (W - .065), 3.35), gilt, bevel=.02, grain=False) or [box('pf', (.045, .030, 5.1), (x + k * .095, s * (W - .140), 3.35), M['cream'], bevel=.010, grain=False) for k in (-1.5, -.5, .5, 1.5)] for x in (-12.55, X0 + .55)]
    for x in (-12.55, X0 + .55): box('pb', (.60, .20, .60), (x, s * (W - .10), .30), gilt, bevel=.02, grain=False); box('pc', (.64, .22, .34), (x, s * (W - .11), 6.25), gilt, bevel=.03, grain=False); [lathe('pr', [(0, 0), (.085, 0), (.080, .018), (.045, .030), (.022, .050), (0, .054)], (x, s * (W - yy), z), gold, seg=20, rot=(90 * s, 0, 0)) for z, yy in ((6.25, .22), (.34, .20))]
    for z, h, d in ((1.02, .07, .06), (3.55, .10, .09), (6.50, .18, .16), (6.68, .10, .24), (9.60, .20, .20), (.09, .18, .05)): box('ph', (X1 - X0 - .2, d, h), ((X0 + .2 + X1) / 2, s * (W - d / 2), z), gilt, bevel=.012, grain=False)
    for x0, x1 in ((-14.95, -12.95), (-17.85, -15.15)):
        for a, b, c, d in ((x0, x1, 3.20, .05), (x0, x1, 1.28, .05)): box('pq', (b - a, .026, d), ((a + b) / 2, s * (W - .013), c), gilt, bevel=.006, grain=False)
        q = mesh('pd', [(x0, s * (W - .003), 1.28), (x1, s * (W - .003), 1.28), (x1, s * (W - .003), 3.20), (x0, s * (W - .003), 3.20)], [(0, 1, 2, 3)[::s]], M['paper3'])
        for x in (x0, x1): box('pq', (.05, .0255, 1.97), (x, s * (W - .0128), 2.24), gilt, bevel=.006, grain=False)
    # the wall that slopes away to the first box
    a, b = Vector((X0 + .2, s * W)), Vector((-21.0, s * (ARC[1] + .05))); d = (b - a).normalized(); q = [(a.x, a.y, PIT - .3), (b.x, b.y, PIT - .3), (b.x, b.y, 9.7), (a.x, a.y, 9.7)]; mesh('sw', q, [(0, 1, 2, 3)[::-s]], M['paper3']); rot = math.degrees(math.atan2(d.y, d.x)); m = (a + b) / 2; N = Vector((d.y, -d.x)) * (1 if s > 0 else -1); N = N if N.x < 0 else -N
    for z in (1.55, 4.15): stagebox(m.x + N.x * .02, m.y + N.y * .02, z, math.degrees(math.atan2(N.y, N.x)) + 90, M)
    for z, h in ((6.50, .18), (9.60, .20), (3.98, .08), (1.38, .08)): box('sh', ((b - a).length, .12, h), (m.x + N.x * .06, m.y + N.y * .06, z), gilt, bevel=.012, rot=(0, 0, rot), grain=False)
    for p in (a + d * .14, b - d * .14): box('sp', (.22, .10, 9.6), (p.x + N.x * .05, p.y + N.y * .05, 4.55), gilt, bevel=.02, rot=(0, 0, rot), grain=False)
    c = [(b.x, b.y), (b.x, s * (ARC[1] + 3.4))]; mesh('se', [(c[0][0], c[0][1], PIT - .3), (c[1][0], c[1][1], PIT - .3), (c[1][0], c[1][1], 9.7), (c[0][0], c[0][1], 9.7)], [(0, 1, 2, 3)[::-s]], M['paper3'])
arch(1); arch(-1); auditorium(M)
# ---- what's on the stage
table(-14.0, 2.58, 1.50, .86, .80, M, 'oak'); empty('seats', (-14.0, 2.58, .8004)); table(-14.0, -2.58, 1.50, .86, .80, M, 'oak'); empty('gels', (-14.0, -2.58, .8004), (0, 0, 180)); empty('pool', (-15.5, 0, .0035))
# the model theatre he walks through
bx = -16.55; box('cb', (2.10, .24, .80), (bx, W - .30, .42), M['wood'], bevel=.01, grain=False); box('ct', (2.20, .34, .05), (bx, W - .28, .845), gold, bevel=.012, grain=False); box('cs', (2.20, .34, .05), (bx, W - .28, .025), gold, bevel=.012, grain=False); empty('cabinets', (bx, W - .1600, 1.62))
# the paper screen, on its own four wheels
sx, sy, sw, sh = -16.55, -2.72, 2.00, 2.06; Z0 = .20
for q in (-1, 1): box('sf', (.07, .07, sh + .20), (sx + q * (sw / 2 + .035), sy, Z0 + sh / 2), gold, bevel=.010, grain=False); box('sg', (.07, .52, .05), (sx + q * (sw / 2 + .035), sy, .095), gold, bevel=.010, grain=False); [sphere('sw', .036, (sx + q * (sw / 2 + .035), sy + p * .21, .036), M['black'], seg=12) for p in (-1, 1)]; sphere('sk', .055, (sx + q * (sw / 2 + .035), sy, Z0 + sh + .14), gold, seg=16)
for z in (Z0 - .035, Z0 + sh + .035): box('sf', (sw, .07, .07), (sx, sy, z), gold, bevel=.010, grain=False)
empty('screen', (sx, sy, Z0 + sh / 2), (0, 0, 180)); empty('steps', (-12.36, -2.30, 1.56), (0, 0, -90)); box('ep', (.05, .05, 1.1), (-12.325, -2.30, .55), gold, bevel=.008, grain=False); cyl('ef', .17, .025, (-12.325, -2.30, .0125), gold, seg=28, bevel=.005)
roundtable(-18.05, 1.55, .74, .29, M); empty('guide', (-18.05, 1.55, .7404), (0, 0, 40)); empty('spawn', (-12.9, 0, 0), (0, 0, 90))
# ---- light: footlights from below, two soft spots on the boards, and a warm glow up in the dome
for i in range(7): y = (W - .5) * (1 - 2 * i / 6); lamp('POINT', (edge(y) + .17, y, .12), (1, .76, .46), 6, .05)
lamp('AREA', (-21.5, 0, 5.6), (1, .86, .64), 420, 3.4, (0, -62, 0), 1.2); lamp('AREA', (-15.4, 0, 6.3), (1, .84, .62), 70, 4.5, (0, 0, 0), 3.6); lamp('AREA', (-27.0, 0, 7.4), (1, .74, .44), 360, 2.6, (0, 0, 0), 2.6); lamp('AREA', (-27.0, 0, 7.9), (1, .76, .48), 260, 3.0, (180, 0, 0), 3.0); lamp('POINT', (-11.72, 0, 2.3), (1, .74, .44), 1.2, .08)
finish_room('theatre_stage', 2048, 192, far=lambda x, y, z: np.where((x < -19.6) | (z > 7.2), .13, np.where((x < X0 - .7) | (z > 3.4), .34, 1.0)))
