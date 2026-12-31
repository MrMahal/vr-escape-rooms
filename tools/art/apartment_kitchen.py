"""Luxury Apartment, section 2: the kitchen, all marble and copper, with a wall of wine at the end."""
from penthouse import *
random.seed(92); reset(); M = mats(); r = random.Random(11)
X0, X1, H = -11.2, -4.2, 2.9; DW, DH, PX = .62, 2.10, -11.9; WIN = [(-9.35, 3.1)]
room(X0, X1, H, M, (M['marble'], M['plaster'], None, None), wins=WIN, wz=(.44, 2.56)); balcony(X0 - .7, X1 + .3, M)
wall('x', X1, -W3, W3, 0, H, M['walnut'], [(-DW, DW, 0, DH)], face=-1); surround(X1, -1, DW, DH, M); wall('x', X0, -W3, W3, 0, H, M['dark'], [(-DW, DW, 0, DH)], face=1); link(PX, X0, DW, DH, M)
skirt('y', -W3, X0, X1, M, 1, [(-10.9 - .12, -7.8 + .12)]); skirt('x', X1, -W3, W3, M, -1, [(-DW - .08, DW + .08)])
flutes('x', X1, -W3 + .02, W3 - .66, .11, H - .22, M, -1, gaps=[(-DW - .10, DW + .10)])
backdrop('nightview', 45, -26.6, 44.1, 0, 360, (-9, 0, 0), picture('pen_cityp', f'{G}/pen_city.jpg', 1), n=96)
# north: the run of units. fridge, larder, hob with its hood, sink, and the dumb waiter's tall cupboard
UY = W3 - .31; TOP = .90
def unit(x0, x1, z0, z1, mat, d=.60, doors=1, handle='v', y=W3):
    """One cupboard with flat doors and long brass pulls."""
    box('uc', (x1 - x0, d - .022, z1 - z0), ((x0 + x1) / 2, y - (d - .022) / 2, (z0 + z1) / 2), M['black'], bevel=0, grain=False); w = (x1 - x0) / doors
    for i in range(doors):
        x = x0 + w * (i + .5); box('ud', (w - .006, .02, z1 - z0 - .006), (x, y - d + .011, (z0 + z1) / 2), mat, bevel=.004, grain=False)
        if handle == 'v': box('uh', (.012, .024, min(.5, (z1 - z0) * .5)), (x + (w / 2 - .05) * (1 if i % 2 == 0 and doors > 1 else -1), y - d - .008, (z0 + z1) / 2), M['brass'], bevel=.003, grain=False)
        elif handle: box('uh', (min(.5, w * .6), .024, .012), (x, y - d - .008, z1 - .06), M['brass'], bevel=.003)
unit(-5.62, -4.24, .10, 2.55, M['walnut'], doors=2); box('uk', (1.38, .52, .10), (-4.93, W3 - .26, .05), M['black'], bevel=0); box('utt', (1.40, .62, .04), (-4.93, W3 - .31, 2.57), M['walnut'], bevel=.004)
for x0, x1, n in ((-6.62, -5.62, 2), (-7.12, -6.62, 1), (-8.28, -7.12, 2), (-9.28, -8.28, 2)): unit(x0, x1, .10, .86, M['navy'], .58, n, 'h')
box('uk', (3.66, .50, .10), (-7.45, W3 - .25, .05), M['black'], bevel=0); box('wt', (3.66, .64, .04), (-7.45, W3 - .32, TOP - .02), M['marble'], bevel=.006); box('wtu', (3.66, .02, .30), (-7.45, W3 - .010, TOP + .15), M['marble'], bevel=.004) if False else None
hx = -7.70; box('hob', (.86, .50, .012), (hx, W3 - .33, TOP + .006), M['lacquer'], bevel=.004)
for dx, dy, rr in ((-.27, .11, .09), (-.27, -.12, .075), (0, 0, .125), (.27, .11, .075), (.27, -.12, .09)): lathe('hbr', [(rr - .004, 0), (rr, 0), (rr, .0015), (rr - .004, .0015)], (hx + dx, W3 - .33 + dy, TOP + .012), M['steel'], seg=30)
extrude('hood', [(-.56, 0), (.56, 0), (.56, .10), (.24, .42), (.24, 1.02), (-.24, 1.02), (-.24, .42), (-.56, .10)], .46, (hx, W3 - .23, 1.72), M['brass'], rot=(90, 0, 0), bevel=.006); lamp('AREA', (hx, W3 - .30, 1.70), (1, .84, .62), 9, .7, (0, 0, 0), .3)
# copper pans on a rail
cyl('rl', .009, 1.02, (-9.0 + .22, W3 - .10, 1.92), M['brass'], seg=10, rot=(0, 90, 0)); [cyl('rlb', .007, .10, (x, W3 - .05, 1.92), M['brass'], seg=8, rot=(90, 0, 0)) for x in (-9.26, -8.30)]
for i, rr in enumerate((.125, .105, .088, .070)):
    x = -9.14 + .235 * i; z = 1.60 - .02 * i; lathe('pan', [(0, 0), (rr, 0), (rr + .004, .06), (rr, .06), (rr - .004, .004), (0, .004)], (x, W3 - .012 - .0, z), M['copper'], seg=34, rot=(90, 0, 0)); box('panh', (.020, .008, .20), (x, W3 - .070, z + rr + .085), M['brass'], bevel=.003, grain=False); tube('pank', [(x, W3 - .070, z + rr + .18), (x, W3 - .094, z + rr + .20 + .01), (x, W3 - .100, 1.932), (x, W3 - .112, 1.915)], .003, M['brass'], seg=2)
# sink and tap, the cake, a bowl of fruit, a board
box('sk', (.62, .40, .012), (-6.12, W3 - .33, TOP + .001), M['steel'], bevel=.004); box('ski', (.56, .34, .003), (-6.12, W3 - .33, TOP + .0085), M['black'], bevel=0); tube('tap', [(-6.12, W3 - .09, TOP), (-6.12, W3 - .09, TOP + .30), (-6.12, W3 - .13, TOP + .38), (-6.12, W3 - .22, TOP + .39), (-6.12, W3 - .28, TOP + .35), (-6.12, W3 - .29, TOP + .28)], .013, M['brass'], seg=3); lathe('tapb', [(0, 0), (.026, 0), (.026, .02), (.014, .03), (0, .03)], (-6.12, W3 - .09, TOP), M['brass'], seg=20)
lathe('cs', [(0, 0), (.07, 0), (.02, .03), (.018, .11), (.15, .13), (.155, .14), (0, .14)], (-6.86, W3 - .34, TOP), M['ivory'], seg=36); model('strawberry_chocolate_cake', (-6.86, W3 - .34, TOP + .140), 20, 1.1, budget=5000)
lathe('fb', [(0, 0), (.06, 0), (.075, .012), (.14, .085), (.136, .088), (.07, .018), (0, .014)], (-8.62, W3 - .32, TOP), M['brass'], seg=36); [sphere('fr', .036, (-8.62 + .058 * math.cos(a), W3 - .32 + .058 * math.sin(a), TOP + .052), flat(f'fruit{i % 3}', ((.62, .06, .04), (.80, .42, .04), (.36, .46, .06))[i % 3], .35), seg=14) for i, a in enumerate([k * 1.2566 for k in range(5)])]; sphere('fr', .037, (-8.62, W3 - .32, TOP + .098), flat('fruit1', (.80, .42, .04), .35), seg=14)
# the dumb waiter: a tall walnut cupboard with a brass hatch, a dial over it and three buttons
wx = -9.92; wz0, wz1, ww = .94, 1.60, .74; box('dwl', (1.24, .62, wz0 - .04), (wx, UY, (wz0 - .04) / 2), M['walnut'], bevel=.006, grain=False); box('dwt', (1.24, .62, 2.62 - wz1), (wx, UY, (2.62 + wz1) / 2), M['walnut'], bevel=.006, grain=False); box('dws', (1.26, .66, .04), (wx, UY - .02, wz0 - .02), M['marble'], bevel=.006)
for q in (-1, 1): box('dwj', ((1.24 - ww) / 2, .62, wz1 - wz0), (wx + q * (ww / 2 + (1.24 - ww) / 4), UY, (wz0 + wz1) / 2), M['walnut'], bevel=0, grain=False); box('dwb', (.022, .03, wz1 - wz0 + .04), (wx + q * (ww / 2 + .006), UY - .312, (wz0 + wz1) / 2 + .01), M['brass'], bevel=.003, grain=False)
box('dwb', (ww + .034, .03, .022), (wx, UY - .312, wz1 + .006), M['brass'], bevel=.003); box('dwi', (ww, .02, wz1 - wz0), (wx, W3 - .03, (wz0 + wz1) / 2), M['black'], bevel=0, grain=False); box('dwg', (ww - .1, .02, .012), (wx, UY + .20, wz1 - .008), M['cove'], bevel=0)
o = join('hatch', [box('ht', (ww - .004, .016, (wz1 - wz0) / 2 - .004), (0, 0, 0), M['brass'], 'move', bevel=.004, grain=False), box('hth', (.22, .024, .014), (0, -.018, -.10), M['black'], 'move', bevel=.004)], 'move'); set_origin(o, (0, 0, 0)); o.location = (wx, UY - .286, wz0 + (wz1 - wz0) * .25); o['open_loc'] = (0, 0, -(wz1 - wz0) / 2 - .02); o['ghost'] = 1
o = join('hatch2', [box('ht', (ww - .004, .016, (wz1 - wz0) / 2 - .004), (0, 0, 0), M['brass'], 'move', bevel=.004, grain=False)], 'move'); set_origin(o, (0, 0, 0)); o.location = (wx, UY - .286, wz0 + (wz1 - wz0) * .75); o['open_loc'] = (0, 0, (wz1 - wz0) / 2 + .02); o['ghost'] = 1
empty('waiter', (wx, UY - .312, 2.02), (0, 0, 0)); empty('waiterin', (wx, UY + .02, wz0 + .002), (0, 0, 0)); unit(-11.18, -10.54, .10, 2.55, M['walnut'], .60, 1); box('uk', (.64, .50, .10), (-10.86, W3 - .25, .05), M['black'], bevel=0); box('utt', (.66, .62, .04), (-10.87, W3 - .31, 2.57), M['walnut'], bevel=.004)
# the island
ix, iy = -7.55, .38; box('ic', (2.06, .84, .80), (ix, iy, .46), M['navy'], bevel=.006, grain=False); box('ik', (1.96, .74, .06), (ix, iy, .03), M['black'], bevel=0); box('it', (2.24, 1.02, .05), (ix, iy, .885), M['marble'], bevel=.010); [box('iw', (.03, 1.02, .87), (ix + q * 1.105, iy, .435), M['marble'], bevel=.004, grain=False) for q in (-1, 1)]
for i in range(4): box('id', (.50, .018, .72), (ix - .765 + .51 * i, iy - .425, .46), M['navy'], bevel=.005, grain=False); box('idh', (.30, .022, .012), (ix - .765 + .51 * i, iy - .440, .77), M['brass'], bevel=.003)
empty('choc', (ix - .12, iy - .14, .9105), (0, 0, 0)); empty('guide', (ix + .84, iy + .16, .9105 + .075), (0, 0, 38)); lathe('gc', [(0, 0), (.20, 0), (.235, .025), (.235, .05), (.20, .075), (0, .070)], (ix + .84, iy + .16, .9105), M['rust'], seg=36, smooth=70)
for i in range(3): globe((ix - .62 + .62 * i, iy, H), .085, .62, M, 10, (1, .76, .50))
# south: the patch board, and a breakfast table by the window
sx = -6.05; box('pbb', (1.16, .045, 1.16), (sx, -W3 + .022, 1.48), M['black'], bevel=.008, grain=False); box('pbr', (1.20, .030, 1.20), (sx, -W3 + .015, 1.48), M['brass'], bevel=.004, grain=False); empty('wires', (sx, -W3 + .046, 1.48), (0, 0, 180)); box('pbs', (1.10, .20, .035), (sx, -W3 + .10, .84), M['walnut'], bevel=.006); lamp('AREA', (sx, -W3 + .80, 2.62), (1, .84, .62), 11, 1.0, (-22, 0, 0), .2)
model('coffee_table_round_01', (-9.35, -1.95, 0), 0, .72, budget=3500) if False else None
bx, by = -9.30, -1.86; lathe('bt', [(0, 0), (.24, 0), (.25, .015), (.05, .035), (.035, .10), (.035, .66), (.10, .72), (0, .72)], (bx, by, 0), M['brass'], seg=36); lathe('btt', [(0, 0), (.46, 0), (.47, .012), (.46, .03), (0, .03)], (bx, by, .72), M['marble'], seg=56)
model('modern_arm_chair_01', (bx - .92, by + .05, 0), 78, .86, budget=5000); model('modern_arm_chair_01', (bx + .92, by - .02, 0), -80, .86, budget=5000)
lathe('vs', [(0, 0), (.04, 0), (.06, .06), (.045, .16), (.022, .22), (.030, .25), (.024, .25), (.016, .21), (0, .12)], (bx + .02, by + .02, .75), M['noir'], seg=28, smooth=60)
for i in range(7): a = i * .9; tube('st', [(bx + .02, by + .02, .97), (bx + .02 + .05 * math.cos(a), by + .02 + .05 * math.sin(a), 1.10), (bx + .02 + .10 * math.cos(a), by + .02 + .10 * math.sin(a), 1.20 + .03 * (i % 3))], .0024, flat('stem', (.05, .12, .05), .6), seg=2); sphere('ro', .026, (bx + .02 + .10 * math.cos(a), by + .02 + .10 * math.sin(a), 1.215 + .03 * (i % 3)), flat('rose', (.62, .05, .08), .7), seg=10, scale=(1, 1, .85))
# west: wine from floor to ceiling. The middle of it is the way through
for a0, a1, s in ((-W3 + .02, -DW - .06, 3), (DW + .06, W3 - .66, 5)): winerack(X0, a0, a1, .12, H - .22, M, 1, seed=s)
for q in (-1, 1): box('wp', (.24, .055, H - .22), (X0 + .12, q * (DW + .030), (H - .22) / 2), M['brass'], bevel=.004, grain=False)
box('wph', (.24, 2 * DW + .02, .05), (X0 + .12, 0, DH + .05), M['brass'], bevel=.004); winerack(X0, -DW, DW, DH + .09, H - .22, M, 1, seed=8); o = join('winedoor', winerack(0, -DW + .006, DW - .006, .012, DH - .01, M, 1, 'move', 9), 'move'); set_origin(o, (0, 0, 0)); o.location = (X0 - .002, 0, 0); o['open_loc'] = (0, 0, -2.12); o['ghost'] = 1
box('wl', (.02, W3 * 2 - .7, .10), (X0 + .10, -.30, .05), M['black'], bevel=0, grain=False) if False else None
for y in (-1.8, -.0, 1.5): lamp('AREA', (X0 + .75, y, H - .10), (1, .78, .52), 9, .9, (0, -24, 0), .2)
spots([(-5.2, -.9), (-5.2, 1.6), (-10.3, -.6), (-10.3, 1.4), (-6.6, 1.7), (-8.8, 1.7)], M, H, 7)
empty('spawn', (-4.75, 0, 0), (0, 0, 90))
lamp('AREA', (-9.35, -W3 - .30, 1.6), (.52, .56, 1), 34, 3.0, (-90, 0, 0), 2.0); lamp('AREA', (-7.7, 0, H - .06), (1, .82, .60), 34, 5.4, (0, 0, 0), 4.4); lamp('POINT', (-11.55, 0, 1.6), (1, .72, .46), 4, .1)
finish_room(bpy.data.objects.remove(bpy.data.objects['nightview']) or 'apartment_kitchen', 2048, 224)
