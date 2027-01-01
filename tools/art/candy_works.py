"""The Sweet Factory, section 2: the works, with sherbet tanks, a slab of toffee, a great copper pan and a belt of sweets."""
from candy import *
from west import wallclock
random.seed(172); reset(); X0, X1, W, H = -11.2, -4.2, W3, 3.4; M = mats(); wood, teal, gold, white = M['wood'], M['teal'], M['gold'], M['white']; R = random.Random(9); HF, TOP = .95, 2.46; XE, XW = -3.85, -11.55; LH, LT = .80, 2.32
M['hearth'] = M['brick']; M['brick'] = picture('canpinkbrick', f'{G}/candy_pinkbrick.jpg', .30); M['brick']['tile'] = .60; slab(X0, X1, -W, W, 0, M['hex'])
S0 = ((-9.95, -8.75), (-6.60, -5.40)); SY = 1.15; xs = [X0] + [q for s in S0 for q in s] + [X1]      # the ceiling, round its two skylights
for a, b in zip(xs[::2], xs[1::2]): slab(a, b, -W, W, H, wood, up=False)
for a, b in S0: slab(a, b, -W, -SY, H, wood, up=False); slab(a, b, SY, W, H, wood, up=False); rooflight(a, b, -SY, SY, H, M)
tiled('y', W, X0, X1, H, M, -1); tiled('y', -W, X0, X1, H, M, 1); tiled('x', X1, -W, W, H, M, -1, gaps=((-HF, HF, TOP),)); tiled('x', X0, -W, W, H, M, 1, gaps=((-LH, LH, LT),)); girders((-10.55, -7.68, -4.80), M)
# the two ways through
for s in (-1, 1): wall('y', s * HF, X1, XE, 0, TOP, wood, face=-s); wall('y', s * LH, XW, X0, 0, LT, M['choc'], face=-s)
slab(X1, XE, -HF, HF, 0, M['hex']); slab(X1, XE, -HF, HF, TOP, wood, up=False); slab(XW, X0, -LH, LH, 0, M['hex']); slab(XW, X0, -LH, LH, LT, M['choc'], up=False); chocway(X1, M, -1)
for s in (-1, 1): rockstick('rk', (X0 + .075, s * (LH + .085), .0), (X0 + .075, s * (LH + .085), LT + .02), .062, M, 'rose', turns=6, seg=20)
box('lh', (.20, 2 * LH + .46, .20), (X0 + .095, 0, LT + .115), M['rose'], bevel=.030, grain=False); box('lg', (.215, 2 * LH + .48, .022), (X0 + .095, 0, LT + .060), gold, bevel=.006, grain=False); box('lg', (.215, 2 * LH + .48, .022), (X0 + .095, 0, LT + .170), gold, bevel=.006, grain=False); box('ll', (.15, 2 * LH - .01, .060), (-11.325, 0, LT - .0305), M['gold'], bevel=.010, grain=False)
[sphere('lk', .060, (X0 + .095, s * (LH + .23), LT + .115), M['lemon'], seg=20) for s in (-1, 1)]
# north: a bench for the sherbet, and a counter for the icing
counter(-7.52, -4.86, 2.30, W, .86, M, -1); empty('soda', (-6.02, 2.62, .8605)); counter(-10.62, -8.10, 2.22, W, .90, M, -1); empty('layers', (-9.28, 2.58, .9005))
pipe([(-7.30, 2.90, .86), (-7.30, 2.90, 2.62), (-4.62, 2.90, 2.62), (-4.62, 2.90, 3.3)], .042, M); pipe([(-7.15, 2.86, .86), (-7.15, 2.86, 2.44), (-4.50, 2.86, 2.44), (-4.50, 2.86, .30), (-4.50, 2.96, .30)], .030, M, 'mint'); [dial(-6.72 + .46 * i, 2.845, 2.80, 0, .085, i, M, 6, .07) for i in range(4)]; valve(-7.30, 2.86, 1.62, 0, .062, M); valve(-4.50, 2.83, 1.50, 0, .050, M, 'lemon')
tubes_ = [(-10.52 + .17 * i, c) for i, c in enumerate(('rose', 'white', 'choc', 'mint', 'lemon'))]; shelf(-10.72, -9.66, W - .004, 2.44, M, .24)
def bucket(x, y, z, c, M):
    lathe('bu', [(0, 0), (.066, 0), (.078, .15), (.083, .152), (.083, .160), (.072, .160), (.070, .135), (0, .135)], (x, y, z), M['steel'], seg=26); lathe('bi', [(.071, 0), (.05, .018), (.02, .030), (0, .032)], (x, y, z + .134), M[c], seg=22, smooth=80); lathe('bd', [(.0735, .050), (.0775, .050), (.0805, .105), (.0765, .105)], (x, y, z), M[c], seg=26)
[bucket(-10.58 + .195 * i, 2.86, 2.4405, c, M) for i, c in enumerate(('rose', 'white', 'choc', 'mint', 'lemon'))]
shelf(-9.00, -7.98, W - .004, 2.44, M, .24); [lathe('mo', [(0, 0), (r, 0), (r * 1.15, h), (r * 1.19, h), (r * 1.19, h + .01), (r * 1.10, h + .01), (r * .95, .01), (0, .01)], (-8.84 + dx, 2.86, 2.4405), M['copper'], seg=24) for dx, r, h in ((0, .075, .10), (.22, .060, .14), (.42, .085, .075), (.65, .055, .11))]
# the sugar pan in the middle
KX, KY = -7.62, 0; B_ = M['brick']; M['brick'] = M['hearth']; kettle(KX, KY, M, .58, .92, H - .17); M['brick'] = B_; empty('steam', (KX, KY, .80))
# south: toffee on the wall, and the belt
empty('toffee', (-6.20, -W + .030, 1.44), (0, 0, 180)); BY, BZ = -2.36, .88; rollers(-10.55, -7.86, BY, BZ, .40, M); empty('belt0', (-7.98, BY, BZ)); empty('belt1', (-10.42, BY, BZ))
def cabinet(x, M, face, col, w=.62, dp=.90, h=1.52):
    """A machine at the end of the belt, with a dark hatch for the belt to go through. face is the way the hatch looks, along x."""
    hz0, hz1, hw = BZ - .012, BZ + .30, .225; xf = x + face * w / 2
    box('ma', (w, dp, hz0 - .115), (x, BY, (hz0 - .115) / 2), M[col], bevel=.012, grain=False); box('ma', (w, dp, h - hz1), (x, BY, (h + hz1) / 2), M[col], bevel=.022, grain=False)
    for s in (-1, 1): box('ma', (w, dp / 2 - hw, hz1 - hz0 + .17), (x, BY + s * (hw + (dp / 2 - hw) / 2), (hz0 + hz1) / 2 - .05), M[col], bevel=.008, grain=False)
    box('mi', (.02, 2 * hw, hz1 - hz0 + .12), (x - face * (w / 2 - .06), BY, (hz0 + hz1) / 2 - .05), M['black'], bevel=0, grain=False); box('mz', (.022, 2 * hw + .01, hz1 - hz0 + .14), (x - face * (w / 2 - .0112), BY, (hz0 + hz1) / 2 - .05), M[col], bevel=0, grain=False); box('mb', (w + .03, dp + .03, .09), (x, BY, .045), M['choc'], bevel=.010, grain=False); box('mc', (w + .024, dp + .024, .034), (x, BY, h - .12), gold, bevel=.008, grain=False); box('mc', (w + .020, dp + .020, .026), (x, BY, BZ - .22), gold, bevel=.008, grain=False)
    for s in (-1, 1): box('mg', (.024, .024, hz1 - hz0 + .05), (xf + face * .004, BY + s * (hw + .010), (hz0 + hz1) / 2), gold, bevel=.006, grain=False)
    box('mg', (.024, 2 * hw + .044, .024), (xf + face * .004, BY, hz1 + .012), gold, bevel=.006, grain=False); [box('mk', (.004, .078, .10), (xf - face * .010, BY - .18 + .09 * i, hz1 - .050), M['iron'], bevel=0, grain=False) for i in range(5)]; return BY + dp / 2
yf = cabinet(-7.60, M, -1, 'pink'); lathe('mf', [(0, 0), (.085, 0), (.085, .10), (.28, .36), (.298, .372), (.285, .385), (.265, .372), (0, .20)], (-7.60, BY, 1.515), M['copper'], seg=40, smooth=50); heap(-7.60, BY, 1.515 + .30, .235, .235, .10, 0, M, n=5); dial(-7.74, yf + .002, 1.30, 180, .075, 0, M); dial(-7.50, yf + .002, 1.30, 180, .055, 2, M); valve(-7.60, yf, .46, 180, .075, M, 'mint')
yf = cabinet(-10.82, M, 1, 'mint', .66); dial(-10.72, yf + .002, 1.30, 180, .075, 1, M); box('pr', (.54, .60, .16), (-10.82, BY, 1.598), M['rose'], bevel=.02, grain=False); [cyl('rl', .095, .46, (-10.96 + .28 * i, BY, 1.772), M[c], seg=28, rot=(90, 0, 0), bevel=.006) for i, c in enumerate(('lemon', 'sky'))]; [cyl('rm', .028, .56, (-10.96 + .28 * i, BY, 1.772), M['steel'], seg=14, rot=(90, 0, 0)) for i in (0, 1)]; [box('ra', (.40, .024, .12), (-10.82, BY + s * .262, 1.725), M['iron2'], bevel=.006, grain=False) for s in (-1, 1)]; valve(-10.97, yf, .46, 180, .065, M, 'lemon')
pipe([(-7.60, BY - .12, 3.38), (-7.60, BY - .12, 2.05)], .055, M, 'copper'); pipe([(-7.82, -2.93, .30), (-7.82, -2.93, 2.55), (-10.4, -2.93, 2.55), (-10.4, -2.93, 1.66), (-10.66, -2.93, 1.66)], .034, M, 'mint'); [dial(-9.60 + .55 * i, -2.88, 2.74, 180, .080, (i + 2) % 4, M, -6, .07) for i in range(3)]
note = lambda k, x, z, w=.86: (box('nb', (w + .04, .018, w * .4 + .04), (x, -W + .010, z), gold, bevel=.005, grain=False), plane('np', w, w * .4, (x, -W + .0206, z), M[f'note{k}'], rot=(0, 0, 180))); note(0, -9.15, 1.72, 1.06)
# the corners: churns, sugar, crates of sweets and the bee's perch
churn(-4.52, 1.60, M); churn(-4.56, 1.24, M, .82); crateful(-4.56, -1.30, 84, 1, M, .50, .36); crateful(-10.90, 1.42, 88, 0, M, .44, .34)
def sack(x, y, rot, M, s=1.0):
    O = [lathe('sa', [(0, 0), (.17, 0), (.205, .05), (.215, .20), (.200, .36), (.175, .44), (.190, .47), (.200, .50), (.185, .525), (.155, .52), (.150, .47), (0, .47)], (0, 0, 0), M['sack'], seg=26, smooth=70), lathe('sb', [(.152, 0), (.10, .035), (.04, .055), (0, .058)], (0, 0, .468), M['icing'], seg=22, smooth=80)]; return place('sugar', O, x, y, 0, rot, s)
GX, GY = -4.66, -2.46; crateful_ = [box('gc', (.62, .62, .42), (GX, GY, .21), M['crate'], bevel=.008), box('gc', (.50, .50, .36), (GX + .02, GY - .02, .60), M['crate'], bevel=.008)]
for z, s, h, dx in ((0, .62, .42, 0), (.42, .50, .36, .02)):
    for a in (-1, 1):
        for b in (-1, 1): box('gp', (.050, .050, h - .006), (GX + dx + a * (s / 2 - .018), GY - dx + b * (s / 2 - .018), z + h / 2), M['plank'], bevel=.004)
    for zz in (.035, h - .035):
        for s2 in (-1, 1): box('gq', (s - .08, .016, .060), (GX + dx, GY - dx + s2 * (s / 2 + .003), z + zz), M['plank'], bevel=.003); box('gq', (.016, s - .08, .060), (GX + dx + s2 * (s / 2 + .003), GY - dx, z + zz), M['plank'], bevel=.003)
empty('guide', (GX + .02, GY - .02, .7805), (0, 0, -135))
empty('steps', (X0 + .030, 1.66, 1.56), (0, 0, 90)); advert('x', X0, -1.56, 1.66, 2, M, 1, .50, .68); wallclock('x', X1, 1.72, 2.62, M, -1, .19); advert('x', X1, 1.72, 1.55, 1, M, -1, .56, .76); note_ = plane('ne', 1.00, .40, (X1 - .0206, -1.95, 1.62), M['note1'], rot=(0, 0, -90)); box('nb', (.018, 1.04, .44), (X1 - .010, -1.95, 1.62), gold, bevel=.005, grain=False)
# light
for x, y, p in ((-9.35, 1.7, 16), (-9.35, -1.6, 15), (-6.0, 1.7, 16), (-6.0, -1.6, 16)): opal(x, y, H, M, .120, p, .62, (1, .82, .60))
for a, b in S0: lamp('AREA', ((a + b) / 2, 0, H + .36), (1, .78, .68), 62, 1.1, (0, 0, 0), 2.1)
lamp('AREA', (-7.7, 1.2, H - .25), (1, .90, .78), 14, 1.0, (-20, 0, 0), 2.2); lamp('AREA', (-7.7, -1.2, H - .25), (1, .90, .78), 14, 1.0, (20, 0, 0), 2.2)
finish_room('candy_works', 2048, 192)
