"""Wild West Bank, section 2: Miss Hart's own office, with her desk in the last of the sun and a round steel door as tall as you are."""
from west import *
random.seed(142); reset(); X0, X1, W, H = -11.2, -4.2, W3, 3.05; M = mats(); wood, oak, gold, iron = M['wood'], M['oak'], M['gold'], M['iron']; OH, PW = 2.36, .69
slab(X0, X1, -W, W, 0, M['floor']); slab(X0, X1, -W, W, H, M['pine'], up=False)
for x in (-10.05, -7.70, -5.35): box('bm', (.16, 2 * W, .15), (x, 0, H - .075), wood, bevel=.012)
cowskin(-8.15, .30, 78, M, 1.10)
# south: one wide window over the desk
papered('y', -W, X0, X1, H, M, 1, holes=[(-7.86, -6.34, .98, 2.30)], paper='paper2'); sash(-7.86, -6.34, .98, 2.30, -W, M, 1, letters=False, blind=.16)
box('wt', (7.4, .26, .05), ((X0 + X1) / 2, -W - .29, .92), M['block'], bevel=.006)
# north: the poster board and the trail board
papered('y', W, X0, X1, H, M, -1, paper='paper2'); board('y', W, -7.35, 1.60, 2.04, 1.44, M, -1); empty('wanted', (-7.35, W - .0625, 1.60)); board('y', W, -9.85, 1.60, 1.64, 1.44, M, -1); empty('trail', (-9.85, W - .0625, 1.60))
# east: the way back, in a plain oak frame
papered('x', X1, -W, W, H, M, -1, gaps=[(-PW, PW, OH)], bare=[(-PW - .10, PW + .10)], paper='paper2')
for q in (-1, 1): box('fj', (.050, .12, OH + .004), (X1 - .025, q * (PW + .058), OH / 2), wood, bevel=.010)
box('fh', (.060, 2 * PW + .28, .13), (X1 - .030, 0, OH + .066), wood, bevel=.010); box('fc', (.080, 2 * PW + .36, .030), (X1 - .040, 0, OH + .144), wood, bevel=.008)
# the desk: two banks of drawers, a leather top and a brass lamp
DX, DY, DW, DD, DZ = -7.10, -1.87, 1.78, 1.02, .80; box('dt', (DW + .06, DD + .06, .045), (DX, DY, DZ - .0225), oak, bevel=.014); box('dle', (DW - .12, DD - .12, .0016), (DX, DY, DZ + .0002), M['leather'], bevel=0, grain=False); box('dra', (DW, DD, .10), (DX, DY, DZ - .095), wood, bevel=.005)
for q in (-1, 1):
    x = DX + q * (DW / 2 - .24); box('dp', (.48, DD - .02, .66), (x, DY, .36), wood, bevel=.008); box('dk', (.50, DD, .05), (x, DY, .025), wood, bevel=.008)
    for s in (-1, 1):
        for j in range(3): z = .17 + j * .205; box('dd', (.40, .018, .175), (x, DY + s * (DD / 2 - .004), z), oak, bevel=.006, grain=False); lathe('dh', [(0, 0), (.016, 0), (.009, .010), (.009, .020), (.019, .030), (.017, .040), (0, .044)], (x, DY + s * (DD / 2 + .005), z), gold, seg=16, rot=(-90 * s, 0, 0))
box('dd', (.72, .018, .070), (DX, DY + DD / 2 + .004 - .002, DZ - .095), oak, bevel=.004, grain=False); sphere('dkn', .013, (DX, DY + DD / 2 + .014, DZ - .095), gold, seg=12)
empty('fold', (DX, DY, DZ + .0012), (0, 0, 180))
LX, LY = DX - .76, DY - .36; lathe('la', [(0, .022), (.075, .020), (.085, .010), (.085, 0), (0, 0)][::-1], (LX, LY, DZ), gold, seg=30); cyl('lb', .010, .30, (LX, LY, DZ + .17), gold, seg=14); tube('lc', [(LX, LY, DZ + .31), (LX, LY, DZ + .37), (LX + .05, LY + .03, DZ + .385), (LX + .10, LY + .06, DZ + .36)], .008, gold, seg=3); q = lathe('ls', [(.022, .05), (.060, .045), (.105, .0), (.101, 0), (.058, .040), (.022, .044)], (LX + .10, LY + .06, DZ + .300), M['green'], seg=36); q.visible_shadow = True; s_ = sphere('lg', .030, (LX + .10, LY + .06, DZ + .310), M['milk'], seg=14); s_.visible_shadow = False; lamp('POINT', (LX + .10, LY + .06, DZ + .290), (1, .76, .44), 6, .03)
for i, (w_, c) in enumerate(((.15, 'red'), (.13, 'navy'), (.14, 'green'))): box('bk', (.20, w_, .032), (DX + .78, DY - .32, DZ + .0165 + i * .033), M[c], bevel=.004, rot=(0, 0, 6 - i * 9), grain=False); box('bkp', (.190, w_ - .010, .024), (DX + .783, DY - .32, DZ + .0165 + i * .033), M['bone'], bevel=.001, rot=(0, 0, 6 - i * 9), grain=False)
# her chair, pushed in behind it
chair(DX + .10, -2.50, 180, M)
# south-east: a low cabinet under the list, with a globe and a lantern
box('ca', (1.20, .48, .80), (-4.86, -W + .25, .40), wood, bevel=.008); box('cat', (1.28, .54, .04), (-4.86, -W + .27, .82), oak, bevel=.010); [box('cad', (.54, .016, .60), (-4.86 + q * .29, -W + .495, .42), oak, bevel=.008, grain=False) for q in (-1, 1)]; [box('cap', (.40, .014, .46), (-4.86 + q * .29, -W + .507, .42), wood, bevel=.010, grain=False) for q in (-1, 1)]; [sphere('cak', .016, (-4.86 + q * .06, -W + .518, .46), gold, seg=12) for q in (-1, 1)]
model('Lantern_01', (-5.28, -W + .30, .84), 20, 1.05, budget=6000); model('horse_head', (-4.50, -W + .28, .84), 150, .95, budget=8000); empty('steps', (-4.98, -W + .0015, 1.72), (0, 0, 180))
for i in range(5): box('bks', (.030, .15, .20 - .012 * (i % 3)), (-4.98 + i * .034, -W + .20, .84 + (.20 - .012 * (i % 3)) / 2), M[('red', 'green', 'navy', 'leather', 'red')[i]], bevel=.004, grain=False)
# north-east: somewhere to rock
model('Rockingchair_01', (-4.98, 2.38, -.10), 212, 1.0, budget=9000); box('ste', (.40, .40, .03), (-4.46, 2.72, .58), oak, bevel=.010); cyl('stp', .030, .56, (-4.46, 2.72, .29), wood, seg=16); lathe('stf', [(0, .04), (.05, .04), (.15, .015), (.16, 0), (0, 0)][::-1], (-4.46, 2.72, 0), wood, seg=24); model('vintage_oil_lamp', (-4.46, 2.72, .595), 0, .95, budget=7000)
box('caf', (.030, .58, .72), (X1 - .015, 1.94, 1.66), wood, bevel=.008, grain=False); plane('cam', .50, .625, (X1 - .0308, 1.94, 1.66), M['cameo'], rot=(0, 0, -90)); notice(1, 'x', X1, -1.62, 1.60, M, -1, .46)
# south-west: the stove, with its pipe, and logs
SX, SY = -10.66, -2.42; lathe('sva', [(0, .17), (.20, .17), (.23, .20), (.25, .34), (.26, .55), (.25, .72), (.22, .80), (.25, .82), (.25, .85), (.10, .89), (0, .90)], (SX, SY, 0), iron, seg=36); [box('svl', (.05, .05, .20), (SX + .17 * i, SY + .17 * j, .10), iron, bevel=.008, rot=(8 * j, -8 * i, 0), grain=False) for i in (-1, 1) for j in (-1, 1)]; [lathe('svr', [(.252, -.010), (.266, -.010), (.266, .010), (.252, .010), (.252, -.010)], (SX, SY, z), M['steel'], seg=36) for z in (.30, .76)]
box('svd', (.20, .035, .17), (SX, SY + .250, .50), iron, bevel=.012, grain=False); [box('svg', (.022, .012, .11), (SX - .054 + i * .036, SY + .268, .50), M['ember'], bevel=.003, grain=False) for i in range(4)]; cyl('svp', .062, H - .86, (SX, SY - .10, (H + .88) / 2), iron, seg=22); lathe('svc', [(.064, 0), (.13, 0), (.13, .02), (.064, .03)][::-1], (SX, SY - .10, H - .032), iron, seg=24); box('svh', (.98, .98, .03), (-10.68, -2.48, .015), M['block'], bevel=.006); lamp('POINT', (SX, SY + .34, .48), (1, .42, .12), 5, .06); model('metal_jug', (SX + .02, SY + .08, .893), 40, .9, budget=5000)
for i, (x, z) in enumerate(((-.16, 0), (0, 0), (.16, 0), (-.08, .135), (.08, .135), (0, .27))): cyl('lo', .078, .40, (-10.96, -1.98, .078) if False else (-10.92 + x * .9, -1.96, .080 + z), M['plank'], seg=12, rot=(90, 0, random.uniform(-3, 3)))
# Biscuit's little round table
GX, GY = -9.20, -2.52; lathe('gt', [(0, .70), (.27, .70), (.28, .708), (.28, .718), (.27, .725), (0, .725)], (GX, GY, 0), oak, seg=40); lathe('gl', [(0, .03), (.05, .03), (.16, .022), (.17, .010), (.17, 0), (0, 0)][::-1], (GX, GY, 0), wood, seg=30); lathe('gs', [(.045, .02), (.030, .08), (.024, .30), (.040, .42), (.024, .52), (.05, .69), (.08, .70)], (GX, GY, 0), wood, seg=22); empty('guide', (GX, GY + .02, .7255), (0, 0, 165)); notice(3, 'y', -W, GX - .10, 1.66, M, 1, .46)
# west: the vault
SL = vaultway(X0, M, W, H); slab(SL[1], X0, -.75, .75, -.206, M['dark']); strong('vaultdoor', X0 - .26, 1, M, 1.18, .24); spokes('vaultwheel', X0 - .018, 1, M, .33)
box('vaultplate', (.655, 1.50, .030), (X0 - .3325, 0, -.235), M['dark'], 'move', bevel=.004, grain=False); [box('vpb', (.655, .02, .004), (X0 - .3325, 0, -.3), M['gold'], 'static', bevel=0, grain=False) for _ in ()]
box('vsb', (.045, 1.16, .26), (X0 + .0225, 0, 2.56), wood, bevel=.010, grain=False); model('bull_head', (X0 + .16, -2.02, 1.66), 90, 1.15, budget=9000) if False else None
for q in (-1, 1): box('wb', (.05, .07, .22), (X0 + .025, q * 1.92, 1.86), gold, bevel=.010, grain=False); tube('wa', [(X0 + .05, q * 1.92, 1.84), (X0 + .16, q * 1.92, 1.82), (X0 + .18, q * 1.92, 1.88), (X0 + .18, q * 1.92, 1.95)], .009, gold, seg=3); s_ = sphere('wg', .075, (X0 + .18, q * 1.92, 2.03), M['milk'], seg=22); s_.visible_shadow = False; lathe('wc', [(.030, 0), (.046, .010), (.050, .025), (.044, .025), (.030, .010)], (X0 + .18, q * 1.92, 1.945), gold, seg=20); lamp('POINT', (X0 + .20, q * 1.92, 2.03), (1, .74, .42), 9, .07)
run('x', X0, -W, -1.34, .09, .18, .040, M['block'], 1, .008); run('x', X0, 1.34, W, .09, .18, .040, M['block'], 1, .008); run('x', X0, -W, W, H - .05, .10, .060, wood, 1, .010)
empty('spawn', (-4.9, 0, 0))
for x in (-6.55, -8.90): lampglobe(x, 0, H, M, .48, .125, 24)
heavens('office', 190, 320, -8, 56, 60.0, (1.65, -2.55, 1.62), 3072, 32, 14); street(M, part=(184, 276)); sundown(6.0, 1.2); lamp('AREA', (-7.10, -W - .34, 1.66), (1, .70, .56), 40, 1.6, (82, 0, 0), 1.3)
for x, w_ in ((-7.35, 1.8), (-9.85, 1.4)): lamp('AREA', (x, W - .95, 2.80), (1, .82, .56), 12, w_, (-32, 0, 0), .15)
lamp('AREA', (X0 + 1.15, 0, 2.82), (1, .84, .60), 20, .15, (0, 34, 0), 2.4)
finish_room('west_office', 2048, 192)
