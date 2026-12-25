"""Wizard's Academy, section 2: the library of portraits."""
from castle import *; import art2d
random.seed(22); reset(); G = f'{ASSETS}/gen'; art2d.books(); art2d.damask(f'{G}/damask_plum.png', (62, 38, 68), (98, 64, 98))
if not os.path.exists(f'{G}/night.png'): art2d.nightsky(f'{G}/night.png')
X0, X1, W, EV, RG = -11.3, -4.10, 3.1, 3.25, 4.75                    # eaves and ridge
_lamp = lamp
def lamp(k, at, col, power, *a, **q): _lamp(k, at, col, power * 3.0, *a, **q)
wood = tex('medieval_wood', 1.2, tint=(.36, .21, .12), key='libwood', nor=.7); case = tex('fine_grained_wood', 1.4, tint=(.34, .18, .10), key='libcase', nor=.4); floor = tex('herringbone_parquet', 1.6, tint=(.30, .165, .095), key='libfloor'); paper = picture('damaskplum', f'{G}/damask_plum.png', .78); paper['tile'] = .95; cut = tex('rock_pitted_mossy', 1.6, tint=(.40, .385, .375), key='cellcut', nor=.7); boards = tex('old_wood_floor', 1.4, tint=(.30, .19, .13), key='libboards', nor=.7)
gold = flat('gold', (.78, .52, .18), .32, 1.0); iron = flat('iron', (.05, .05, .055), .45, .9); wax = flat('wax', (.78, .70, .54), .55); velvet = tex('velour_velvet', .6, tint=(.24, .03, .10), key='toadvelvet', nor=.6); rug = tex('velour_velvet', 1.0, tint=(.09, .15, .34), key='librug', nor=.6); book = picture('books', f'{G}/books.png', .62); dark = flat('darkhole', (.012, .010, .014), 1)
DW, DH, DR = .58, 2.30, .75; PW, PH = 1.16, 2.36                     # way in; painting door
slab(X0, X1, -W, W, 0, floor); wall('y', W, X0, X1, 0, EV, paper, face=-1); wall('y', -W, X0, X1, 0, EV, paper, face=1)
gab = [(-W, 0), (W, 0), (W, EV), (0, RG), (-W, EV)]; OCZ, OCR = 3.62, .46
extrude('ge', gab, .02, (X1 + .01, 0, 0), paper, rot=(90, 0, 90), holes=[gothic(DW, DH, DR)]); extrude('gw', gab, .02, (X0 - .01, 0, 0), paper, rot=(90, 0, 90), holes=[[(-PW / 2, .10), (PW / 2, .10), (PW / 2, .10 + PH), (-PW / 2, .10 + PH)], circle(OCR, 40, 0, OCZ)])
for q in (-1, 1): mesh('slope', [(X0, q * W, EV), (X1, q * W, EV), (X1, 0, RG), (X0, 0, RG)], [(0, 1, 2, 3) if q > 0 else (3, 2, 1, 0)], boards)
an = math.degrees(math.atan2(RG - EV, W)); L = math.hypot(W, RG - EV)
for i in range(5):
    x = X0 + .10 + i * (X1 - X0 - .20) / 4
    box('tie', (.16, 2 * W, .20), (x, 0, EV - .04), wood, bevel=.016); box('king', (.12, .12, RG - EV - .10), (x, 0, (RG + EV) / 2), wood, bevel=.012, grain=False)
    for q in (-1, 1): box('raf', (.14, L - .06, .13), (x, q * W / 2, (EV + RG) / 2 - .075), wood, bevel=.012, rot=(-q * an, 0, 0)); box('brk', (.10, .10, .44), (x, q * (W - .16), EV - .27), wood, bevel=.010, rot=(q * 42, 0, 0), grain=False)
box('ridge', (X1 - X0 - .02, .12, .16), ((X0 + X1) / 2, 0, RG - .13), wood, bevel=.012)
for q in (-1, 1): box('pl', (X1 - X0 - .02, .12, .12), ((X0 + X1) / 2, q * (W - .06), EV + .10), wood, bevel=.012)
panelling('y', W, X0, X1, -1, case, top=1.02); panelling('y', -W, X0, X1, 1, case, top=1.02); panelling('x', X1, -W, W, -1, case, top=1.02, gaps=[(-DW - .20, DW + .20)]); panelling('x', X0, -W, W, 1, case, top=1.02, gaps=[(-.78, .78)])
surround(X1, DW, DH, DR, .20, .14, cut, -1)
# round window high in the west gable
t = [k * math.pi / 4 for k in range(9)]; lathe('oc', [(OCR - .01, -.12), (OCR - .01, .0), (OCR + .02, .05), (OCR + .10, .05), (OCR + .12, .0), (OCR + .12, -.005)], (X0, 0, OCZ), cut, seg=40, rot=(0, 90, 0))
for a in (0, 90): box('ocb', (.03, .03, 2 * OCR), (X0 - .05, 0, OCZ), iron, rot=(a, 0, 0), bevel=.004)
n = plane('night', 5, 2.5, (X0 - .50, 0, OCZ + .55), picture('nightp', f'{G}/night.png', 1), 'dyn', rot=(0, 0, 90)); n['unlit'] = 1; n['nobake'] = 1; empty('moon', (X0 - .42, -.12, OCZ + .06), (0, 0, 90))
# the painting that is really a door
F = []; z0 = .10
for q in (-1, 1): F.append(box('pf', (.07, .11, PH + .22), (X0 + .055, q * (PW / 2 + .035), z0 + PH / 2), gold, 'move', bevel=.018, grain=False)); F.append(box('pf2', (.035, .03, PH + .02), (X0 + .066, q * (PW / 2 - .032), z0 + PH / 2), gold, 'move', bevel=.008, grain=False))
for z in (z0 - .035, z0 + PH + .035): F.append(box('pf', (.07, PW + .18, .11), (X0 + .055, 0, z), gold, 'move', bevel=.018)); 
for y in (-1, 1):
    for z in (z0 - .035, z0 + PH + .035): F.append(sphere('pk', .060, (X0 + .072, y * (PW / 2 + .035), z), gold, 'move', 14, (.7, 1, 1)))
F.append(box('pb', (.03, PW + .02, PH + .02), (X0 + .025, 0, z0 + PH / 2), case, 'move', bevel=0)); o = join('painting', F, 'move', (X0 + .02, PW / 2 + .09, 0)); o['open_rot'] = (0, 0, 100); o['ghost'] = 1; empty('paintface', (X0 + .043, 0, z0 + PH / 2), (0, 0, 90))
PX = X0 - .70
for q in (-1, 1): wall('y', q * PW / 2, PX, X0, .0, z0 + PH, cut, face=-q)
slab(PX, X0, -PW / 2, PW / 2, z0 + PH, cut, up=False); slab(PX, X0, -PW / 2, PW / 2, z0, floor); wall('x', X0, -PW / 2, PW / 2, 0, z0, wood, face=1)
# four portraits, south wall
for i in range(4):
    x = X1 - 1.42 - i * 1.32; z = 1.92; w, h = .80, 1.02
    for q in (-1, 1): box('fr', (.085, .05, h + .15), (x + q * (w / 2 + .030), -W + .030, z), gold, bevel=.016, grain=False)
    for q in (-1, 1): box('fr', (w + .145, .05, .085), (x, -W + .030, z + q * (h / 2 + .030)), gold, bevel=.016)
    for q in (-1, 1):
        for r in (-1, 1): sphere('fk', .038, (x + q * (w / 2 + .03), -W + .056, z + r * (h / 2 + .03)), gold, seg=12, scale=(1, .6, 1))
    box('fb', (w + .02, .02, h + .02), (x, -W + .012, z), case, bevel=0); empty(f'portrait{i}', (x, -W + .025, z), (0, 0, 180)); box('fp', (.78, .024, .30), (x, -W + .024, z - h / 2 - .27), gold, bevel=.006); empty(f'plaque{i}', (x, -W + .038, z - h / 2 - .27), (0, 0, 180)); empty(f'pocket{i}', (x, -W + .10, z - h / 2 + .04), (0, 0, 180))
    cyl('pl', .008, .22, (x, -W + .13, z + h / 2 + .17), gold, seg=8, rot=(66, 0, 0)); cyl('pl2', .022, .34, (x, -W + .22, z + h / 2 + .20), gold, seg=12, rot=(0, 90, 0)); lamp('AREA', (x, -W + .24, z + h / 2 + .17), (1, .76, .46), 5, .30, (-22, 0, 0), .06)
# skyline painting and the console the candles float over, north wall
SX, SZ, SW, SH = -6.30, 1.98, 2.50, 1.30
for q in (-1, 1): box('sf', (.10, .06, SH + .18), (SX + q * (SW / 2 + .035), W - .035, SZ), gold, bevel=.018, grain=False); box('sf', (SW + .17, .06, .10), (SX, W - .035, SZ + q * (SH / 2 + .035)), gold, bevel=.018)
box('sb', (SW + .02, .02, SH + .02), (SX, W - .012, SZ), case, bevel=0); empty('skyline', (SX, W - .025, SZ))
box('cs', (2.70, .44, .06), (SX, W - .27, .90), wood, bevel=.014); box('cs2', (2.54, .36, .12), (SX, W - .27, .81), case, bevel=.008)
for q in (-1, 1):
    for r in (-1, 1): lathe('cl', [(0, 0), (.035, 0), (.045, .05), (.026, .12), (.034, .40), (.046, .60), (.030, .70), (.046, .752), (0, .752)], (SX + q * 1.18, W - .27 + r * .13, 0), case, seg=16)
for i in range(5): x = SX + 1.0 - i * .50; lathe('cd', [(0, 0), (.075, 0), (.080, .010), (.060, .018), (0, .012)], (x, W - .26, .93), gold, seg=26); empty(f'cand{i}', (x, W - .26, .945), (0, 0, 0))
# books, books, books
for nm, x, y, w, r, sd in (('bc1', X1, 1.98, 1.90, 180, 3), ('bc2', X1, -1.98, 1.90, 180, 4), ('bc3', X0, 2.02, 1.90, 0, 5), ('bc4', X0, -2.02, 1.90, 0, 6)):
    o, _, _ = bookcase(nm, 0, 0, w, case, book, height=2.86, seed=sd); set_origin(o, (0, 0, 0)); o.rotation_euler = (0, 0, rad(r)); o.location = (x, y, 0)
o, _, _ = bookcase('bc5', 0, 0, 2.60, case, book, height=2.86, seed=8); set_origin(o, (0, 0, 0)); o.rotation_euler = (0, 0, rad(-90)); o.location = (-9.52, W, 0)
r = random.Random(4)
for x, y, n, a in ((X1 - .72, -2.55, 7, 20), (-10.55, -2.62, 6, -30), (-10.6, 2.45, 8, 50)): books_obj('st', [(x + r.uniform(-.02, .02), y + r.uniform(-.02, .02), .0, a + r.uniform(-14, 14), 0, .30, .001, .001, 1, 1)][:0] , book) if 0 else [box('stk', (.17 + r.uniform(0, .05), .24 + r.uniform(0, .04), .042), (x, y, .022 + k * .0435), flat(f'cl{(k * 3 + n) % 6}', ((.20, .04, .04), (.04, .10, .16), (.08, .15, .07), (.17, .10, .04), (.13, .05, .15), (.05, .05, .07))[(k * 3 + n) % 6], .6), rot=(0, 0, a + r.uniform(-16, 16)), bevel=.006) for k in range(n)]
# the rune table on a round rug
RX, RY = -8.35, 0; lathe('rug', [(0, 0), (1.55, 0), (1.55, .010), (0, .012)], (RX, RY, .001), rug, seg=64); lathe('rug2', [(1.38, .0125), (1.42, .0135), (1.46, .0125)], (RX, RY, .001), gold, seg=64)
lathe('rt', [(0, 0), (.40, 0), (.42, .05), (.30, .10), (.15, .18), (.12, .50), (.20, .70), (.52, .78), (.66, .80), (.68, .84), (.66, .88), (0, .88)], (RX, RY, .012), cut, seg=48); lathe('rtg', [(.60, .8925), (.615, .8965), (.63, .8925)], (RX, RY, 0), gold, seg=48)
for i in range(9): c, rr = i % 3, i // 3; empty(f'rune{i}', (RX + .26 - rr * .26, RY - .26 + c * .26, .892))
# reading corner and toad
model('ArmChair_01', (-5.15, 1.50, 0), 200, 1.0, budget=4500); model('wooden_stool_01', (-5.05, -1.45, 0), 60, 1.12, budget=2000)
hs = max((o.matrix_world @ Vector(c)).z for o in bpy.data.objects if o.type == 'MESH' and 'stool' in o.name.lower() for c in o.bound_box); lathe('cush', [(0, 0), (.15, .004), (.18, .03), (.165, .058), (.09, .07), (0, .062)], (-5.05, -1.45, hs - .002), velvet, seg=28); empty('guide', (-5.05, -1.45, hs + .060), (0, 0, 128))
# chandelier and candles
for x in (-6.3, -10.0): model('lantern_chandelier_01', (x, 0, 3.02), 0, .80, budget=4500); cyl('lch', .008, EV - .14 - 3.02 + .02, (x, 0, 3.02 + (EV - .14 - 3.02) / 2), iron, seg=8) if 0 else None; empty(f'flame_l{x}', (x, 0, 2.61), size=.06)
cluster('a', (-10.35, -1.65, 0), wax, 6, 8, .13, (.08, .34)); cluster('b', (X1 - .55, 1.0, 0), wax, 5, 5, .11, (.08, .30)); cluster('c', (SX + 1.16, W - .27, .93), wax, 3, 6, .05, (.05, .12)); cluster('d', (SX - 1.16, W - .27, .93), wax, 3, 7, .05, (.05, .12))
empty('spawn', (-4.75, 0, 0), (0, 0, 90))
for x in (-6.3, -10.0): lamp('POINT', (x, 0, 2.45), (1, .70, .40), 62, .25)
lamp('POINT', (RX, 0, 2.5), (1, .74, .46), 24, .3); lamp('POINT', (-10.35, -1.6, .5), (1, .60, .28), 18, .12); lamp('POINT', (X1 - .6, 1.0, .5), (1, .60, .28), 16, .12); lamp('POINT', (SX + 1.15, W - .4, 1.18), (1, .62, .32), 9, .06); lamp('POINT', (SX - 1.15, W - .4, 1.18), (1, .62, .32), 9, .06); lamp('AREA', (SX, W - .9, 2.95), (1, .78, .52), 26, .9, (48, 0, 0), .3)
s = lamp('SPOT', (X0 - .30, 0, OCZ + .4), (.50, .62, 1), 420, .18) if 0 else lamp('AREA', (X0 + .12, 0, OCZ), (.48, .60, 1), 42, .8, (0, -62, 0)); lamp('POINT', (PX + .35, 0, 1.8), (1, .7, .4), 3, .1)
finish_room('wizard_library', 2048, 224)
