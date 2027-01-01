"""The Victorian Detective, section 1: Miss Finch's study, with a fire, a bow window on a foggy street, a toy traffic jam and a long rail of coats."""
from sleuth import *
_lamp = lamp
def lamp(k, at, col, power, *a, **q): return _lamp(k, at, col, power * 1.9, *a, **q)
import airship; airship.lamp = lamp
random.seed(191); reset(); X0, X1, W, H = -3.5, 3.5, W3, 3.30; M = mats(); wood, gold, iron = M['wood'], M['gold'], M['iron']; R = random.Random(6); HF, TOP = .85, 2.20; XM = -3.85
slab(X0, X1, -W, W, 0, M['floor']); slab(X0, X1, -W, W, H, M['plaster'], up=False)
WY = (-.98, .98); WZ = (.60, 2.56); BX0, BX1, BY = -.98, 1.38, 2.44; CX = (BX0 + BX1) / 2
papered('y', W, X0, X1, H, M, -1, gaps=((BX0, BX1, H),)); papered('y', -W, X0, X1, H, M, 1, bare=((-3.24, -1.46),)); papered('x', X0, -W, W, H, M, 1, gaps=((-HF, HF, TOP),)); papered('x', X1, -W, W, H, M, -1, holes=[(*WY, *WZ)])
# the chimney breast, fire and shelf
papered('y', BY, BX0, BX1, H, M, -1, gaps=((CX - .80, CX + .80, 1.20),))
for x, f in ((BX0, -1), (BX1, 1)):
    wall('x', x, BY, W, 0, H, M['paper'], face=f); a = BY - .0
    for z, h, d, k in ((H - .035, .07, .090, 'wood'), (H - .095, .05, .055, 'wood'), (H - .135, .020, .030, 'gold')): box('cv', (d, W - BY + d, h), (x + f * d / 2, (BY - d + W) / 2, z), M[k], bevel=.004, grain=False)
    for z, h, d in ((.09, .18, .035), (.98, .05, .05), (.91, .09, .024)): box('sk', (d, W - BY + d, h), (x + f * d / 2, (BY - d + W) / 2, z), wood, bevel=.004, grain=False)
    box('sp', (.008, W - BY, .78), (x + f * .004, (BY + W) / 2, .55), wood, bevel=0, grain=False); box('sq', (.026, W - BY - .10, .56), (x + f * .013, (BY + W) / 2 + .01, .54), wood, bevel=.008, grain=False)
MZ = fireside(CX, BY, M); empty('mantel', (CX, BY - .165, MZ + .0002)); empty('photo', (CX, BY - .0250, MZ + .83))
# the window, the seat in it, and the street
turned(lambda: bow_window(WY[0], WY[1], WZ[0], WZ[1], 0, M, d=.15, out=.52), X1, 0, 90); street(M); lamppost(5.45, -2.35, GY, M, h=3.05)
for z, h, d in ((.09, .18, .035), (WZ[0] - .075, .05, .030)): box('us', (d, 1.96, h), (X1 - d / 2, 0, z), wood, bevel=.004, grain=False)
box('ub', (.008, 1.96, WZ[0] - .23), (X1 - .004, 0, .18 + (WZ[0] - .28) / 2), wood, bevel=0, grain=False); [box('uf', (.024, .56, WZ[0] - .34), (X1 - .012, q * .645, .18 + (WZ[0] - .28) / 2), wood, bevel=.010, grain=False) for q in (-1, 0, 1)]
box('cu', (.50, 1.42, .085), (X1 + .27, 0, WZ[0] + .0425), M['velvet'], bevel=.028, grain=False); [box('cq', (.11, .36, .34), (X1 + .30, q * .50, WZ[0] + .235), M['blue' if q > 0 else 'cork'], bevel=.05, rot=(q * 12, -16, 0), grain=False) for q in (-1, 1)]
drape(WY[0] - .46, WY[0] + .02, X1 - .135, .03, 2.86, 1, M); drape(WY[1] - .02, WY[1] + .46, X1 - .135, .03, 2.86, 2, M); cyl('rd', .017, 3.16, (X1 - .135, 0, 2.885), gold, rot=(90, 0, 0), seg=14); [sphere('rb', .038, (X1 - .135, q * 1.60, 2.885), gold, seg=16) for q in (-1, 1)]; [box('rc', (.13, .020, .030), (X1 - .065, q * 1.52, 2.885), gold, bevel=.004, grain=False) for q in (-1, 1)]
# south: the big board, books, and a map over the desk
empty('alibi', (.24, -W + .0250, 1.715), (0, 0, 180)); turned(lambda: bookcase('case', 0, 0, 1.70, wood, M['books'], seed=11, shelves=6), -2.35, -W + .004, 90)
mx, mz, mw = 2.60, 1.80, 1.50; mh = mw * 1456 / 2048; framed('y', -W, mx, mz, mw, mh, 'map', M, 1, edge='gold'); PX = lambda u, v: (mx + (.5 - u) * mw, -W + .0385, mz + (.5 - v) * mh); pins = [PX(*q) for q in ((.20, .24), (.36, .30), (.52, .22), (.72, .36), (.66, .62), (.46, .80), (.28, .58), (.86, .50))]
for p in pins: sphere('mp', .010, (p[0], p[1] + .009, p[2]), M['red'], seg=12)
for a, b in zip(pins, pins[1:-1] + [pins[0]]): tube('mt', [tuple(Vector(a).lerp(Vector(b), t) + Vector((0, .010, -.008 * 4 * t * (1 - t)))) for t in np.linspace(0, 1, 6)], .0021, M['thread'], seg=1)
dx, dy, dz = 2.62, -2.455, .765; box('dt', (1.50, .66, .040), (dx, dy, dz - .020), wood, bevel=.010); box('dl', (1.26, .46, .005), (dx, dy + .02, dz + .0012), M['teal'], bevel=.001, grain=False)
for s in (-1, 1):
    box('dp', (.40, .58, .68), (dx + s * .51, dy, .385), wood, bevel=.006, grain=False); box('db', (.43, .61, .06), (dx + s * .51, dy, .030), wood, bevel=.008, grain=False)
    for k in range(3): box('dr', (.34, .018, .175), (dx + s * .51, dy + .296, .18 + k * .215), M['oak'], bevel=.006, grain=False); sphere('dk', .014, (dx + s * .51, dy + .316, .18 + k * .215), gold, seg=12)
box('dm', (.64, .020, .12), (dx, dy + .24, .665), wood, bevel=.004, grain=False)
model('vintage_microscope', (dx - .50, dy - .06, dz), 200, 1.0, budget=14000); model('magnifying_glass_01', (dx + .02, dy + .09, dz + .004), 30, 1.0, budget=3000); model('vintage_oil_lamp', (dx + .50, dy - .12, dz), 0, .68, budget=9000, drop=('flame',)); sphere('df', .021, (dx + .50, dy - .12, dz + .335), M['glow'], seg=12, scale=(1, 1, 1.9))
for i, (a, b, r, k) in enumerate(((-.20, .06, 12, 7), (.20, -.04, -9, 4), (.02, -.08, 3, 5))): plane('ds', .17, .2125, (dx + a, dy + b, dz + .0052 + .0011 * i), M['papers'], rot=(-90, 0, 180 + r), uv=CELL(k))
# north-east: two fireside chairs, and what's pinned up over one of them
AX0, AY0, AR = 2.56, 1.78, -56; armchair(AX0, AY0, AR, M, 'velvet'); empty('guide', (AX0 + .05 * math.sin(rad(AR)), AY0 - .05 * math.cos(rad(AR)), .512), (0, 0, AR)); armchair(2.94, -1.56, -118, M, 'blue')
bx, bz, bw, bh = 2.52, 1.86, 1.66, 1.16; box('bb', (bw, .022, bh), (bx, W - .020, bz), M['cork'], bevel=.002, grain=False)
for q in (-1, 1): box('bf', (bw + .09, .040, .050), (bx, W - .0205, bz + q * (bh / 2 + .020)), wood, bevel=.008, grain=False); box('bf', (.050, .0385, bh + .02), (bx + q * (bw / 2 + .020), W - .0200, bz), wood, bevel=.008, grain=False)
yb = W - .0310; N_ = [pinned(bx + a, yb, bz + c, k, M, s, t, l) for a, c, k, s, t, l in ((-.56, .20, 0, .42, -3, 0), (-.10, .28, 1, .32, 4, 0), (.27, .24, 4, .30, -5, .0012), (.62, .30, 6, .30, 3, 0), (-.20, -.27, 3, .36, -2, 0), (.22, -.30, 2, .33, 5, .0012), (.60, -.24, 5, .34, -4, 0))]
for a, b in ((0, 1), (1, 3), (1, 4), (3, 5), (5, 6), (2, 4), (0, 4)): thread(N_[a], N_[b], M)
# north-west: the table with the toy street on it, and a picture of the real one
tx, ty, tz = -2.985, 2.0, .74; box('tt', (.94, 1.50, .040), (tx, ty, tz - .020), wood, bevel=.010); box('ta', (.80, 1.34, .085), (tx, ty, tz - .0825), M['oak'], bevel=.005, grain=False); [lathe('tl', [(0, 0), (.030, 0), (.036, .03), (.022, .07), (.034, .16), (.026, .30), (.038, .50), (.038, tz - .12), (0, tz - .12)], (tx + a * .37, ty + b * .64, 0), wood, seg=18) for a in (-1, 1) for b in (-1, 1)]; empty('jam', (tx, ty, tz + .0004), (0, 0, 90)); M['oil'] = picture('sluoil', f'{G}/mus_oil_dusk.png', .5); framed('x', X0, 2.21, 1.84, .92, .58, 'oil', M, 1)
# west: the coats, the hats over them, and the way through behind
RZ = 2.062; RX = -3.20; cyl('cr', .0125, 2.98, (RX, 0, RZ), gold, rot=(90, 0, 0), seg=14); empty('coats', (RX, 0, RZ + .0185), (0, 0, 0)); [sphere('cb', .028, (RX, q * 1.495, RZ), gold, seg=14) for q in (-1, 1)]
for q in (-1, 1): box('cw', (.30, .024, .030), (X0 + .150, q * 1.45, RZ), gold, bevel=.004, grain=False); lathe('cp', [(0, 0), (.055, 0), (.050, .012), (.020, .018), (0, .018)], (X0, q * 1.45, RZ), gold, seg=20, rot=(0, 90, 0))
SZ_ = 2.385; box('hs', (.36, 3.16, .032), (X0 + .182, 0, SZ_ - .016), wood, bevel=.006); box('hf', (.018, 3.16, .070), (X0 + .353, 0, SZ_ - .040), wood, bevel=.005, grain=False)
for q in (-1.42, -.95, .95, 1.42): extrude('hb', [(0, 0), (.30, 0), (.28, -.030), (.10, -.085), (.035, -.20), (0, -.21)], .030, (X0, q, SZ_ - .0325), wood, rot=(90, 0, 0), bevel=.004)
for f, y, r, a in ((topper, -1.28, 10, {}), (bowler, -.86, 30, {}), (stalker, -.42, 76, {}), (topper, .02, -14, dict(mat='grey', band='navy')), (bowler, .46, 0, dict(mat='brown')), (stalker, .90, 104, {}), (topper, 1.30, 24, dict(band='teal'))): f(X0 + .185, y, SZ_ + .0005, r, M, **a)
door_ = [box('sd', (.044, 1.80, TOP + .035), (-3.620, 0, (TOP + .035) / 2 + .003), wood, 'move', bevel=.003, grain=False)]
for i in range(3):
    for z, h in ((.52, .74), (1.55, 1.04)): door_ += [box('sf', (.020, .46, h), (-3.599, (i - 1) * .565, z), M['oak'], 'move', bevel=.008, grain=False), box('sg', (.026, .37, h - .10), (-3.598, (i - 1) * .565, z), wood, 'move', bevel=.012, grain=False)]
d = join('studydoor', door_, 'move', (-3.620, 0, 0)); d.visible_shadow = False
for s in (-1, 1):
    box('jb', (.085, .030, TOP), (-3.5425, s * (HF + .015), TOP / 2), wood, bevel=.002, grain=False); box('ja', (.030, .150, TOP + .115), (X0 + .015, s * (HF + .0750), (TOP + .115) / 2), wood, bevel=.006, grain=False); wall('y', s * HF, XM, -3.655, 0, TOP, M['brick'], face=-s); box('jc', (.012, .030, TOP), (-3.655, s * (HF + .0142), TOP / 2), wood, bevel=0, grain=False)
box('jh', (.085, 2 * HF + .06, .030), (-3.5425, 0, TOP + .015), wood, bevel=.002, grain=False); box('ji', (.030, 2 * HF, .115), (X0 + .015, 0, TOP + .0575), wood, bevel=.006, grain=False); slab(XM, -3.649, -HF, HF, TOP, wood, up=False); slab(XM, X0, -HF, HF, 0, M['boards'])
pk = M['black']; [q.__setitem__('nobake', 1) for q in (wall('x', -3.588, -2.74, -HF - .03, 0, TOP + .05, pk, face=-1), wall('x', -3.6615, -2.74, -HF - .03, 0, TOP + .05, pk, face=1), wall('y', HF + .031, -3.661, -3.585, 0, TOP + .05, pk, face=-1), slab(-3.661, -3.585, -2.74, HF + .03, TOP + .049, pk, up=False))]
empty('steps', (X0 + .0250, -2.06, 1.62), (0, 0, 90)); lathe('us', [(0, .01), (.100, .01), (.110, 0), (.120, .02), (.112, .10), (.118, .44), (.130, .47), (.122, .48), (.108, .44), (.102, .06), (0, .05)], (-3.27, -1.56, 0), M['teal'], seg=26)
for i, (a, c) in enumerate(((20, 'felt'), (150, 'red'), (265, 'navy'))): brolly((-3.27 + .03 * math.cos(rad(a)), -1.56 + .03 * math.sin(rad(a)), .065), (-3.27 + .125 * math.cos(rad(a)), -1.56 + .125 * math.sin(rad(a)), .82), M, c)
# the middle, the ceiling and the light
plane('rug', 3.62, 3.62 * 1400 / 2048, (.15, -.20, .0045), M['rug'], rot=(-90, 0, 0)); empty('spawn', (2.3, -.1, 0), (0, 0, 90))
lathe('ro', [(0, .030), (.10, .028), (.16, .016), (.30, .014), (.34, 0), (0, 0)][::-1], (.2, 0, H - .030), M['plaster'], seg=40)
for x, y, p in ((.2, 0, 30), (-2.2, 0, 18), (2.3, 0, 15)): opal(x, y, H - (.028 if x == .2 else 0), M, .13, p, .42, (1, .78, .50))
bracket('y', W, -1.45, 1.92, -1, M, .070, 7); bracket('y', -W, 1.70, 2.52, 1, M, .065, 5)
lamp('AREA', (CX, BY - .12, .42), (1, .46, .16), 60, .5, (90, 0, 180), .34); lamp('POINT', (CX, BY + .10, .42), (1, .42, .13), 8, .10); lamp('POINT', (CX, BY - .62, .55), (1, .50, .20), 15, .18); lamp('AREA', (X1 + 1.25, 0, 1.75), (.46, .62, 1), 70, 1.7, (0, 82, 0), 1.8); lamp('POINT', (dx + .50, dy - .02, dz + .48), (1, .66, .34), 5, .06); lamp('AREA', (.24, -1.0, H - .25), (1, .84, .64), 20, .8, (24, 0, 0), 2.2); lamp('AREA', (-2.3, 1.3, H - .25), (1, .84, .64), 11, .5, (-20, 10, 0), 1.0); lamp('POINT', (2.5, 1.0, 2.5), (1, .80, .56), 6, .15); lamp('POINT', (-2.3, -1.5, 2.3), (1, .80, .56), 6, .15); lamp('POINT', (-3.72, 0, 1.6), (1, .74, .44), 1.2, .10)
finish_room('sleuth_study', 2048, 192)
