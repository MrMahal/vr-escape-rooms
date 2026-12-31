"""Luxury Apartment, section 1: the lounge, with the whole city outside."""
from penthouse import *
random.seed(91); reset(); M = mats(); r = random.Random(7)
X0, X1, H = -3.5, 3.5, 3.0; DW, DH = .62, 2.10; WIN = [(0.0, 6.2)]
room(X0, X1, H, M, (M['plaster'], M['plaster'], M['plaster'], None), wins=WIN); balcony(X0 - .7, X1 + 1.2, M)
wall('x', X0, -W3, W3, 0, H, M['walnut'], [(-DW, DW, 0, DH)], face=1); flutes('x', X0, -W3 + .02, W3 - .02, .10, H - .22, M, 1, gaps=[(-DW - .10, DW + .10)]); link(-4.2, X0, DW, DH, M)
skirt('y', W3, X0, X1, M, -1); skirt('x', X1, -W3, W3, M, -1); skirt('x', X0, -W3, W3, M, 1, [(-DW - .10, DW + .10)])
backdrop('nightview', 45, -26.6, 44.1, 0, 360, (-9, 0, 0), picture('pen_cityp', f'{G}/pen_city.jpg', 1), n=96)
# west: a tall marble chimney breast with a ribbon of fire. The whole slab is the door
for q in (-1, 1): box('cbs', (.13, .10, DH + .10), (X0 + .055, q * (DW + .055), (DH + .10) / 2), M['noir'], bevel=.008, grain=False)
box('cbl', (.13, 2 * DW + .21, .10), (X0 + .055, 0, DH + .055), M['noir'], bevel=.008); box('cbt', (.10, 2 * DW + .21, H - .22 - DH - .11), (X0 + .04, 0, (H - .22 + DH + .11) / 2), M['noir'], bevel=.004)
P = [box('hd', (.05, 2 * DW + .10, DH - .60), (0, 0, .60 + (DH - .60) / 2), M['marble'], 'move', bevel=.004, grain=False), box('hd2', (.05, 2 * DW + .10, .24), (0, 0, .12), M['marble'], 'move', bevel=.004, grain=False), *[box('hd3', (.05, .10, .36), (0, q * (DW), .42), M['marble'], 'move', bevel=.003, grain=False) for q in (-1, 1)], box('hdb', (.012, 2 * DW - .10, .36), (-.018, 0, .42), M['black'], 'move', bevel=0, grain=False), box('hdt', (.035, 2 * DW - .12, .012), (.012, 0, .246), M['brass'], 'move', bevel=.002), box('hdt', (.035, 2 * DW - .12, .012), (.012, 0, .594), M['brass'], 'move', bevel=.002)]
o = join('hiddendoor', P, 'move'); set_origin(o, (0, 0, 0)); o.location = (X0 - .035, 0, .003); o['open_loc'] = (-.06, 1.42, 0); o['ghost'] = 1; empty('flames', (X0 - .030, 0, .262), (0, 0, 90)); empty('breast', (X0 - .008, 0, 1.36), (0, 0, 90))
box('hr', (.62, 1.7, .020), (X0 + .42, 0, .010), M['noir'], bevel=.006, grain=False) if False else None
# north: the row of six hooks, a low cabinet, and a big canvas over the model city
cx = -1.62; box('pr', (2.62, .022, .030), (cx, W3 - .011, 1.86), M['brass'], bevel=.004)
for i in range(6): x = cx - 1.05 + .42 * i; empty(f'hook{i}', (x, W3 - .020, 1.56), (0, 0, 0)); cyl('hk', .008, .024, (x, W3 - .030, 1.848), M['brass'], seg=12, rot=(90, 0, 0))
box('sbt', (2.42, .44, .04), (cx, W3 - .235, .74), M['marble'], bevel=.008); box('sbc', (2.36, .40, .52), (cx, W3 - .215, .46), M['walnut'], bevel=.006); [box('sbl', (.03, .03, .20), (cx + q * 1.12, W3 - .22 + e * .15, .10), M['brass'], bevel=.003, grain=False) for q in (-1, 1) for e in (-1, 1)]
for i in range(4):
    if i != 2: x = cx - .885 + .59 * i; box('sbd', (.57, .02, .46), (x, W3 - .425, .46), M['walnut'], bevel=.005, grain=False); box('sbh', (.012, .024, .20), (x + .22 * (1 if i % 2 == 0 else -1), W3 - .445, .50), M['brass'], bevel=.003, grain=False)
x = cx - .885 + .59 * 2; box('sbn', (.57, .02, .22), (x, W3 - .425, .34), M['walnut'], bevel=.005); o = join('drawer', [box('dr', (.57, .02, .22), (0, 0, 0), M['walnut'], 'move', bevel=.005), box('drh', (.20, .024, .012), (0, -.018, .02), M['brass'], 'move', bevel=.003), box('drb', (.52, .32, .012), (0, .17, -.09), M['oak'], 'move', bevel=0), box('drs', (.012, .32, .14), (-.254, .17, -.03), M['oak'], 'move', bevel=0, grain=False), box('drs', (.012, .32, .14), (.254, .17, -.03), M['oak'], 'move', bevel=0, grain=False)], 'move'); set_origin(o, (0, 0, 0)); o.location = (x, W3 - .425, .575); o['open_loc'] = (0, -.24, 0); empty('drawerin', (x, W3 - .28, .50))
tx, ty = 1.62, 1.98; box('tt', (1.12, 1.06, .045), (tx, ty, .80), M['noir'], bevel=.010, grain=False); box('ttb', (1.13, 1.07, .010), (tx, ty, .775), M['brass'], bevel=.003, grain=False); lathe('tl', [(0, 0), (.36, 0), (.36, .03), (.10, .05), (.085, .12), (.085, .66), (.16, .76), (0, .76)], (tx, ty, 0), M['brass'], seg=36); empty('city', (tx, ty, .8225), (0, 0, 0)); canvas('y', W3, tx, 1.80, 1.36, 1.02, picture('penart0', f'{G}/pen_art0.png', .85), M, -1, 9)
# south-west: the chess table with the city behind it
kx, ky = -2.02, -1.72; box('kt', (.86, .86, .05), (kx, ky, .75), M['walnut'], bevel=.010, grain=False); box('ktb', (.87, .87, .008), (kx, ky, .728), M['brass'], bevel=.002, grain=False); [box('kl', (.045, .045, .73), (kx + q * .36, ky + e * .36, .365), M['black'], bevel=.004, grain=False) for q in (-1, 1) for e in (-1, 1)]; empty('knight', (kx, ky, .7755), (0, 0, 180))
# south-east: the piano; east: the sofa under a round of gold rings
piano((2.30, -2.05, 0), 62, M) if False else piano((1.72, -.98, 0), 188, M)
model('sofa_03', (X1 - .52, .62, 0), -90, .80, budget=6000); model('throw_pillows_01', (X1 - .52, .60, .40), -90, .62, budget=3500) if False else None
canvas('x', X1, .62, 1.78, 1.36, .92, picture('penart2', f'{G}/pen_art2.png', .6), M, -1, 8)
model('side_table_tall_01', (X1 - .32, 1.98, 0), 0, .86, budget=3500); lathe('tb', [(0, 0), (.09, 0), (.10, .02), (.07, .10), (.085, .20), (.05, .30), (.014, .34), (.014, .42), (0, .42)], (X1 - .32, 1.98, .655), M['noir'], seg=28); lathe('ts', [(.10, .22), (.17, 0), (.166, 0), (.096, .22)], (X1 - .32, 1.98, 1.02), M['shade'], seg=30, smooth=70); lamp('POINT', (X1 - .32, 1.98, 1.13), (1, .74, .46), 9, .08)
o = plane('rug', 3.0, 2.0, (-.10, .22, .010), picture('penrug', f'{G}/pen_rug.png', .95), 'static', rot=(-90, 0, 0))
# Winston's own footstool, by the fire
gx, gy = -2.86, 1.42; lathe('of', [(0, .06), (.30, .06), (.33, .10), (.34, .30), (.31, .385), (.24, .41), (0, .41)], (gx, gy, 0), M['teal'], seg=40, smooth=60); lathe('ofb', [(.0, 0), (.28, 0), (.28, .06), (0, .06)], (gx, gy, 0), M['brass'], seg=36); lathe('ofc', [(.335, .09), (.345, .10), (.345, .12), (.335, .13)], (gx, gy, 0), M['brass'], seg=40); empty('guide', (gx, gy, .408), (0, 0, 52))
model('calathea_orbifolia_01', (3.02, 2.66, 0), 0, .01) if False else None
def potplant(x, y, M, s=1.0, seed=1):
    """A tall leafy plant in a brass-banded pot."""
    q = random.Random(seed); lathe('pp', [(0, 0), (.15 * s, 0), (.20 * s, .06), (.21 * s, .36), (.19 * s, .36), (.18 * s, .30), (0, .30)], (x, y, 0), M['ivory'], seg=30, smooth=60); lathe('ppb', [(.206 * s, .06), (.213 * s, .06), (.213 * s, .085), (.206 * s, .085)], (x, y, 0), M['brass'], seg=30); lathe('ppe', [(0, .315), (.18 * s, .315)], (x, y, 0), M['dark'], seg=20)
    leaf = flat('leafgreen', (.030, .115, .045), .42)
    for i in range(22):
        a = q.uniform(0, 6.28); L = q.uniform(.55, 1.15) * s; e = q.uniform(.75, 1.42); b = Vector((x + .05 * math.cos(a), y + .05 * math.sin(a), .31)); V = []; F = []; n = 7; w = .055 * s * q.uniform(.8, 1.3); sd = Vector((-math.sin(a), math.cos(a), 0))
        for k in range(n + 1): t = k / n; d = Vector((math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e))) * L * t + Vector((math.cos(a), math.sin(a), -1.1)) * (.22 * L * t ** 2.4); ww = w * max(.06, math.sin(math.pi * min(1, .06 + max(0, t - .30) / .70 * .94))) if t > .30 else w * .07; V += [tuple(b + d - sd * ww), tuple(b + d + Vector((0, 0, -.18 * ww))), tuple(b + d + sd * ww)]
        for k in range(n): F += [(k * 3, k * 3 + 1, k * 3 + 4, k * 3 + 3), (k * 3 + 1, k * 3 + 2, k * 3 + 5, k * 3 + 4)]
        N = len(V); V += [(vx, vy, vz - .0012) for vx, vy, vz in V]; F += [tuple(N + j for j in reversed(f)) for f in F]; mesh('leaf', V, F, leaf, smooth=70)
potplant(3.02, -2.18, M, 1.0, 3); potplant(.24, 2.62, M, .92, 9)
globe((-.10, .22, H), .13, .52, M, 0); globe((.30, .46, H), .10, .74, M, 0); globe((-.46, .02, H), .11, .66, M, 0); lamp('POINT', (-.08, .22, 1.98), (1, .76, .50), 26, .26)
spots([(-2.4, 2.35), (-.9, 2.35), (1.62, 1.55), (-2.0, -1.2), (2.4, -.4), (-2.6, 0)], M, H, 7)
# bits and pieces: vases, books, a cocktail tray on the cabinet
lathe('va', [(0, 0), (.055, 0), (.095, .07), (.085, .15), (.035, .21), (.030, .27), (.042, .29), (.034, .29), (.022, .26), (0, .22)], (cx - 1.02, W3 - .24, .76), M['noir'], seg=30, smooth=60); lathe('va2', [(0, 0), (.04, 0), (.070, .05), (.060, .10), (.026, .14), (.034, .16), (.026, .16), (0, .12)], (cx - .82, W3 - .22, .76), M['brass'], seg=28, smooth=60)
bx = cx + .86; lathe('tr', [(0, 0), (.17, 0), (.175, .018), (.168, .018), (.165, .006), (0, .006)], (bx, W3 - .24, .76), M['brass'], seg=36); bottle((bx - .06, W3 - .22, .767), (0, 0, 0), flat('winegreen', (.010, .045, .020), .10), M['brass'], .95)
for q in (0, 1, 2): lathe('fl', [(0, 0), (.026, 0), (.026, .003), (.004, .008), (.004, .075), (.017, .095), (.021, .175), (.019, .175), (.015, .098), (0, .084)], (bx + .035 + .045 * (q % 2), W3 - .30 + .055 * q, .767), M['crystal'], seg=16)
empty('spawn', (.55, .10, 0), (0, 0, 90))
# city glow through the glass, warm washes elsewhere
lamp('AREA', (0, -W3 - .30, 1.7), (.52, .56, 1), 60, 6.0, (-90, 0, 0), 2.0); lamp('AREA', (0, 0, H - .06), (1, .80, .56), 40, 5.6, (0, 0, 0), 4.6); lamp('POINT', (X0 + .35, 0, .50), (1, .52, .20), 9, .20); lamp('POINT', (-3.85, 0, 1.6), (1, .72, .46), 4, .1); lamp('AREA', (0, W3 - .9, H - .10), (1, .78, .52), 16, 5.6, (0, 0, 0), .3)
finish_room(bpy.data.objects.remove(bpy.data.objects['nightview']) or 'apartment_lounge', 2048, 224)
