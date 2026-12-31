"""Pharaoh's Pyramid, section 2: the Hall of the Stars."""
from pharaoh import *
random.seed(72); reset(); X0, X1, W, H = -11.2, -4.2, W3, 3.8; CX = (X0 + X1) / 2; M = mats(); gold, plain = M['gold'], M['plain']; EW, EH, DW, DH = .62, 2.10, .66, 2.06
M['nile'] = M['stars']; night = tex('sandstone_blocks_08', 2.4, tint=(.105, .135, .275), key='phanight', nor=.9)
slab(X0, X1, -W, W, 0, M['floor']); slab(X0, X1, -W, W, H, M['stars'], up=False)
wall('y', W, X0, X1, 0, H, night, face=-1); wall('y', -W, X0, X1, 0, H, night, face=1); wall('x', X1, -W, W, 0, H, night, [(-EW, EW, 0, EH)], face=-1); wall('x', X0, -W, W, 0, H, night, [(-DW, DW, 0, DH)], face=1)
for ax, p, a0, a1, f, g in (('y', W, X0, X1, -1, ()), ('y', -W, X0, X1, 1, ()), ('x', X1, -W, W, -1, [(-EW - .30, EW + .30)]), ('x', X0, -W, W, 1, [(-DW - .34, DW + .34)])):
    run(ax, p, a0, a1, .09, .18, .05, plain, f, .012, g); run(ax, p, a0, a1, .72, .05, .034, gold, f, .008, g); cornice(ax, p, a0, a1, H - .36, M, f)
    for s0, s1 in ([(a0, a1)] if not g else [(a0, g[0][0]), (g[0][1], a1)]): dado(ax, p, s0, s1, .185, .695, M, f)
# a row of gold stars standing off the wall, high up
for k in range(22):
    for q in (-1, 1): x = X0 + .22 + k * (X1 - X0 - .44) / 21; o = extrude('gst', [(.072 * (1 if i % 2 == 0 else .42) * math.sin(i * math.pi / 5), .072 * (1 if i % 2 == 0 else .42) * math.cos(i * math.pi / 5)) for i in range(10)], .014, (x, q * (W - .012), 2.98 + .07 * (k % 2)), gold, rot=(90, 0, 0), bevel=.003)
# the star wheel overhead, in a gold ring
o = plane('wheel', 3.9, 3.9, (-7.5, 0, H - .012), M['wheel'], rot=(90, 0, 0)); lathe('wr', [(1.94, 0), (2.02, -.05), (2.08, -.05), (2.10, 0)], (-7.5, 0, H - .004), gold, seg=72)
gate(X1, -1, EW, EH, M, 0)
# the way on: a great gold sun that rolls aside inside the wall
gate(X0, 1, DW, DH, M); PX = X0 - .70
for q in (-1, 1): wall('y', q * DW, PX, X0, 0, DH, plain, [(X0 - .46, X0 - .20, 0, DH)], face=-q)
slab(PX, X0, -DW, DW, DH, plain, up=False); slab(PX, X0, -DW, DW, 0, M['floor']); dx = X0 - .33; R = 1.16; zc = 1.03
for q in (-1, 1): a, b = sorted((q * DW, q * (DW + 1.9))); slab(X0 - .476, X0 - .184, a, b, -.001, M['dark']); slab(X0 - .476, X0 - .184, a, b, DH + .001, M['dark'], up=False)
for q in (-1, 1): box('slot', (.012, 1.9, DH), (X0 - .47, q * (DW + .95), DH / 2), M['dark'], bevel=0, grain=False); box('slot', (.012, 1.9, DH), (X0 - .19, q * (DW + .95), DH / 2), M['dark'], bevel=0, grain=False)
D = [cyl('sun', R, .16, (dx, 0, zc), plain, 'move', seg=72, rot=(0, 90, 0), bevel=.012), lathe('sunf', [(0, 0), (R * .40, 0), (R * .43, .012), (R * .43, .0), ], (dx + .081, 0, zc), gold, 'move', 56, (0, 90, 0))]
for k in range(24): a = k * math.pi / 12; m = (gold, M['red'], gold, M['lapis'])[k % 4]; L = .56 if k % 2 == 0 else .42; D.append(extrude('ray', [(-.050, 0), (.050, 0), (0, L)], .014, (dx + .086, R * .50 * -math.sin(a), zc + R * .50 * math.cos(a)), m, 'move', rot=(90, 0, 90), bevel=.003)); D[-1].rotation_mode = 'QUATERNION'; D[-1].rotation_quaternion = (Matrix.Rotation(a, 4, 'X') @ Matrix.Rotation(rad(90), 4, 'Z') @ Matrix.Rotation(rad(90), 4, 'X')).to_quaternion()
D += [ring_ for ring_ in (lathe('sunr', [(R * .955, 0), (R * .99, 0), (R * .99, .016), (R * .955, .016)], (dx + .080, 0, zc), gold, 'move', 72, (0, 90, 0)), )]; D.append(sphere('sunb', .26, (dx + .085, 0, zc), gold, 'move', seg=32, scale=(.30, 1, 1)))
o = join('sundoor', D, 'move', (dx, 0, zc)); o['radius'] = R; o['open_y'] = 1.98
for x, y in ((X1 - .34, W - .34), (X1 - .34, -W + .34), (X0 + .34, W - .34), (X0 + .34, -W + .34)): column(x, y, 0, H - .22, .20, M)
# islands, north wall
IX = -8.95; box('ib', (1.62, .10, 1.62), (IX, W - .05, 1.62), plain, bevel=.018, grain=False); box('ibg', (1.52, .012, 1.52), (IX, W - .104, 1.62), gold, bevel=.004); empty('isles', (IX, W - .1115, 1.62))
# a sky slab, south wall
SX = -8.95; box('sb', (1.90, .10, 1.50), (SX, -W + .05, 1.62), plain, bevel=.018, grain=False); box('sbg', (1.80, .012, 1.40), (SX, -W + .104, 1.62), gold, bevel=.004); empty('stars', (SX, -W + .1115, 1.62), (0, 0, 180))
# the water table in the middle
TX = -7.35; block(TX - .62, TX + .62, -.62, .62, .78, M, body=M['stars']); empty('sail', (TX, 0, .7805), (0, 0, 90))
# offering tables, jars and cats
for x, y, r in ((-5.55, W - .46, 180), (-5.55, -W + .46, 0)): block(x - .52, x + .52, y - .28, y + .28, .74, M, body=M['signs'])
model('brass_vase_03', (-5.80, W - .44, .745), 0, 2.1, budget=2600); model('brass_goblets', (-5.30, W - .46, .745), 30, 1.3, budget=4000); model('ceramic_vase_02', (-5.32, -W + .44, .745), 40, .95, budget=3500); model('brass_vase_01', (-5.80, -W + .46, .745), 0, .80, budget=4500)
for q in (-1, 1): box('cp', (.56, .56, .56), (X0 + .62, q * 1.56, .28), M['mat'], bevel=0, grain=False); box('cpt', (.64, .64, .07), (X0 + .62, q * 1.56, .595), plain, bevel=.012); model('concrete_cat_statue', (X0 + .60, q * 1.56, .63), 90, 3.2, budget=7000)
for i, (x, y) in enumerate(((-6.60, W - .42), (-6.60, -W + .42), (-10.56, W - .98 + .36), )[:2]): firebowl(i, x, y, M)
GX, GY = -4.98, 1.40; plinth(GX, GY, .92, .40, plain, gold); empty('guide', (GX, GY, .921), (0, 0, 130)); empty('steps', (X1 - .035, -1.62, 1.42), (0, 0, -90)); empty('spawn', (-4.9, 0, 0))
for x in (-5.3, -9.7): lamp('POINT', (x, 0, H - .60), (.86, .84, 1), 17, .2)
for k in range(6): a = k * math.pi / 3; lamp('POINT', (-7.5 + 1.9 * math.cos(a), 1.9 * math.sin(a), H - .34), (1, .82, .56), 3.6, .1)
lamp('AREA', (IX, W - 1.15, 3.2), (1, .84, .60), 15, 1.5, (-38, 0, 0), .12); lamp('AREA', (SX, -W + 1.15, 3.2), (.84, .90, 1), 13, 1.6, (38, 0, 0), .12); lamp('AREA', (TX, 0, 2.9), (1, .84, .60), 12, .8); lamp('AREA', (X0 + 1.3, 0, 3.0), (1, .80, .50), 12, 1.0, (0, 40, 0))
finish_room('pharaoh_stars', 2048, 224)
