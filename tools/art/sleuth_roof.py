"""The Victorian Detective, section 3: a flat roof among the chimneys, with the whole of London lying in the dark below it."""
from sleuth import *
random.seed(193); reset(); X0, X1, W = -18.8, -11.9, 3.2; M = mats(); wood, oak, gold, iron, brick, stone = M['wood'], M['oak'], M['gold'], M['iron'], M['sootbrick'], M['stone']; R = random.Random(12); HF, TOP = .85, 2.20; XE = -11.55; HE = 2.86; PH, PT = .92, .30
london()
# the floor is lead, in long sheets with rolled seams, and a walkway of slats down the middle
slab(X0 - PT, X1, -W - PT, W + PT, 0, M['lead']); n = 11
for i in range(1, n): x = X0 + (X1 - X0) * i / n; cyl('rl', .018, 2 * W - .02, (x, 0, .006), M['lead'], rot=(90, 0, 0), seg=12)
for i in range(38): x = -12.02 - i * .150; box('dk', (.118, 1.42, .030), (x, 0, .051), M['plank'], bevel=.005, rot=(0, 0, R.uniform(-.5, .5)))
for y in (-.52, 0, .52): box('dj', (5.72, .060, .036), (-14.80, y, .018), M['plank'], bevel=.003)
# parapets: brick, with a stone coping, and you can see right over them
def parapet(a, b, axis, pos, face):
    d = PT; z = PH; c = (a + b) / 2; L = b - a; mid = pos - face * d / 2; box('pw', SZ(axis, d, L, z), AX(axis, mid, 1, 0, c, z / 2), brick, bevel=0, grain=False); box('pc', SZ(axis, d + .12, L + (.12 if axis == 'x' else .0), .075), AX(axis, mid, 1, 0, c, z + .0375), stone, bevel=.014, grain=False); box('pb', SZ(axis, d + .05, L, .06), AX(axis, mid, 1, 0, c, z - .03), stone, bevel=.008, grain=False); box('pf', SZ(axis, .012, L, .15), AX(axis, pos, face, .0062, c, .075), M['lead'], bevel=0, grain=False)
parapet(X0 - PT, X1, 'y', W, -1); parapet(X0 - PT, X1, 'y', -W, 1); parapet(-W, W, 'x', X0, 1)
# east: the gable end of the house, with the door from the loft, and the slates going up behind
wall('x', X1, -W - PT, W + PT, 0, HE, M['brick'], [(-HF, HF, -1, TOP)], face=-1); RZ = 4.46; YE = W + PT
mesh('gg', [(X1, -YE, HE), (X1, 0, RZ), (X1, YE, HE)], [(0, 1, 2)], M['brick'])      # the gable, with a stone coping up each side and a ball on top
for s in (-1, 1): beam3('ec', (X1 + .14, s * (YE + .07), HE + .030), (X1 + .14, 0, RZ + .070), .34, .090, stone, up=(0, 0, 1), bevel=.010); box('ek', (.36, .34, .16), (X1 + .14, s * (YE - .02), HE + .02), stone, bevel=.014, grain=False)
box('ep', (.38, .30, .22), (X1 + .14, 0, RZ + .10), stone, bevel=.016, grain=False); lathe('eb', [(0, 0), (.10, 0), (.07, .05), (.05, .09), (.115, .16), (.135, .24), (.115, .32), (.05, .37), (0, .385)], (X1 + .14, 0, RZ + .209), stone, seg=22)
for s in (-1, 1): mesh('eh', [(X1 + .002, s * (W + PT), 0), (X1 + .002, s * (W + PT + .05), 0), (X1 + .002, s * (W + PT + .05), HE), (X1 + .002, s * (W + PT), HE)], [(0, 1, 2, 3) if s < 0 else (3, 2, 1, 0)], brick)
stack(X1 + .44, -2.15, HE - .1, .40, 1.10, 1.60, M, 3, 'y'); stack(X1 + .44, 2.15, HE - .1, .40, 1.10, 1.35, M, 3, 'y')
plane('er', .70, .70, (X1 - .020, 0, 3.42), M['dead'], rot=(0, 0, -90)) if False else roundel(X1 - .018, 0, 3.42, .36, M, -1, 'dead')
for s in (-1, 1): box('jb', (.050, .115, TOP + .115), (X1 - .010, s * (HF + .0575), (TOP + .115) / 2), M['beam'], bevel=.006, grain=False); wall('y', s * HF, X1, XE, 0, TOP, M['brick'], face=-s)
box('jh', (.050, 2 * HF, .115), (X1 - .010, 0, TOP + .0575), M['beam'], bevel=.006, grain=False); slab(X1, XE, -HF, HF, TOP, wood, up=False); slab(X1, XE, -HF, HF, 0, M['boards']); box('st', (.30, 2 * HF - .04, .040), (X1 - .155, 0, .020), stone, bevel=.006, grain=False) if False else None
# two big stacks in the far corners, and low ones beside them for looking over
T1 = stack(-18.30, 2.62, 0, .78, 1.06, 2.30, M, 2, 'y'); T2 = stack(-18.26, -2.58, 0, .86, 1.14, 1.90, M, 3, 'y'); stack(-20.3, 4.9, -2.6, .9, 2.0, 3.0, M, 4, 'y'); stack(-15.2, 5.6, -3.0, 2.2, .8, 3.5, M, 5, 'x'); stack(-15.6, -6.0, -3.0, 2.4, .8, 3.3, M, 6, 'x')
for y0, y1, x0, x1 in ((W + PT, W + PT + 4.6, -19.6, -11.2), (-W - PT, -W - PT - 5.0, -19.6, -11.2)): mesh('ns', [(x0, y0, -1.15), (x1, y0, -1.15), (x1, y1, -3.6), (x0, y1, -3.6)], [(0, 1, 2, 3) if y1 > y0 else (3, 2, 1, 0)], M['slate'])
mesh('ns', [(X0 - PT, -W - PT, -1.15), (X0 - PT, W + PT, -1.15), (X0 - PT - 3.2, W + PT, -3.4), (X0 - PT - 3.2, -W - PT, -3.4)], [(0, 1, 2, 3)], M['slate'])
for s, b in ((1, W + PT), (-1, -W - PT)): mesh('nw', [(X0 - PT, b, -3.6), (X1, b, -3.6), (X1, b, .01), (X0 - PT, b, .01)], [(3, 2, 1, 0) if s > 0 else (0, 1, 2, 3)], brick)
mesh('nw', [(X0 - PT, -W - PT, -3.6), (X0 - PT, W + PT, -3.6), (X0 - PT, W + PT, .01), (X0 - PT, -W - PT, .01)], [(0, 1, 2, 3)][::1], brick)
# the three jobs
empty('barges', (X1 - .0250, 2.10, 1.60), (0, 0, -90)); empty('steps', (X1 - .0250, -1.90, 1.62), (0, 0, -90))
ax = -15.60; empty('accuse', (ax, W - .300, 1.66), (0, 0, 0))
for s in (-1, 1): box('ap', (.075, .070, 2.50), (ax + s * 1.30, W - .225, 1.25), wood, bevel=.008, grain=False); sphere('ao', .055, (ax + s * 1.30, W - .225, 2.53), gold, seg=18); beam3('aq', (ax + s * 1.30, W - .25, .06), (ax + s * 1.30, W - .01, .80), .05, .05, wood, bevel=.004)
for z in (1.02, 2.28): box('ar', (2.68, .034, .075), (ax, W - .207 - .036 * 0, z), wood, bevel=.006, grain=False) if False else None
tx, ty, tz = -15.60, -2.44, .70; box('tt', (1.78, .94, .040), (tx, ty, tz - .020), M['plank'], bevel=.008); [box('tl', (.07, .07, tz - .04), (tx + a * .78, ty + b * .38, (tz - .04) / 2), wood, bevel=.006, grain=False) for a in (-1, 1) for b in (-1, 1)]; [box('ts', (1.50, .04, .05), (tx, ty + b * .38, .18), wood, bevel=.004, grain=False) for b in (-1, 1)]; empty('cat', (tx, ty, tz + .0004), (0, 0, 180))
# the sergeant on a crate by the door, with a lantern and something hot in a flask
gx, gy = -12.62, -2.42; box('gc', (.74, .86, .72), (gx, gy, .36), M['plank'], bevel=.008, grain=False)
for z in (.10, .62): box('gs', (.768, .888, .070), (gx, gy, z), oak, bevel=.005, grain=False)
empty('guide', (gx - .06, gy + .06, .7206), (0, 0, -38)); lantern(gx + .20, gy - .26, .7206, M, 1, 1.35, 20); lathe('fl', [(0, 0), (.040, 0), (.044, .006), (.044, .170), (.030, .200), (.030, .212), (.034, .212), (.034, .262), (0, .266)], (gx + .22, gy + .20, .7206), M['teal'], seg=20); cyl('fm', .0450, .012, (gx + .22, gy + .20, .820), gold, seg=20); lathe('mg', [(0, .008), (.030, .008), (.033, 0), (.036, .004), (.040, .078), (.036, .078), (.032, .012), (0, .012)][1:], (gx + .08, gy + .30, .7206), M['cream'], seg=20)
# four street lanterns on the corners, dark till the very end
for i, (x, y) in enumerate(((X0 - PT / 2, 1.35), (X0 - PT / 2, -1.35), (-13.35, -W - PT / 2), (-17.45, -W - PT / 2))): z = PH + .075; lathe('gp', [(0, 0), (.095, 0), (.095, .025), (.045, .050), (.030, .10), (.026, .34), (.045, .36), (.045, .385), (0, .385)], (x, y, z), iron, seg=18); gaslamp(x, y, z + .385, M, 'dead', .98); empty(f'gas{i}', (x, y, z + .385 + .03))
# the west side is for looking: railings on the wall, and the telescope
for i in range(13): y = -.90 + i * .15; cyl('ri', .010, .30, (X0 - PT / 2, y, PH + .225), iron, seg=8); sphere('rj', .018, (X0 - PT / 2, y, PH + .385), gold, seg=8)
box('rk', (.022, 1.90, .022), (X0 - PT / 2, 0, PH + .335), iron, bevel=.003, grain=False); telescope(-18.22, 0, 90, 9, M)
# a line of somebody's lanterns over the roof, slung from stack to stack, and odds and ends
for (p, q, k, sg) in (((-17.95, 2.30, 2.44), (X1 - .02, .98, 2.62), 11, .30), ((-17.90, -2.25, 2.02), (X1 - .02, -.98, 2.62), 11, .18)):
    p, q = Vector(p), Vector(q); L = [p.lerp(q, t) - Vector((0, 0, sg * 4 * t * (1 - t))) for t in np.linspace(0, 1, 25)]; tube('ll', [tuple(v) for v in L], .006, M['rope'], seg=1)
    for i in range(k): t = (i + .7) / (k + .4); v = p.lerp(q, t) - Vector((0, 0, sg * 4 * t * (1 - t))); lantern(v.x, v.y, v.z - .296, M, i * 5 + 1, 1.0, 17 * i) if i % 1 == 0 and v.z - .30 > 1.96 else None
ladder((-13.55, 2.86, 0), (-12.05, 2.90, 2.30), M, .0001, 2) if False else None
for x, y, r in ((-17.10, 2.96, 5), (-14.05, -2.96, -12)): box('bx', (.34, .30, .22), (x, y, .11), M['plank'], bevel=.005, rot=(0, 0, r), grain=False)
for k in range(3): tube('rp', [(-13.55 + (.17 - .012 * k) * math.cos(t), -2.90 + .0 + (.17 - .012 * k) * math.sin(t), .019 + .034 * k) for t in np.linspace(0, 2 * math.pi, 25)[:-1]], .0175, M['rope'], seg=1, cyclic=True)
place('brush', [lathe('bb', [(0, 0), (.10, .02), (.13, .06), (.10, .10), (0, .115)], (0, 0, 1.52), M['char'], seg=18), cyl('bh', .012, 1.55, (0, 0, .78), oak, seg=8)], -17.42, 2.92, 0, 0); empty('spawn', (-12.9, 0, 0), (0, 0, 90))
# moonlight from the north-west, the glow of the loft through the door, and the lanterns on their lines
lamp('SUN', (0, 0, 20), (.56, .70, 1), 1.5, .03, (62, 0, 57)); lamp('AREA', (-15.4, 0, 9), (.34, .48, .95), 420, 9, (0, 0, 0), 9); lamp('POINT', (-11.60, 0, 1.7), (1, .62, .28), 26, .3); lamp('AREA', (-11.75, 0, 1.3), (1, .64, .32), 40, 1.2, (0, 78, 0), 1.9); lamp('POINT', (gx + .05, gy + .12, 1.16), (1, .62, .26), 9, .1)
for x, y, z, p in ((-16.4, 1.7, 2.0, 15), (-13.6, 1.1, 2.1, 15), (-16.4, -1.7, 1.9, 13), (-13.6, -1.1, 2.1, 13), (-15.0, 0, 2.3, 10), (-17.4, 0, 2.0, 9)): lamp('POINT', (x, y, z), (1, .70, .40), p, .2)
for x, y, z, rx, ry_ in ((ax, 1.35, 2.5, -48, 0), (tx, -1.2, 2.3, 50, 0)): lamp('AREA', (x, y, z), (1, .84, .62), 20, 1.8, (rx, 0, 0), .4)
lamp('AREA', (-13.2, 2.1, 2.3), (1, .84, .62), 14, .5, (0, -48, 0), 1.3)
finish_room('sleuth_roof', 2048, 192)
