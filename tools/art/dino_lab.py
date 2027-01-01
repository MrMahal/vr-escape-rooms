"""Dinosaur Island, section 2: the hatchery, all bamboo and warm lamps, with the little ones asleep in their tanks."""
from dino import *
random.seed(202); reset(); X0, X1, W, H = -11.2, -4.2, W3, 3.3; M = mats(); HF, TOP = .95, 2.46; LH, LT = .85, 2.30; XE, XW = -3.85, -11.55; R = random.Random(7); CX = (X0 + X1) / 2
slab(X0, X1, -W, W, 0, M['stone']); slab(X0, X1, -W, W, H, M['boards'], up=False)
TA, TB, TZ = (-10.85, -8.95), (-6.45, -4.55), (.78, 1.98)
canewall('y', W, X0, X1, H, M, -1); canewall('y', -W, X0, X1, H, M, 1, [(*TA, *TZ), (*TB, *TZ)]); canewall('x', X1, -W, W, H, M, -1, [(-HF, HF, -1, TOP)]); canewall('x', X0, -W, W, H, M, 1, [(-LH, LH, -1, LT)])
through(X1, XE, HF, TOP, M, -1, 'stone'); doorcase(X1, HF, TOP, M, -1); through(X0, XW, LH, LT, M, 1, 'stone'); bambooGate(-11.375, LH, LT, M)
for s in (-1, 1): cane(X0 + .085, s * (LH + .085), 0, LT + .24, .080, M, 'gp', ph=.3); lash(X0 + .085, s * (LH + .085), LT + .11, .080, M, n=5)
log('gt', (X0 + .085, -LH - .40, LT + .11), (X0 + .085, LH + .40, LT + .11), .085, M['cane'], 18)
for x in (-10.0, -7.7, -5.4): log('rf', (x, -W + .01, H - .085), (x, W - .01, H - .085), .075, M['cane'], 16); [lash(x, s * 1.9, H - .085, .075, M, 'y', 4) for s in (-1, 1)]
for y in (-1.5, 1.5): log('rf', (X0 + .01, y, H - .205), (X1 - .01, y, H - .205), .045, M['cane'], 14)
# south: two tanks of sleepers, and the eggs on their table between
tank(*TA, *TZ, -W, 1, M, seed=3, who=(('horn', -10.35, .125, 160), ('duck', -9.45, .125, 20))); tank(*TB, *TZ, -W, 1, M, seed=9, who=(('plate', -5.95, .125, 190), ('long', -5.05, .085, 150)))
notice('y', -W, (TA[0] + TA[1]) / 2, 2.34, 1, M, 1, .80); notice('y', -W, (TB[0] + TB[1]) / 2, 2.34, 0, M, 1, .80)
for (a, b) in (TA, TB): bench(a + .05, b - .05, -W + .02, -W + .44, .62, M, 1)
for i in range(4): bottle(-10.55 + .13 * i, -W + .24, .62, M, .95)
bucket(-9.28, -W + .24, .315, M, 'teal', .85); bucket(-9.85, -W + .24, .315, M, 'steel', .85); bucket(-5.2, -W + .24, .315, M, 'yellow', .85); [egg('eg', -6.15 + .17 * i, -W + .22, .62 + .088, .072, M, (0, 0, 70 * i)) for i in range(3)]; [lathe('ec', [(.030, 0), (.056, 0), (.050, .030), (.040, .030), (.028, .006)], (-6.15 + .17 * i, -W + .22, .6205), M['brass'], seg=18) for i in range(3)]
EX, EY, EH = -7.70, -1.72, .80; cx_ = [(-.60, -.56), (.60, -.56), (-.60, .56), (.60, .56)]
for dx, dy in cx_: cane(EX + dx, EY + dy, 0, EH - .05, .045, M, ph=dx + dy)
box('et', (1.36, 1.28, .05), (EX, EY, EH - .025), M['wood'], bevel=.010); [log('eb', (EX - .62, EY + s * .56, .26), (EX + .62, EY + s * .56, .26), .030, M['cane']) for s in (-1, 1)]; [log('eb', (EX + s * .60, EY - .58, .26), (EX + s * .60, EY + .58, .26), .030, M['cane']) for s in (-1, 1)]; empty('eggs', (EX, EY, EH + .0005), (0, 0, 180))
for dx in (-.42, .42): cyl('wf', .007, H - .30 - 2.18, (EX + dx, EY - .05, (H - .30 + 2.18) / 2), M['black'], seg=6); lathe('wl', [(.03, .16), (.05, .15), (.13, .05), (.16, 0), (.150, 0), (.120, .04), (.03, .12)], (EX + dx, EY - .05, 2.03), M['red'], seg=34); cyl('wb', .085, .014, (EX + dx, EY - .05, 2.055), M['warm'], seg=24); lamp('POINT', (EX + dx, EY - .05, 1.92), (1, .66, .36), 20, .16)
log('wr', (EX - .62, EY - .05, H - .275), (EX + .62, EY - .05, H - .275), .025, M['cane'])
# north: a light box for the glass plates, a workbench, and the fence board
empty('xray', (-9.55, W - .100, 1.58)); empty('fence', (-5.72, W - .100, 1.56)); bench(-8.32, -6.98, 2.46, W - .05, .86, M, -1); model('vintage_microscope', (-8.02, 2.70, .86), 200, 1.0) if os.path.isdir(f'{ASSETS}/models/vintage_microscope') else None
model('binder_notebook', (-7.55, 2.68, .862), 12, 1.0, budget=1500); bottle(-7.18, 2.78, .86, M); [lathe('dj', [(0, 0), (.044, 0), (.048, .01), (.048, .14), (.032, .16), (.032, .175), (0, .175)], (-7.22 + .0 * i, 2.60 - .0 * i, .86), M['teal'], seg=20) for i in range(1)]
for z in (1.50, 1.86): box('sh', (1.30, .24, .030), (-7.65, W - .165, z), M['wood'], bevel=.006); [log('sk', (-7.65 + s * .55, W - .08, z - .16), (-7.65 + s * .55, W - .26, z - .018), .014, M['cane'], 8) for s in (-1, 1)]
for i in range(6): z = 1.515; x = -8.17 + .205 * i; (egg('eg', x, W - .165, z + .092, .074, M, (R.uniform(-10, 10), 0, 50 * i)), lathe('ec', [(.030, 0), (.058, 0), (.050, .032), (.041, .032), (.028, .006)], (x, W - .165, z + .0005), M['node'], seg=18)) if i != 3 else ammonite(x, W - .165, z + .088, .085, M, (80, 0, 5), 'red', 2.6, 9)
for i in range(8): x = -8.18 + .15 * i; h = .20 + .02 * (i % 3); box('bk', (.036 + .008 * (i % 2), .17, h), (x if i < 5 else x + .06, W - .17, 1.8755 + h / 2), M[('green', 'red', 'teal', 'yellow', 'cream')[i % 5]], bevel=.004, grain=False)
piece('fern_02', 'b', (-7.10, W - .17, 1.8755), 40, .30, 900)
# east and west: food, buckets, posters
sackful(-4.62, 2.52, 20, M, 1.05); sackful(-5.02, 2.66, 80, M, .85) if 0 else None; crate(-4.60, 1.98, .52, .46, .42, M, 92); bucket(-4.62, 1.50, 0, M, 'teal'); poster('x', X1 - .094, 1.95, 1.62, 1, M, -1, 1.0); poster('x', X1 - .094, -1.95, 1.62, 2, M, -1, 1.0); sackful(-4.60, -1.52, 200, M, .95); bucket(-4.62, -2.02, 0, M, 'yellow', .9)
empty('steps', (X0 + .100, -1.98, 1.60), (0, 0, 90)); empty('guide', (-10.50, -2.18, 0), (0, 0, 40)) if 0 else empty('guide', (-10.62, 1.72, 0), (0, 0, -62)); poster('x', X0 + .094, 1.98, 1.66, 0, M, 1, 1.0)
lathe('hb', [(0, 0), (.16, .03), (.24, .12), (.26, .20), (.25, .20), (.15, .10), (0, .09)], (-10.0, 1.5, 2.36), M['cane'], seg=28); [tube('hr', [(-10.0 + .25 * math.cos(a), 1.5 + .25 * math.sin(a), 2.56), (-10.0, 1.5, H - .24)], .006, M['rope'], seg=5) for a in (0, 2.09, 4.19)]; plants([('fern', -10.0, 1.5, .85, 2.44)], 8)
for x, y in ((-10.78, 2.58), (-10.80, -2.56)): lathe('tb', [(0, 0), (.18, 0), (.21, .03), (.24, .36), (.255, .37), (.255, .40), (.22, .40), (.21, .36), (0, .35)], (x, y, 0), M['teal'], seg=30)
plants([('cala', -10.78, 2.58, 1.3, .345), ('fern', -10.78, 2.58, 1.3, .345), ('anth', -10.80, -2.56, 1.25, .345), ('fern', -10.80, -2.56, 1.3, .345)], 12)
for x, y in ((-5.4, 1.5), (-6.6, 1.5)): lathe('hb', [(0, 0), (.16, .03), (.24, .12), (.26, .20), (.25, .20), (.15, .10), (0, .09)], (x, y, 2.40), M['cane'], seg=28); [tube('hr', [(x + .25 * math.cos(a), y + .25 * math.sin(a), 2.60), (x, y, H - .24)], .006, M['rope'], seg=5) for a in (0, 2.09, 4.19)]; plants([('fern' if x > -6 else 'cala', x, y, .9, 2.48)], int(-x * 3))
for x, y in ((-8.75, .75), (-6.00, .55), (-10.1, -.75), (-5.1, -.75)): bulb(x, y, 2.50, M, H - 2.65, 26, .18)
lamp('AREA', (CX, .4, H - .32), (1, .88, .68), 26, 3.4, (0, 0, 0), 2.2)
finish_room('dino_lab', 2048, 192)
