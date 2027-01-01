"""Santa's Workshop, section 1: the toy shop on Christmas Eve, with a doll's house as big as the wall."""
from santa import *
random.seed(151); reset(); X0, X1, W, H = -3.5, 3.5, W3, 3.20; M = mats(); wood, pale, gold = M['wood'], M['pale'], M['gold']
slab(X0, X1, -W, W, 0, M['floor']); slab(X0, X1, -W, W, H, M['roof'], up=False)
for x in (-2.35, -.55, 1.05, 2.62): box('bm', (.15, 2 * W, .17), (x, 0, H - .085), wood, bevel=.014)
WX = (.10, 1.20); WZ = (.98, 2.42)      # the window
papered('y', -W, X0, X1, H, M, 1, holes=[(*WX, *WZ)]); papered('y', W, X0, X1, H, M, -1); papered('x', X1, -W, W, H, M, -1, bare=((-1.02, 1.02),)); FX, MZ = fireside(X1, M, H)
# west: the doll's house
for s in (-1, 1): a, b = sorted((s * santart.FW / 2, s * W)); papered('x', X0, a, b, H, M, 1)
wall('x', X0, -santart.FW / 2, santart.FW / 2, santart.FH, H, M['paper']); wall('x', X0, -santart.FW / 2, santart.FW / 2, DTOP, santart.FH, M['white']); dollhouse(X0, M, H)
# the window, with snow along the sill and the village outside
sash(*WX, *WZ, -W, M, 1, letters=False, blind=0); heavens('shop', 205, 335, -24, 34, px=3072, n=36, m=14); garland([(WX[0] - .14, -W + .09, WZ[0] + .5), (WX[0] - .13, -W + .09, WZ[1] + .17), (WX[1] + .13, -W + .09, WZ[1] + .17), (WX[1] + .14, -W + .09, WZ[0] + .5)], M, .085, seed=4, step=.058, balls=False)
slab(WX[0] - .6, WX[1] + .6, -4.2, -W - .14, WZ[0] - .10, M['fluff']); [sphere('dr', .20, (x, -W - .30, WZ[0] - .13), M['fluff'], seg=16, scale=(1.3, .8, .55)) for x in (WX[0] + .1, WX[0] + .5, WX[1] - .1)]
cane(WX[0] + .16, -W + .030, WZ[0] + .030, M, .20, 10); nutcracker(WX[1] - .17, -W + .028, WZ[0] + .0275, 180, M, .30, 'blue')
# south: the block board, the jobs list, a warm shelf
board('y', -W, -1.50, 1.50, 1.84, 1.44, M, 1); empty('cube', (-1.50, -W + .0625, 1.50), (0, 0, 180)); empty('steps', (1.86, -W + .030, 1.58), (0, 0, 180)); garland([(-2.50, -W + .09, 2.44), (-1.5, -W + .09, 2.44), (-.50, -W + .09, 2.44)], M, .080, sag=.10, seed=8, step=.060)
# south-east: an armchair with somebody in it
def armchair(x, y, rot):
    v = M['velvet']; O = [box('ab', (.66, .62, .16), (0, .02, .29), v, bevel=.030, grain=False), box('as', (.52, .56, .15), (0, -.045, .405), v, bevel=.050, grain=False), box('ak', (.60, .15, .72), (0, .285, .72), v, bevel=.060, rot=(-10, 0, 0), grain=False)]
    for q in (-1, 1): O += [box('aa', (.13, .60, .30), (q * .315, .0, .47), v, bevel=.045, grain=False), cyl('ar', .078, .60, (q * .325, -.002, .615), v, seg=20, rot=(90, 0, 0)), cyl('af', .062, .014, (q * .325, -.308, .615), M['gold'], seg=20, rot=(90, 0, 0)), box('aw', (.11, .17, .44), (q * .285, .235, .83), v, bevel=.045, rot=(-10, 0, 0), grain=False)] + [lathe('al', [(0, 0), (.020, 0), (.028, .03), (.020, .07), (.030, .12), (.030, .22), (0, .22)], (q * .27, p, 0), M['wood'], seg=14) for p in (-.24, .26)]
    for i in range(3):
        for j in range(2): O.append(sphere('ao', .012, (-.15 + i * .15, .205 - .0 + .034 * j, .74 + .19 * j), M['gold'], seg=8))
    return place('armchair', O, x, y, 0, rot, 1.06)
AX_, AY_, AR = 2.72, -2.30, -52; armchair(AX_, AY_, AR); ar = rad(AR); dx, dy = math.sin(ar), -math.cos(ar); elf(AX_ + dx * .00, AY_ + dy * .00, .512, AR, M, lean=16, coat='green', nod=(20, 20), s=.98)
cyl('st', .15, .022, (1.98, -2.66, .52), pale, seg=26); cyl('sl', .016, .50, (1.98, -2.66, .26), wood, seg=12); lathe('sb', [(0, 0), (.13, 0), (.12, .018), (.03, .032), (0, .032)], (1.98, -2.66, 0), wood, seg=22); mug(1.95, -2.63, .531, M, 'blue', 30); cyl('bp', .065, .008, (2.05, -2.72, .535), M['white'], seg=20); [cyl('bk', .024, .008, (2.05 + .022 * math.cos(a), -2.72 + .022 * math.sin(a), .544 + i * .0075), M['muzzle'], seg=12) for i, a in enumerate((0, 2.1, 4.2, 5.2))]
# north: the conveyor bench and the toys on the shelf over it
BX0, BX1, BD, BZ = -2.36, .46, .66, .86; BC = (BX0 + BX1) / 2; box('bt', (BX1 - BX0, BD, .050), (BC, W - BD / 2, BZ - .025), pale, bevel=.010); box('bs', (BX1 - BX0 - .10, BD - .10, .030), (BC, W - BD / 2 + .02, .24), pale, bevel=.005)
for x in (BX0 + .07, BC, BX1 - .07): [box('bl', (.085, .085, BZ - .05), (x, y, (BZ - .05) / 2), wood, bevel=.008) for y in (W - BD + .065, W - .065)]
box('bf', (BX1 - BX0 - .14, .024, .13), (BC, W - BD + .050, BZ - .115), wood, bevel=.004); empty('machine', (BC, W - .365, BZ + .0005), (0, 0, 0))
present(BX0 + .36, W - .32, .2555, .36, .30, .26, 8, 0, M, 'red'); present(BX0 + .80, W - .34, .2555, .28, .28, .20, -14, 2, M, 'gold'); present(BC + .30, W - .32, .2555, .40, .30, .22, 4, 3, M, 'green'); drum(BX1 - .36, W - .33, .2555, M, .13, .15, 20, False, 'blue'); alphabet(BC + .78, W - .30, .2555, M, 4)
SX0, SX1, SZ_ = -2.30, .40, 1.98; box('sh', (SX1 - SX0, .27, .034), ((SX0 + SX1) / 2, W - .135, SZ_), pale, bevel=.007); box('sH', (SX1 - SX0 - .1, .022, .075), ((SX0 + SX1) / 2, W - .24, SZ_ - .050), wood, bevel=.004)
for x in (SX0 + .28, BC, SX1 - .28): extrude('bk', [(0, 0), (.22, 0), (.20, -.035), (.06, -.16), (.03, -.20), (0, -.20)][::-1], .034, (x, W - .001, SZ_ - .018), wood, rot=(90, 0, -90), bevel=.004)
T_ = SZ_ + .0175; train(SX0 + 1.02, W - .135, T_, M, 3, 1, 1.0); teddy(SX0 + .17, W - .115, T_, 8, M, 1.0, 'red'); nutcracker(SX1 - .18, W - .135, T_, 0, M, .46); nutcracker(SX1 - .40, W - .135, T_, 0, M, .40, 'green'); alphabet(SX1 - .86, W - .135, T_, M, 2, .090, ((0, 0, 4), (1, 0, -6), (2, 0, 10), (.5, 1, -8), (1.5, 1, 4))); garland([(SX0 - .05, W - .27, SZ_ - .03), (BC, W - .27, SZ_ - .03), (SX1 + .05, W - .27, SZ_ - .03)], M, .062, sag=.055, seed=12, step=.056, balls=False)
# north-west: the rocking horse. North-east: the tree and everything under it
rocker(-2.93, 2.40, -58, M, .98); christmas_tree(2.62, 2.16, M, 2.72, .80)
for x, y, w, d, h, r, k, rb in ((2.02, 2.62, .34, .30, .24, 20, 0, 'red'), (2.10, 2.02, .26, .22, .18, -24, 2, 'gold'), (2.42, 1.56, .34, .26, .22, 12, 1, 'red'), (2.96, 1.50, .28, .28, .30, -8, 3, 'green'), (1.72, 2.74, .22, .20, .15, 44, 3, 'red')): present(x, y, 0, w, d, h, r, k, M, rb)
teddy(1.72, 2.30, 0, 30, M, 1.25, 'green'); top(2.72, 1.28, 0, M, .9, 24, 30)
# south-west: presents with a robin on them
present(-2.90, -2.30, 0, .66, .62, .42, 6, 0, M, 'gold'); present(-2.92, -2.33, .4205, .48, .46, .32, -12, 2, M, 'red'); p_ = box('pg', (.34, .34, .20), (-2.90, -2.32, .7405 + .10), M['wrap3'], bevel=.006, grain=False); box('pr', (.054, .346, .206), (-2.90, -2.32, .8415), M['green'], bevel=.002, grain=False); box('pr', (.346, .054, .2075), (-2.90, -2.32, .8415), M['green'], bevel=.002, grain=False); empty('guide', (-2.90, -2.32, .9455), (0, 0, 135)); drum(-2.34, -2.66, 0, M, .17, .21, 10)
# the middle: the packing table, and the rug by the fire
TX, TY = -.23, 0; TW, TL, TZ = 1.16, 1.60, .74; box('tt', (TW, TL, .050), (TX, TY, TZ - .025), pale, bevel=.012); box('ta', (TW - .16, TL - .16, .10), (TX, TY, TZ - .10), wood, bevel=.004); [lathe('tl', [(0, 0), (.030, 0), (.040, .03), (.030, .08), (.045, .16), (.050, .40), (.036, .46), (.052, .50), (.052, TZ - .05), (0, TZ - .05)], (TX + a * (TW / 2 - .10), TY + b * (TL / 2 - .10), 0), wood, seg=18) for a in (-1, 1) for b in (-1, 1)]; empty('presents', (TX + .03, TY, TZ + .0005), (0, 0, 90))
box('rgb', (1.84 + .02, 2.72 + .02, .008), (1.62, 0, .004), M['deep'], bevel=.002, grain=False); plane('rg', 2.72, 1.84, (1.62, 0, .0100), M['rug'], rot=(-90, 0, 90))
# over the fire: a picture, candles, a soldier each end and a garland
framed_print('x', FX, 0, 1.86, 0, M, -1); garland([(FX - .20, -1.06, MZ + .035), (FX - .20, 0, MZ + .035), (FX - .20, 1.06, MZ + .035)], M, .065, sag=.0, seed=21, step=.050, balls=False); nutcracker(FX - .06, -.98, MZ + .001, -90, M, .44); nutcracker(FX - .06, .98, MZ + .001, -90, M, .44, 'green')
for y in (-.66, .66): candle(FX - .05, y, MZ + .001, M, .15)
framed_print('y', W, 1.15, 1.72, 2, M, -1, .54, .70); wreath('y', W, 1.15, 2.46, .17, M, -1)
for a, k in ((-2.05, 1),): framed_print('x', X1, a, 1.98, k, M, -1, .50, .65)
fairy([(X0 + .12, -W + .05, H - .20), (-1.4, -W + .05, H - .20), (.65, -W + .05, H - .20), (2.1, -W + .05, H - .20), (X1 - .05, -W + .05, H - .20)], M, seed=1); fairy([(X0 + .12, W - .05, H - .20), (-1.4, W - .05, H - .20), (.60, W - .05, H - .20), (2.1, W - .05, H - .20), (X1 - .05, W - .05, H - .20)], M, seed=2)
empty('spawn', (2.5, 0, 0), (0, 0, 90)); lantern(-.30, 0, H, M, .50, 26); lantern(-2.55, 0, H, M, .42, 15); lantern(1.45, .0, H, M, .42, 13)
lamp('AREA', (-1.5, -1.9, H - .25), (1, .84, .62), 20, .6, (28, 0, 0), .5); lamp('AREA', (-1.0, 1.75, H - .25), (1, .84, .62), 16, .6, (-30, 0, 0), .5); lamp('AREA', (.65, -W - .45, 1.9), (.45, .60, 1), 12, 1.1, (78, 0, 180), 1.2); lamp('POINT', (2.1, 1.5, 1.9), (1, .80, .52), 7, .15); lamp('POINT', (2.0, -1.6, 2.0), (1, .78, .50), 7, .15)
finish_room('santa_shop', 2048, 192)
