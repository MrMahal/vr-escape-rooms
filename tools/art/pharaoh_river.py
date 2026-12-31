"""Pharaoh's Pyramid, section 1: the Hall of the River."""
from pharaoh import *
random.seed(71); reset(); X0, X1, W, H = -3.5, 3.5, W3, 3.7; M = mats(); gold, plain = M['gold'], M['plain']; DW, DH = .62, 2.10
room(X0, X1, H, M, west=(DW, DH), east=(.60, 2.06)); river(X0, X1, 1.66, 2.78, M, west=(DW, DH), east=(.60, 2.06))
for ax, p, a0, a1, f, g in (('y', W, X0, X1, -1, ()), ('y', -W, X0, X1, 1, ()), ('x', X1, -W, W, -1, [(-.92, .92)]), ('x', X0, -W, W, 1, [(-.94, .94)])): run(ax, p, a0, a1, .98, .10, .034, plain, f, .008, g)
for x in (-1.75, 0, 1.75): box('bm', (.34, 2 * W - .02, .22), (x, 0, H - .108), M['signs'], bevel=0, grain=False); [box('bme', (.012, 2 * W - .02, .024), (x + q * .174, 0, H - .205), gold, bevel=.002, grain=False) for q in (-1, 1)]
# the way you came in is shut; the way on sinks into the floor
gate(X1, -1, .60, 2.06, M); box('shut', (.10, 1.20, 2.06), (X1 + .10, 0, 1.03), M['wall'], bevel=.004); [wall('y', q * .60, X1, X1 + .10, 0, 2.06, plain, face=-q) for q in (-1, 1)]; slab(X1, X1 + .10, -.60, .60, 0, M['floor']); slab(X1, X1 + .10, -.60, .60, 2.06, plain, up=False)
gate(X0, 1, DW, DH, M); PX = X0 - .70
for q in (-1, 1): wall('y', q * DW, PX, X0, 0, DH, plain, face=-q)
slab(PX, X0, -DW, DW, DH, plain, up=False); slab(PX, X0, -DW, DW, 0, M['floor']); dx = X0 - .10; fx = dx + .06
D = [box('sd', (.12, 2 * DW - .008, DH - .006), (dx, 0, DH / 2), plain, 'move', bevel=.004, grain=False)] + wings('x', fx, 0, 1.50, 1.08, M, 1, 'move', .15)
for z, m in ((.30, M['red']), (.36, M['lapis']), (.42, gold), (1.94, gold), (2.00, M['lapis'])): D.append(box('sb', (.012, 2 * DW - .14, .034), (fx + .005, 0, z), m, 'move', bevel=.003))
o = join('gate1', D, 'move', (dx, 0, 0)); o['open_loc'] = (0, 0, -DH - .02)
for x, y in ((.86, W - .30), (X0 + .34, W - .34), (X1 - .34, -W + .34), (X0 + .34, -W + .34)): column(x, y, 0, H - .22, .20, M)
# the wall of bricks, north, over a long stone bench
BX = -1.36; box('wb', (1.90, .10, 1.10), (BX, W - .05, 1.56), M['dark'], bevel=.014, grain=False); empty('bricks', (BX, W - .1015, 1.56)); block(-2.94, .46, W - .62, W, .72, M); empty('bench', (-1.24, W - .36, .7205))
# scales, north east
block(1.30, 3.34, W - .98, W - .04, .80, M, body=M['signs']); empty('scales', (2.32, W - .54, .8005))
# the river table, south
TX = -.62; tb = (-1.72, .72); block(TX - 1.10, TX + 1.10, -W + .06, -W + 1.10, .80, M, body=M['stars']); empty('ferry', (TX, -W + .60, .8005), (0, 0, 180))
# a long pool with lotus and papyrus, south east
px0, px1, py0, py1 = .78, 3.02, -W + .04, -W + .98
for a, b, c, d in ((px0, px1, py1 - .14, py1), (px0, px1, py0, py0 + .10), (px0, px0 + .14, py0 + .10, py1 - .14), (px1 - .14, px1, py0 + .10, py1 - .14)): box('pw', (b - a, d - c, .44), ((a + b) / 2, (c + d) / 2, .22), plain, bevel=.014)
box('pg', (px1 - px0 + .006, .012, .05), ((px0 + px1) / 2, py1 + .001, .34), M['mat'], bevel=0); slab(px0 + .13, px1 - .13, py0 + .09, py1 - .13, .36, M['water'])
for i, (x, y, s, m) in enumerate(((1.30, -2.42, .105, M['pink']), (1.72, -2.62, .085, M['blue']), (2.10, -2.36, .095, M['blue']), (2.52, -2.52, .110, M['pink']))): bloom(x, y, .362, s, M, m, seed=i)
reeds(1.10, -2.74, .34, 9, 1.30, M, 3, .11); reeds(2.72, -2.70, .34, 9, 1.22, M, 5, .11); reeds(1.95, -2.80, .34, 6, .95, M, 8, .10)
# two stone kings by the gate, fire bowls, jars
for q in (1, -1): king(X0 + .60, q * 1.58, 90, .92, M)
for i, (x, y) in enumerate(((3.12, 1.12), (3.12, -1.12), (.60, -2.72))): firebowl(i, x, y, M)
model('brass_vase_01', (-2.16, -W + .34, 0), 0, 1.15, budget=4500); model('ceramic_vase_02', (-2.56, -W + .30, 0), 40, 1.6, budget=3500)
GX, GY = 2.96, -1.80; plinth(GX, GY, .92, .40, plain, gold); empty('guide', (GX, GY, .921), (0, 0, 60))
empty('steps', (X1 - .035, 1.70, 1.68), (0, 0, -90)); empty('numbers', (.10, W - .035, 1.50)); empty('spawn', (2.3, 0, 0))
for x in (-2.2, 0, 2.2): lamp('POINT', (x, 0, H - .62), (1, .78, .52), 22, .2)
lamp('AREA', (BX, W - 1.05, 3.0), (1, .80, .54), 13, 1.6, (-38, 0, 0), .12); lamp('AREA', (2.32, W - 1.15, 3.0), (1, .80, .54), 11, 1.2, (-32, 0, 0), .12); lamp('AREA', (TX, -W + 1.35, 3.0), (1, .80, .54), 13, 1.5, (32, 0, 0), .12); lamp('AREA', (1.9, -W + 1.2, 3.0), (.80, .92, 1), 9, 1.4, (34, 0, 0), .12)
finish_room('pharaoh_river', 2048, 224)
