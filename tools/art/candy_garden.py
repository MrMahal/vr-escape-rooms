"""The Sweet Factory, section 3: a glasshouse at sunset, where everything growing is made of sugar."""
from candy import *
random.seed(173); reset(); X0, X1, W = -18.8, -11.9, W3; M = mats(); wood, teal, gold, white = M['wood'], M['teal'], M['gold'], M['white']; XE = -11.55; LH, LT = .80, 2.32
M['brick'] = picture('canpinkbrick', f'{G}/candy_pinkbrick.jpg', .30); M['brick']['tile'] = .60
slab(X0, X1, -W, W, 0, M['biscuit']); glasshouse(X0, X1, M); from viking import gable as gable_
wall('x', X1, -W, W, 0, EAVE, M['brick'], [(-LH, LH, -1, LT)], face=-1); gable_(X1, M, -1, W, EAVE, RIDGE, 'brick'); run('x', X1, -W, W, .06, .12, .022, teal, -1, .006, [(-LH, LH)]); run('x', X1, -W, W, EAVE, .05, .05, wood, -1, .010)
wall('x', X1 + .02, -W - .55, W + .55, EAVE - .10, 4.35, M['brick'], face=-1); box('cp', (.16, 2 * W + 1.26, .07), (X1 + .06, 0, 4.38), M['marble'], bevel=.01)  # the factory goes on up behind the glass
for s in (-1, 1): beam3('gt', (X1 - .024, s * W, EAVE), (X1 - .024, 0, RIDGE), .048, .070, wood)
for s in (-1, 1): wall('y', s * LH, X1, XE, 0, LT, M['choc'], face=-s); rockstick('rk', (X1 - .075, s * (LH + .085), 0), (X1 - .075, s * (LH + .085), LT + .02), .062, M, 'mint', turns=6, seg=20)
slab(X1, XE, -LH, LH, 0, M['biscuit']); slab(X1, XE, -LH, LH, LT, M['choc'], up=False); box('lh', (.15, 2 * LH + .40, .15), (X1 - .075, 0, LT + .09), M['mint'], bevel=.030, grain=False); [sphere('lk', .060, (X1 - .075, s * (LH + .20), LT + .09), M['lemon'], seg=20) for s in (-1, 1)]; box('ll', (.15, 2 * LH - .01, .060), (-11.325 - .15, 0, LT - .0305), gold, bevel=.010, grain=False)
# outside
heavens('north', 20, 181, -32, 42, 4096, n=44); heavens('south', 179, 340, -32, 42, 4096, n=44); heavens('east', 339, 381, 8, 42, 1024, n=14); heavens('top', 0, 360, 41, 90, 2048, R=70, n=40)
for x, y, h, r, k, rot, c in ((-20.9, 3.4, 2.6, .46, 0, 60, 'rose'), (-22.6, -2.7, 3.0, .56, 3, 100, 'mint'), (-25.5, 1.2, 2.2, .42, 5, 90, 'rose'), (-17.3, 6.8, 2.9, .52, 2, 10, 'rose'), (-13.0, 6.2, 2.4, .44, 4, -12, 'mint'), (-15.4, 10.5, 3.2, .60, 1, 4, 'rose'), (-16.9, -6.2, 2.7, .50, 1, 172, 'mint'), (-12.7, -7.2, 3.1, .58, 0, 190, 'rose'), (-20.2, -8.0, 2.8, .52, 4, 140, 'rose')): lollytree(x, y, h, r, k, M, rot, c, GROUND)
for x, y, r, c in ((-19.9, 1.8, .34, 'pink'), (-20.4, -1.0, .28, 'lemon'), (-19.8, -3.9, .36, 'mint'), (-16.0, 4.5, .30, 'lilac'), (-14.2, 4.9, .38, 'rose'), (-18.2, 4.7, .26, 'lemon'), (-14.9, -4.8, .34, 'pink'), (-13.4, -4.5, .26, 'mint'), (-17.9, -4.7, .30, 'orange')): gumdrop(x, y, GROUND - .01, r, c, M)
# beds round the edge
bed(-17.25, X1 - .0, 2.50, W - .005, M, seed=1); bed(X0 + .005, -16.45, -W + .005, -2.54, M, seed=2); bed(-14.35, X1 - .0, -W + .005, -2.72, M, seed=3); bed(X0 + .005, -18.38, -2.49, 1.10, M, seed=4)
F_ = [(-16.90, 2.74, .46, .15), (-16.58, 2.66, .62, .17), (-14.20, 2.70, .50, .16), (-13.88, 2.64, .68, .18), (-13.50, 2.74, .44, .14), (-13.12, 2.66, .58, .17), (-12.55, 2.70, .48, .15), (-18.58, .74, .50, .16), (-18.56, .30, .66, .18), (-18.60, -.22, .46, .14), (-18.56, -.72, .60, .17), (-17.55, -2.76, .52, .16), (-17.15, -2.72, .66, .18), (-16.75, -2.78, .46, .14), (-14.05, -2.84, .48, .14), (-13.62, -2.86, .60, .16)]
for i, (x, y, z, s) in enumerate(F_): cx, cy = -15.35 - x, -y; rot = math.degrees(math.atan2(cx, -cy)) ; flower(i, x, y, z, s, .07, rot, M)
lollytree(-12.16, 2.70, 2.34, .30, 0, M, -20, 'rose', .07); lollytree(-17.02, 2.78, 1.72, .22, 3, M, 24, 'mint', .07); lollytree(-18.55, -2.36, 1.66, .25, 2, M, 64, 'rose', .07); lollytree(-18.02, -2.76, 2.10, .30, 4, M, 30, 'mint', .07); lollytree(-13.12, -2.86, 1.50, .20, 5, M, 200, 'rose', .07)
for x, y, s, c in ((-14.62, 2.74, 1.15, 'rose'), (-14.40, 2.64, .75, 'orange'), (-12.84, 2.80, .9, 'lilac'), (-18.60, -1.20, 1.25, 'rose'), (-18.52, -1.48, .8, 'pink'), (-18.58, -1.72, 1.0, 'orange'), (-16.60, -2.66, .7, 'rose'), (-14.22, -2.84, .8, 'rose')): toadstool(x, y, .075, s, c, M)
for x, y, r, c in ((-16.30, 2.72, .105, 'lemon'), (-16.06, 2.70, .085, 'pink'), (-14.86, 2.70, .095, 'mint'), (-13.70, 2.84, .070, 'lilac'), (-12.34, 2.60, .060, 'orange'), (-18.60, .02, .085, 'pink'), (-18.58, -.98, .070, 'lemon'), (-18.62, .98, .080, 'mint'), (-17.35, -2.70, .070, 'lemon'), (-17.90, -2.62, .065, 'orange'), (-13.36, -2.86, .085, 'mint'), (-13.84, -2.86, .065, 'lemon')): gumdrop(x, y, .074, r, c, M)
# the fountain, and the desk that runs it
FX = -16.2; chocfount(FX, 0, M); DX = -14.6; prof_ = [(-.50, 0), (.475, 0), (.475, .612), (-.50, 1.222)]; extrude('dk', prof_, 1.50, (DX, 0, 0), teal, rot=(90, 0, 0), bevel=.006); box('dq', (1.02, 1.54, .085), (DX - .012, 0, .0425), M['choc'], bevel=.008, grain=False)
for s in (-1, 1): box('dp', (.014, .60, .36), (DX + .477, s * .36, .345), teal, bevel=.006, grain=False); [box('dm', (.016, .62, .012), (DX + .478, s * .36, .345 + q * .185), gold, bevel=.004, grain=False) for q in (-1, 1)]; [box('dm', (.0155, .012, .36), (DX + .478, s * .36 + q * .305, .345), gold, bevel=.004, grain=False) for q in (-1, 1)]
empty('fountain', (DX, 0, .640), (0, 0, 90)); pipe([(DX - .48, .42, .16), (FX + .90, .42, .16)], .038, M, 'copper'); pipe([(DX - .48, -.42, .16), (FX + .90, -.42, .16)], .038, M, 'copper')
# the lace board, hung between two sticks of rock, and the packing table
LX, LY = -15.42, 2.86; empty('lace', (LX, LY - .006, 1.50), (0, 0, 0)); [(rockstick('lp', (LX + s * 1.00, LY, .05), (LX + s * 1.00, LY, 2.34), .040, M, 'rose', turns=9), sphere('lq', .068, (LX + s * 1.00, LY, 2.38), M['lemon'], seg=22)) for s in (-1, 1)]; [box('lb', (2.02, .024, .050), (LX, LY + .034, z), wood, bevel=.006, grain=False) for z in (1.06, 1.94)]
PX, PY, PZ = -15.42, -2.40, .74; box('pt', (1.62, 1.05, .040), (PX, PY, PZ - .020), M['marble'], bevel=.010); box('pu', (1.50, .94, .085), (PX, PY, PZ - .082), M['pink'], bevel=.008, grain=False); [rockstick('pl', (PX + a * .68, PY + b * .42, 0), (PX + a * .68, PY + b * .42, PZ - .12), .036, M, 'rose', turns=3) for a in (-1, 1) for b in (-1, 1)]; empty('pairs', (PX, PY - .03, PZ + .0005), (0, 0, 180)); box('ps', (1.36, .80, .024), (PX, PY, .20), wood, bevel=.005, grain=False); [chocbox(PX - .45 + .30 * i, PY + .10 - .04 * (i % 2), .2125, .24, 4 - 9 * i, i, M) for i in range(4)]; chocbox(PX - .44, PY + .10, .2125 + .0545, .20, 14, 2, M)
# the gingerbread house, with a path of sweets up to it
gingerhouse(-17.98, 2.13, 45, M); O = {}
for i in range(7):
    for s in (-1, 1): a = .62 + .085 * i; x, y = -17.98 + (a - .0) * math.sin(rad(45)) * 1.0 + s * .17 * math.cos(rad(45)), 2.13 - a * math.cos(rad(45)) + s * .17 * math.sin(rad(45)); O.setdefault(i % 3, []).append(sphere('pg', .026, (x, y, .014), M[('rose', 'lemon', 'mint')[i % 3]], seg=12, scale=(1, 1, .62)))
[join('path', L) for L in O.values() if L]
# a bee on a cupcake, the list of jobs, and posters by the way in
top_ = cupcake(-12.42, -2.18, M); empty('guide', (-12.42, -2.18, top_ + .0005), (0, 0, -135))
SX, SY = -18.20, -2.06; c, s_ = math.cos(rad(58)), math.sin(rad(58)); [(rockstick('sp', (SX + d * .50 * c + .026 * s_, SY + d * .50 * s_ - .026 * c, 0), (SX + d * .50 * c + .026 * s_, SY + d * .50 * s_ - .026 * c, 2.22), .030, M, 'mint', turns=9) if False else rockstick('sp', (SX + d * .50 * c, SY + d * .50 * s_, 0), (SX + d * .50 * c, SY + d * .50 * s_, 2.22), .030, M, 'mint', turns=9), sphere('sq', .050, (SX + d * .50 * c, SY + d * .50 * s_, 2.25), M['rose'], seg=18)) for d in (-1, 1)]; empty('steps', (SX + .010 * s_, SY - .010 * c, 1.58), (0, 0, 58))
advert('x', X1, 1.86, 1.52, 0, M, -1, .56, .76); advert('x', X1, -1.60, 1.60, 1, M, -1, .56, .76)
# lamps that come on at the end, flags, and light
GL = [(-13.28, -1.9), (-13.28, 0), (-13.28, 1.9), (-15.35, 1.9), (-15.35, -1.9), (-17.42, -1.9), (-17.42, -.9), (-17.42, .9), (-17.42, 1.9)]
for i, (x, y) in enumerate(GL): cyl('gw', .004, .12, (x, y, EAVE - .070), gold, seg=8); lathe('gc', [(.012, .050), (.030, .030), (.042, 0), (.036, -.004), (0, -.004)][::-1], (x, y, EAVE - .176), gold, seg=20); empty(f'glow{i}', (x, y, EAVE - .240))
for a, b in (((-18.7, 0, 3.05), (-12.0, 0, 3.05)),): bunting(a, b, M, 24, .20, .15)
sun = lamp('SUN', (0, 0, 5), (1, .68, .46), 4.6, angle=1.4); aim(sun, tuple(np.array((0, 0, 5)) - np.array((math.cos(rad(168)) * math.cos(rad(21)), math.sin(rad(168)) * math.cos(rad(21)), math.sin(rad(21))))))
lamp('AREA', (-15.35, 0, 6.2), (.80, .78, 1), 560, 7.5, (0, 0, 0), 7.5); lamp('AREA', (-15.35, 8.5, 2.6), (1, .80, .78), 200, 7.0, (-90, 0, 0), 4.0); lamp('AREA', (-15.35, -8.5, 2.6), (1, .80, .78), 200, 7.0, (90, 0, 0), 4.0); lamp('AREA', (-24.5, 0, 2.8), (1, .72, .60), 230, 6.0, (0, -90, 0), 4.0)
finish_room('candy_garden', 2048, 192)
