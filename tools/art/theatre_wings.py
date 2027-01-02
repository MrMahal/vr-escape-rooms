"""The Vanishing Act, section 2: the wings. Ropes, star cabinets, the back of the scenery, and the great red curtain from the wrong side."""
from theatre import *
import airship
_lamp = lamp
def lamp(k, at, col, power, *a, **q): return _lamp(k, at, col, power * 1.9, *a, **q)
airship.lamp = lamp
random.seed(212); reset(); X0, X1, W, H = -11.2, -4.2, W3, 4.30; M = mats(); wood, gold, oak, tim = M['wood'], M['gold'], M['oak'], M['timber']; HE, TE, HW, TW = .96, 2.32, 1.15, 2.50; XE, XM = -3.85, -11.55
slab(X0, X1, -W, W, 0, M['boards']); slab(X0, X1, -W, W, H, M['black'], up=False)
wall('y', W, X0, X1, 0, H, M['brick'], face=-1); wall('y', -W, X0, X1, 0, H, M['brick'], face=1); wall('x', X1, -W, W, 0, H, M['brick'], [(-HE, HE, -1, TE)], face=-1); wall('x', X0, -W, W, 0, H, M['brick'], [(-HW, HW, -1, TW)], face=1)
for a, b, f, gp in (('y', W, -1, []), ('y', -W, 1, []), ('x', X1, -1, [(-HE - .15, HE + .15)]), ('x', X0, 1, [(-HW - .15, HW + .15)])): p0, p1 = (X0, X1) if a == 'y' else (-W, W); run(a, b, p0, p1, .09, .18, .030, wood, f, .006, gp); run(a, b, p0, p1, 1.16, .05, .024, wood, f, .006, gp)
# overhead: the grid, with painted cloths and lamps hanging from it
for x in np.arange(X0 + .5, X1, 1.0): box('gr', (.10, 2 * W, .14), (x, 0, H - .07), tim, bevel=.006)
for y in (-1.7, 0, 1.7): box('gs', (X1 - X0, .08, .10), ((X0 + X1) / 2, y, H - .19), tim, bevel=.006)
for i, (x, m, z, h) in enumerate(((-5.0, 'stars', 3.22, .84), (-6.6, 'velvet', 3.34, .74), (-8.2, 'stars', 3.28, .80), (-9.9, 'velvet', 3.20, .88))):
    cyl('ba', .022, 2 * W - .5, (x, 0, z + h + .012), M['iron'], seg=12, rot=(90, 0, 0)); fall('x', x, -W + .3, W - .3, z, z + h, M, m, .030, .36, .1, 3, i); fall('x', x - .012, -W + .3, W - .3, z, z + h, M, m, .030, .36, .1, 3, i, face=-1)
    for y in (-2.1, 0, 2.1): cyl('bl', .007, max(.02, H - .1 - z - h), (x, y, (H - .1 + z + h) / 2), M['rope'], seg=6)
for x, y, z in ((-5.8, -2.25, 2.95), (-5.8, -1.95, 3.15), (-7.4, 2.30, 3.0), (-9.05, -2.30, 3.05), (-9.05, 2.28, 3.20), (-10.5, -1.9, 3.0)): sandbag(x, y, z, M, 1.0, H - z - .05)
for x, y in ((-5.8, .0), (-7.4, 0), (-9.05, 0)):
    lathe('fl', [(0, .17), (.050, .165), (.095, .10), (.14, 0), (.13, 0), (.085, .09), (0, .13)][::-1], (x, y, 3.02), M['iron'], seg=24); sphere('fb', .062, (x, y, 3.055), M['glow'], seg=16).visible_shadow = False; cyl('fc', .008, H - 3.18, (x, y, (H + 3.18) / 2), M['iron'], seg=8); lamp('SPOT', (x, y, 2.98), (1, .78, .50), 50, .10, angle=128); lamp('POINT', (x, y, 2.92), (1, .78, .50), 6, .08)
# ---- north: the cutting table with the cloak, the ropes, the hamper and the running order
CX, CY, CT = -6.15, 2.12, .80; table(CX, CY, 1.62, .92, CT, M, 'oak'); empty('cloak', (CX, CY, CT + .0004)); pinrail(-5.22, -4.34, 2.50, M, H - .24, 1.02, -1, 5); box('bb', (1.98, .034, 1.86), (-9.10, W - .017, 1.72), wood, bevel=.008); empty('bill', (-9.10, W - .0590, 1.72))
hx, hy = -7.52, 2.38; box('ha', (.74, .48, .42), (hx, hy, .215), M['canvas'], bevel=.02); [box('hb', (.77, .50, .035), (hx, hy, z), oak, bevel=.008, grain=False) for z in (.030, .225, .415)]; [box('hc', (.035, .505, .43), (hx + q * .24, hy, .215), M['brown'], bevel=.004, grain=False) for q in (-1, 1)]; empty('guide', (hx, hy - .03, .4330), (0, 0, 0))
trunk((-10.76, 2.34, 0), (.66, .50, .46), 0, M); dove(-10.70, 2.34, .462, -20, M); dove(-10.90, 2.40, .462, 40, M, .94); playbill('y', W, -7.52, 1.80, 1, M, -1, .76)
# ---- south: the linking rings, with a star cabinet on each side
empty('rings', (-7.55, -W + .0250, 1.64), (0, 0, 180)); starcab(-9.58, -2.28, 180, M); starcab(-4.92, -2.28, 180, M, cloth_='velvet')
# ---- east: scenery that's waiting its turn
flatback(-4.44, 1.92, -90, 1.30, 2.90, M, 4); worklight(-4.62, -1.42, M, 1.72, 20)
for s in (-1, 1): box('ja', (.040, .13, TE + .10), (X1 - .020, s * (HE + .065), (TE + .10) / 2), oak, bevel=.008, grain=False); wall('y', s * HE, X1, XE, 0, TE, M['velvet'], face=-s)
box('jh', (.045, 2 * HE + .30, .15), (X1 - .0225, 0, TE + .075), oak, bevel=.010, grain=False); slab(X1, XE, -HE, HE, TE, M['velvet'], up=False); slab(X1, XE, -HE, HE, 0, M['boards'])
# ---- west: the curtain. The game draws the part that goes up; the rest of it hangs at the sides
for s in (-1, 1): a, b = sorted((s * (HW + .02), s * (W - .02))); fall('x', X0 + .13, a, b, .02, H - .30, M, 'velvet', .050, .19, .2, 7, s + 3); wall('y', s * HW, XM, X0, 0, TW, M['velvet'], face=-s)
cyl('cr', .030, 2 * W - .1, (X0 + .13, 0, H - .32), M['iron'], seg=14, rot=(90, 0, 0)); fall('x', X0 + .16, -HW - .16, HW + .16, TW - .03, H - .34, M, 'velvet', .046, .19, .2, 4, 8); slab(XM, X0, -HW, HW, TW, M['velvet'], up=False); slab(XM, X0, -HW, HW, 0, M['boards']); empty('curtain', (X0 + .13, 0, 0), (0, 0, 90))
empty('steps', (X0 + .30, -1.70, 1.62), (0, 0, 90)); tube('pr', [(X0 + .42, 1.62, H - .3), (X0 + .42, 1.62, 1.2), (X0 + .42, 1.62, .62)], .014, M['rope'], seg=2); lathe('tz', [(0, .66), (.030, .65), (.042, .60), (.030, .56), (.038, .54), (.050, .40), (0, .40)][::-1], (X0 + .42, 1.62, 0), M['gilt'], seg=18)
lamp('AREA', (-7.7, 0, H - .30), (1, .84, .62), 46, 4.6, (0, 0, 0), 3.0); lamp('AREA', (-7.7, 1.2, 2.9), (1, .82, .58), 16, 3.4, (-34, 0, 0), .5); lamp('AREA', (-7.7, -1.2, 2.9), (1, .82, .58), 16, 3.4, (34, 0, 0), .5); lamp('POINT', (-10.2, .5, 2.3), (1, .80, .56), 12, .2); lamp('POINT', (-4.02, 0, 2.15), (1, .74, .44), 1.0, .08); lamp('POINT', (-11.40, 0, 2.3), (1, .74, .44), 1.0, .08)
finish_room('theatre_wings', 2048, 192)
