"""Samurai Castle, section 1: the Hall of Armour, with an alcove that isn't what it seems."""
from samurai import *
random.seed(91); reset(); X0, X1, W, H = -3.5, 3.5, W3, 3.15; M = mats(); wood, gold, black = M['wood'], M['gold'], M['black']
slab(X0, X1, -W, W, 0, M['floor']); coffer(X0, X1, -W, W, H, M, 7, 6)
for x in (-1.75, 1.75): box('bg', (.24, 2 * W - .02, .22), (x, 0, H - .13 - .10), wood, bevel=.012)
# straw mats down the middle, laid the lucky way so four corners never meet
a = .90; tatami([(-2.1, -1.2, -.9, .9), (-1.2, .6, 0, .9), (-1.2, .6, -.9, 0), (.6, 1.5, -.9, .9)], M)
box('mtb', (3.74, .050, .034), (-.30, .926, .017), black, bevel=.004, grain=False); box('mtb', (3.74, .050, .034), (-.30, -.926, .017), black, bevel=.004, grain=False); [box('mtc', (.050, 1.90, .034), (x, 0, .017), black, bevel=.004, grain=False) for x in (-2.128, 1.528)]
R = (.10, 1.02, 2.42)
# north: timber wall, a window of glowing paper, and the board for the old sum
framed('y', W, X0, X1, H, M, -1, posts=(X0 + .055, -2.72, -.28, 2.26, X1 - .055), rails=R)
for q in (-.61, .61): shoji('y', W - .021, -1.50 + q, 1.085, 1.20, 1.27, M, -1, cols=4, rows=5)
# south: gold screens from end to end, pines and cranes on gold leaf
framed('y', -W, X0, X1, H, M, 1, posts=(X0 + .055, X1 - .055), rails=R)
n = 6; pw = (X1 - X0 - .22) / n
for i in range(n):
    x = X0 + .11 + pw * (i + .5); plane('gs', pw - .05, 1.25, (x, -W + .036, 1.72), M['screen'], rot=(0, 0, 180), uv=((n - 1 - i) / n, .02, (n - i) / n, .98)); box('gb', (pw - .002, .030, 1.31), (x, -W + .0185, 1.72), black, bevel=0, grain=False)
    for q in (-1, 1): box('ge', (.024, .040, 1.31), (x + q * (pw / 2 - .012), -W + .030, 1.72), black, bevel=.004, grain=False)
    for q in (-1, 1): box('ge', (pw - .05, .040, .030), (x, -W + .030, 1.72 + q * .64), black, bevel=.004, grain=False)
# east: the great doors, barred for the night, with banners
framed('x', X1, -W, W, H, M, -1, posts=(-W + .055, -1.02, 1.02, W - .055), rails=R)
for q in (-1, 1):
    box('gd', (.070, .955, 2.30), (X1 - .060, q * .4825, 1.15), M['boards'], bevel=.006); [box('gi', (.014, .955, .070), (X1 - .100, q * .4825, z), M['iron'], bevel=.004, grain=False) for z in (.30, 1.15, 2.0)]
    for z in (.30, 1.15, 2.0): [sphere('gs', .024, (X1 - .108, q * (.12 + .18 * k), z), gold, seg=10, scale=(.5, 1, 1)) for k in range(5)]
    ring(.070, .018, 0, (X1 - .115, q * .16, 1.40), M['iron'], h=.018); bpy.context.object.rotation_euler = (0, rad(-90), 0)
box('bar', (.085, 1.62, .115), (X1 - .150, 0, 1.08), M['cedar'], bevel=.010); [box('brk', (.13, .070, .19), (X1 - .13, q * .50, 1.06), M['iron'], bevel=.008, grain=False) for q in (-1, 1)]
for q, k in ((-1, 'flag0'), (1, 'flag1')): cyl('fr', .014, .66, (X1 - .13, q * 2.02, 2.36), black, seg=10, rot=(90, 0, 0)); [sphere('fk', .026, (X1 - .13, q * 2.02 + r * .34, 2.36), gold, seg=10) for r in (-1, 1)]; plane('fl', .56, 2.02, (X1 - .13, q * 2.02, 1.34), M[k], rot=(0, 0, -90)); box('flb', (.004, .555, 2.015), (X1 - .1265, q * 2.02, 1.34), M['linen'], bevel=0, grain=False); [box('fb', (.05, .03, .03), (X1 - .10, q * 2.02 + r * .24, 2.36), black, bevel=.003, grain=False) for r in (-1, 1)]
# west: the alcove. Its painted wall slides away.
AW, AH = .86, 2.30; framed('x', X0, -W, W, H, M, 1, posts=(-W + .055, -AW - .055, AW + .055, W - .055), rails=R, gaps=[(-AW, AW, AH)]); BX = X0 - .30; PX = X0 - .70
wall('x', BX, -AW, AW, 0, AH, M['plaster'], [(-DW, DW, 0, DH)], face=1)
for q in (-1, 1): wall('y', q * AW, BX, X0, 0, AH, M['cedar'], face=-q); wall('y', q * DW, PX, BX, 0, DH, M['cedar'], face=-q); box('aj', (.10, .06, DH + .02), (BX + .050, q * (DW + .030), (DH + .02) / 2), black, bevel=.005, grain=False)
slab(BX, X0, -AW, AW, AH, M['cedar'], up=False); slab(PX, BX, -DW, DW, DH, M['cedar'], up=False); slab(PX, X0, -AW, AW, 0, M['floor']); box('al', (.10, 2 * DW + .12, .06), (BX + .050, 0, DH + .030), black, bevel=.005, grain=False)
for q in (-1, 1): box('ap', (.12, .12, H - .02), (X0 + .062, q * (AW + .055), (H - .02) / 2), M['bark'] if q < 0 else wood, bevel=.02)
box('abm', (.10, 2 * AW + .24, .14), (X0 + .055, 0, AH + .06), black, bevel=.008, grain=False); lamp('AREA', (X0 - .02, 0, AH - .06), (1, .78, .50), 6, 1.2, (0, -24, 0), .12)
dx = BX - .055; D = [box('ad', (.050, 2 * DW - .012, DH - .008), (dx, 0, DH / 2), M['leaf'], 'move', bevel=0, grain=False)]; fx = dx + .025; Z0, SH = 1.20, 1.42
D += [plane('sc', .60, SH - .24, (fx + .0095, 0, Z0), M['scroll'], 'move', rot=(0, 0, 90)), box('sb', (.006, .74, SH), (fx + .004, 0, Z0), M['wave'], 'move', bevel=0, grain=False), box('sb2', (.003, .62, SH - .20), (fx + .0075, 0, Z0), M['linen'], 'move', bevel=0, grain=False)] + [cyl('sr', .020, .84, (fx + .022, 0, Z0 + q * SH / 2), black, 'move', seg=14, rot=(90, 0, 0)) for q in (-1, 1)] + [sphere('sk', .026, (fx + .022, r * .43, Z0 - SH / 2), gold, 'move', seg=10) for r in (-1, 1)] + [tube('st', [(fx + .020, -.30, Z0 + SH / 2 + .012), (fx + .012, 0, Z0 + SH / 2 + .13), (fx + .020, .30, Z0 + SH / 2 + .012)], .005, M['cord'], 6, 'move')]
o = join('alcove', D, 'move', (dx, 0, 0)); o['open_loc'] = (0, 2 * DW + .02, 0)
# two suits of armour, one each side
armour(-2.86, 2.30, 42, M, 'navy', 'hemp', 0); armour(-2.86, -2.30, 138, M, 'red', 'wave', 1)
# the board for the sum, on the north wall
CX = .99; box('cb', (2.30, .040, 1.30), (CX, W - .072, 1.74), black, bevel=.010, grain=False); [box('cbe', (2.34, .050, .034), (CX, W - .070, 1.74 + q * .65), gold, bevel=.004, grain=False) for q in (-1, 1)]; empty('cranes', (CX, W - .0925, 1.74))
# the bowls: a low lacquer table on the south side
table(-.32, 1.72, -2.42, -1.56, .84, M, 'red'); empty('bowls', (.70, -1.99, .8405), (0, 0, 180))
# a pile of cushions on a round drum
UX, UY = -1.50, 1.98; lathe('dr', [(0, 0), (.42, 0), (.475, .10), (.500, .24), (.475, .38), (.42, .48), (0, .48)], (UX, UY, 0), M['cedar'], seg=44, smooth=60); [lathe('drt', [(.425, z0), (.440, z0 + .02), (.440, z0 + .04), (.425, z0 + .06), (0, z0 + .06)] if z0 > .3 else [(.40, z0), (.445, z0), (.445, z0 + .055), (.42, z0 + .055)], (UX, UY, 0), black, seg=44) for z0 in (0, .445)]
for k in range(20): a = rad(18 * k); [sphere('dn', .017, (UX + r * math.cos(a), UY + r * math.sin(a), z), gold, seg=8) for r, z in ((.462, .085), (.462, .395))]
empty('cushions', (UX, UY, .5055))
# things along the walls
box('kc', (1.05, .42, .62), (2.60, W - .28, .31), black, bevel=.012, grain=False); [box('kg', (.10, .012, .10), (2.60 + i * .455, W - .494, z), gold, bevel=.003, grain=False) for i in (-1, 1) for z in (.06, .56)]
box('st', (.40, .34, .92), (-.52, -2.62, .46), M['red'], bevel=.012, grain=False); box('stg', (.42, .36, .022), (-.52, -2.62, .885), gold, bevel=.004, grain=False)
for k, (x, y) in enumerate(((3.08, 2.42), (3.08, -2.42))): andon(x, y, M, .86, .28, 12, 0)
for x, y in ((0, 0), (0, 1.5), (0, -1.5)): chochin(x, y, H - .13, M, .17, .42, 'shade', .22, 26)
empty('guide', (-.52, -2.62, .9205), (0, 0, 200)); empty('steps', (X0 + .0525, -1.52, 1.72), (0, 0, 90)); empty('spawn', (2.5, 0, 0))
lamp('AREA', (-1.5, W - .30, 1.75), (1, .84, .60), 20, 2.2, (-78, 0, 0), 1.1); lamp('AREA', (.99, W - 1.0, 2.86), (1, .82, .56), 17, 2.0, (-30, 0, 0), .15); lamp('AREA', (0, -W + 1.05, 2.86), (1, .80, .50), 33, 5.6, (32, 0, 0), .15); lamp('AREA', (.70, -1.4, 2.8), (1, .82, .56), 9, 1.2, (20, 0, 0), .4)
for q in (-1, 1): lamp('SPOT', (-1.4, q * 1.4, 2.7), (1, .84, .62), 76, .08).data.spot_size = rad(62); aim(bpy.context.scene.collection.objects[-1], (-2.86, q * 2.30, 1.1))
finish_room('samurai_hall', 2048, 192)
