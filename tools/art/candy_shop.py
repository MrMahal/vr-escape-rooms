"""The Sweet Factory, section 1: Butterworth's shop, with jars to the ceiling, a bow window on a summer evening and a chocolate door."""
from candy import *
from west import register, wallclock
random.seed(171); reset(); X0, X1, W, H = -3.5, 3.5, W3, 3.30; M = mats(); wood, teal, gold, white = M['wood'], M['teal'], M['gold'], M['white']; R = random.Random(8); HF, TOP = .95, 2.46; X12 = -3.85
slab(X0, X1, -W, W, 0, M['floor']); slab(X0, X1, -W, W, H, M['tin'], up=False)
WX = (.22, 2.28); WZ = (.78, 2.50)
papered('y', W, X0, X1, H, M, -1); papered('y', -W, X0, X1, H, M, 1, holes=[(*WX, *WZ)]); papered('x', X1, -W, W, H, M, -1, bare=((-.62, .62),)); papered('x', X0, -W, W, H, M, 1, gaps=((-HF, HF, TOP),))
for s in (-1, 1): wall('y', s * HF, X12, X0, 0, TOP, wood, face=-s)      # the way through, as far as the middle
slab(X12, X0, -HF, HF, 0, M['floor']); slab(X12, X0, -HF, HF, TOP, wood, up=False); chocway(X0, M, 1); grille(-3.60, 1.89, M)
box('sg', (.050, 2.56, .47), (X0 + .026, 0, 2.86), teal, bevel=.008, grain=False); box('sG', (.040, 2.62, .53), (X0 + .020, 0, 2.86), gold, bevel=.008, grain=False); plane('sn', 2.50, .4423, (X0 + .0525, 0, 2.86), M['sign'], rot=(0, 0, 90))
# north: the long counter, and jars from there to the ceiling
CX0, CX1, CY, CH = -2.52, 1.52, 2.02, .90; counter(CX0, CX1, CY, W, CH, M, -1); empty('labels', (-.85, 2.31, CH + .0005)); J = []
sorts = [R.sample(range(KINDS), KINDS) for _ in range(12)]; SX0, SX1 = X0 + .03, 1.56
for j, z in enumerate((1.92, 2.215, 2.51, 2.805)): shelf(SX0, SX1, W - .004, z, M, .23, ups=0); n = 24; J += [(SX0 + (SX1 - SX0) * (i + .5) / n, W - .122, z + .0005, .088, .232, sorts[j][(i * 5 + j * 3) % 12] if i % 3 else sorts[j][i % 12], -90) for i in range(n)]
for a in (SX0 + .012, (SX0 + SX1) / 2 - .008, SX1 - .012): box('su', (.024, .232, 1.18), (a, W - .117, 2.35), wood, bevel=.003, grain=False)
box('sT', (SX1 - SX0 + .03, .25, .030), ((SX0 + SX1) / 2, W - .127, 3.085), gold, bevel=.008, grain=False)
for z, xs in ((1.30, ((SX0, -1.92), (.34, SX1))), (1.61, ((SX0, -1.92), (.34, SX1)))):
    for a, b in xs: shelf(a, b, W - .004, z, M, .22); n = int((b - a) / .205); J += [(a + (b - a) * (i + .5) / n, W - .118, z + .0005, .086, .226, R.randrange(12), -90) for i in range(n)]
for a, b in ((SX0, -1.92), (.34, SX1)): [box('su', (.022, .222, .92), (q, W - .112, 1.443), wood, bevel=.003, grain=False) for q in (a + .011, b - .011)]
box('sB', (2.22, .012, .84), (-.79, W - .030, 1.44), teal, bevel=.004, grain=False); [box('sb', (.018, .018, .80), (-.79 + q, W - .034, 1.44), gold, bevel=.004, grain=False) for q in (-1.02, 1.02)]
J = [q for q in J if abs(q[0] - (SX0 + SX1) / 2) > .01]; jars(J, M); register(.92, 2.50, CH, 0, M); dish(-2.22, 2.40, CH, .155, M, 1, .15); dish(1.33, 2.30, CH, .120, M, 0, .20, 'pale')
[rockstick('rk', (1.27 + .02 * i, 2.66 + .012 * (i % 3), CH + .006), (1.20 + .05 * i, 2.62 + .05 * (i % 3), CH + .34), .012, M, ('rose', 'mint', 'orange', 'sky')[i % 4]) for i in range(5)]; lathe('rj', [(0, 0), (.055, 0), (.060, .012), (.060, .15), (.064, .155), (.056, .155), (.055, .02), (0, .02)], (1.31, 2.672, CH), M['pale'], seg=24)
# south: the counter for weighing out, and more jars
MX0, MX1, MY = -2.44, .04, -2.25; counter(MX0, MX1, -W, MY, CH, M, 1); empty('mix', (-1.26, -2.56, CH + .0005), (0, 0, 180)); K = []
for z in (2.10, 2.42, 2.74): shelf(X0 + .03, MX1, -W + .004, z, M, .23, 1); n = 16; K += [(X0 + .03 + (MX1 - X0 - .03) * (i + .5) / n, -W + .122, z + .0005, .092, .245, R.randrange(12), 90) for i in range(n)]
for a in (X0 + .042, (X0 + .03 + MX1) / 2, MX1 - .012): box('su', (.022, .232, .97), (a, -W + .117, 2.572), wood, bevel=.003, grain=False)
K = [q for q in K if abs(q[0] - (X0 + .03 + MX1) / 2) > .03]; jars(K, M, lid=('rose', 'gold', 'teal')); box('sT', (MX1 - X0 - .0, .25, .030), ((X0 + .03 + MX1) / 2, -W + .127, 3.06), gold, bevel=.008, grain=False)
# the window, what's in it, and the street
bow_window(*WX, *WZ, -W, M); heavens('shop', 205, 335, -6, 62, px=2560, at=(1.25, -3), n=40, m=26); street(M); z = WZ[0] + .0005
for i, (x, y, k, r, s) in enumerate(((.62, -3.34, 0, .085, .24), (.78, -3.42, 2, .075, .33), (.90, -3.30, 1, .070, .20))): lolly(x, y, z + .03, r, k, M, 6 * i - 6, s)
lathe('lj', [(0, 0), (.15, 0), (.16, .012), (.15, .085), (.158, .095), (.140, .095), (.135, .07), (0, .07)], (.765, -3.36, z), M['pink'], seg=28); heap(.765, -3.36, z + .0705, .134, .134, .022, 3, M)
for i, (dx, dz, k) in enumerate(((-.11, 0, 0), (.11, 0, 1), (0, .2085, 3))): standbox(1.27 + dx, -3.33 - .0 * i, z + dz, .20, k, M, 180)
dish(1.72, -3.34, z, .150, M, 2, .19, 'mint'); dish(1.98, -3.14, z, .105, M, 1, .11)
# south-east: the gumball machine, sugar and a stack of tins
gumballs(2.86, -2.56, 152, M); sack_ = [(2.56, -1.98, .0)]
def sugar(x, y, rot, M, s=1.0):
    """A sack of sugar with its neck rolled back."""
    O = [lathe('sa', [(0, 0), (.17, 0), (.205, .05), (.215, .20), (.200, .36), (.175, .44), (.190, .47), (.200, .50), (.185, .525), (.155, .52), (.150, .47), (0, .47)], (0, 0, 0), M['sack'], seg=26, smooth=70), lathe('sb', [(.152, 0), (.10, .035), (.04, .055), (0, .058)], (0, 0, .468), M['icing'], seg=22, smooth=80)]; o = place('sugar', O, x, y, 0, rot, s); o.scale = (1.05, .92, 1); bpy.context.view_layer.update(); return o
sugar(3.14, -1.86, 20, M)
# north-east: a cabinet of boxes
QX0, QX1, QD = 1.74, 3.30, .42; cq = (QX0 + QX1) / 2; box('qb', (QX1 - QX0, QD, .80), (cq, W - QD / 2, .40), teal, bevel=.006, grain=False); box('qt', (QX1 - QX0 + .05, QD + .03, .034), (cq, W - QD / 2 - .012, .817), M['marble'], bevel=.008); [box('qd', (.72, .018, .56), (cq + q * .385, W - QD - .008, .44), teal, bevel=.008, grain=False) for q in (-1, 1)]; [sphere('qk', .016, (cq + q * .06, W - QD - .030, .48), gold, seg=12) for q in (-1, 1)]; box('qp', (QX1 - QX0 + .01, .018, .09), (cq, W - QD - .006, .045), M['choc'], bevel=.004, grain=False)
for q in (QX0 + .016, QX1 - .016): box('qs', (.032, .30, 1.72), (q, W - .152, 1.694), wood, bevel=.004, grain=False)
box('qk', (QX1 - QX0 - .03, .012, 1.70), (cq, W - .028, 1.69), M['pale'], bevel=0, grain=False); box('qT', (QX1 - QX0 + .07, .35, .055), (cq, W - .176, 2.575), wood, bevel=.012, grain=False); box('qG', (QX1 - QX0 + .09, .37, .016), (cq, W - .184, 2.610), gold, bevel=.005, grain=False)
for z in (1.27, 1.70, 2.12): box('qh', (QX1 - QX0 - .06, .27, .022), (cq, W - .168, z), wood, bevel=.003, grain=False); box('ql', (QX1 - QX0 - .06, .008, .030), (cq, W - .306, z), gold, bevel=.002, grain=False)
for z, L in ((.8345, ((-.55, .27, 2, 0), (-.20, .27, 0, 0), (.16, .27, 1, 0), (.52, .27, 3, 0))), (1.2815, ((-.52, .25, 1, 0), (-.18, .25, 3, 0), (.17, .25, 2, 0), (.52, .25, 0, 0))), (1.7115, ((-.52, .25, 3, 0), (-.17, .25, 2, 0), (.18, .25, 0, 0), (.53, .25, 1, 0))), (2.1315, ((-.50, .24, 0, 0), (-.16, .24, 1, 0), (.18, .24, 3, 0), (.52, .24, 2, 0)))):
    for dx, s, k, r in L: standbox(cq + dx, W - .135, z, s, k, M, r)
[chocbox(cq + dx, W - .30, .8345 + dz, .15, r, k, M) for dx, dz, r, k in ((-.60, 0, 12, 1), (-.58, .034, -8, 0), (.62, 0, -10, 2))]
# east: the door, a clock and two posters
shopdoor(X1, M); wallclock('x', X1, 1.80, 2.30, M, -1, .19); advert('x', X1, 1.28, 1.58, 2, M, -1); advert('x', X1, -1.20, 1.66, 0, M, -1)
# west, either side of the chocolate: the order book, and a poster over the bee's tins
empty('steps', (X0 + .030, 1.60, 1.60), (0, 0, 90)); advert('x', X0, -1.66, 1.62, 1, M, 1)
GX, GY = -2.95, -2.30
def tinbox(x, y, z, w, d, h, rot, c, M, lid='gold'):
    O = [box('tb', (w, d, h), (0, 0, h / 2), M[c], bevel=.018, grain=False), box('tl', (w + .012, d + .012, h * .22), (0, 0, h * .90), M[lid], bevel=.012, grain=False), box('tp', (w * .62, d + .006, h * .40), (0, 0, h * .42), M['cream'], bevel=.004, grain=False), box('tp', (w + .006, d * .62, h * .40), (0, 0, h * .42), M['cream'], bevel=.004, grain=False)]; return place('tinbox', O, x, y, z, rot)
tinbox(GX, GY, 0, .54, .54, .38, 8, 'rose', M); tinbox(GX + .01, GY - .01, .3845, .44, .44, .30, -10, 'mint', M); tinbox(GX, GY, .6885, .34, .34, .24, 14, 'lemon', M, 'rose'); empty('guide', (GX, GY, .6885 + .2435), (0, 0, 135))
# the middle: the island with the sweet tray
TX = -.23; TW, TL, TZ = 1.16, 1.60, .74; box('tt', (TW, TL, .040), (TX, 0, TZ - .020), M['marble'], bevel=.010); box('tg', (TW - .06, TL - .06, .022), (TX, 0, TZ - .050), gold, bevel=.006, grain=False); box('ta', (TW - .14, TL - .14, TZ - .06), (TX, 0, (TZ - .06) / 2), teal, bevel=.006, grain=False); box('tk', (TW - .11, TL - .11, .09), (TX, 0, .045), M['choc'], bevel=.006, grain=False)
for s in (-1, 1):
    for i in range(3): y = (i - 1) * .47; box('tp', (.014, .36, .44), (TX + s * ((TW - .14) / 2 + .003), y, .38), teal, bevel=.006, grain=False); [box('tm', (.016, .38, .012), (TX + s * ((TW - .14) / 2 + .004), y, .38 + q * .225), gold, bevel=.004, grain=False) for q in (-1, 1)]; [box('tm', (.0155, .012, .44), (TX + s * ((TW - .14) / 2 + .004), y + q * .185, .38), gold, bevel=.004, grain=False) for q in (-1, 1)]
    for i in range(2): x = TX + (i - .5) * .48; box('tp', (.36, .014, .44), (x, s * ((TL - .14) / 2 + .003), .38), teal, bevel=.006, grain=False); [box('tm', (.38, .016, .012), (x, s * ((TL - .14) / 2 + .004), .38 + q * .225), gold, bevel=.004, grain=False) for q in (-1, 1)]; [box('tm', (.012, .0155, .44), (x + q * .185, s * ((TL - .14) / 2 + .004), .38), gold, bevel=.004, grain=False) for q in (-1, 1)]
empty('tray', (TX + .03, 0, TZ + .0005), (0, 0, 90)); empty('spawn', (2.5, 0, 0), (0, 0, 90))
# lamps, flags and light
for x, y, p in ((-.25, 0, 30), (-2.35, 0, 16), (1.75, 0, 18)): opal(x, y, H, M, .135, p, .46, (1, .80, .56))
for y in (-1.5, 1.5): bunting((X0 + .06, y, 3.20), (X1 - .06, y, 3.20), M, 26, .26, .15)
lamp('AREA', (-1.0, -1.7, H - .22), (1, .88, .74), 24, .7, (20, 0, 0), 1.8); lamp('AREA', (-.9, 1.6, H - .22), (1, .88, .74), 26, .7, (-22, 0, 0), 2.6); lamp('AREA', (1.25, -W - .75, 2.1), (1, .66, .50), 42, 1.7, (70, 0, 180), 1.5); lamp('POINT', (2.5, 1.5, 2.3), (1, .84, .64), 8, .15); lamp('POINT', (2.7, -1.5, 2.4), (1, .84, .64), 7, .15)
finish_room('candy_shop', 2048, 192)
