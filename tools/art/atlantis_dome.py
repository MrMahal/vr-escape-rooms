"""Lost City of Atlantis, section 3: a glass dome on a ledge above the sleeping city."""
from atlantis import *; from atlantis import _finish
random.seed(173); reset(); CX, AP = -15.35, 3.45; CR = AP / math.cos(rad(22.5)); HS = AP * math.tan(rad(22.5)); M = mats(); marble, gold, bronze, verd = M['marble'], M['gold'], M['bronze'], M['verd']; DW_, DT = .70, 2.34; ZS, RD = 2.58, 2.12; XE = CX + AP; LOW = .92
def side(a, build):
    """Make a piece of wall as if it stood at y = 0 facing -y, then turn it into place on the side that lies at angle a."""
    m = mark(); build(); o = join('sd', [q for q in bpy.data.objects if q not in m and q.type == 'MESH'], 'static', (0, 0, 0)); o.location = (CX + AP * math.cos(rad(a)), AP * math.sin(rad(a)), 0); o.rotation_euler = (0, 0, rad(a - 90)); bpy.context.view_layer.update(); return o
pt = lambda a, r, z: (CX + r * math.cos(rad(a)), r * math.sin(rad(a)), z)
V8 = [pt(22.5 + 45 * i, CR, 0) for i in range(8)]; sheet('flr', V8, [tuple(range(8))], [((p[0] - CX) / 6.9 + .5, p[1] / 6.9 + .5) for p in V8], M['floor_dome'])
# ---- three solid sides by the door, five of glass
def solid(cut=()): wall('y', 0, -HS, HS, 0, ZS, marble, face=-1); dado('y', 0, -HS + .06, HS - .06, M, -1, h=.74, step=.8, cut=cut); border('y', 0, -HS, HS, ZS - .15, .20, M, -1)
def open_():
    box('lw', (2 * HS, .22, LOW - .05), (0, .11, (LOW - .05) / 2), marble, bevel=0, grain=False); dado('y', 0, -HS + .06, HS - .06, M, -1, h=.60, step=.95); border('y', 0, -HS, HS, .755, .18, M, -1); box('lc', (2 * HS + .10, .30, .055), (0, .07, LOW - .0270), marble, bevel=.014, grain=False); box('lr', (2 * HS, .08, .040), (0, .030, LOW + .020), verd, bevel=.008, grain=False); [box('mu', (.045, .065, ZS - LOW), (q * HS / 2.9, .030, (ZS + LOW) / 2), verd, bevel=.007, grain=False) for q in (-1, 1)]; box('mr', (2 * HS, .040, .035), (0, .030, 1.96), verd, bevel=.006, grain=False)
side(45, lambda: solid([(-.715, .715)])); side(-45, solid)
for a in (90, 135, 180, 225, 270): side(a, open_)
A = arch(DW_, DT); extrude('aw', [(-HS, 0), *[(p[0], p[1]) for p in A[::-1]], (HS, 0), (HS, ZS), (-HS, ZS)], .02, (XE + .010, 0, 0), marble, rot=(90, 0, 90), smooth=30); dado('x', XE, -HS + .06, HS - .06, M, -1, gaps=[(-DW_ - .17, DW_ + .17)], h=.74, step=.5)
archtrim(XE, -1, DW_, DT, marble, .15, .050); archtrim(XE, -1, DW_ + .15, DT + .15, gold, .020, .036); fan('key', (XE - .045, 0, DT + .02), .17, gold, (0, 0, -90), 62, 9, .025, m=6); [box('pl', (.078, .19, .22), (XE - .039, q * (DW_ + .077), .11), marble, bevel=.008, grain=False) for q in (-1, 1)]
def rim(): box('rm', (2 * HS + .06, .20, .14), (0, .050, ZS + .070), marble, bevel=.016, grain=False); box('rg', (2 * HS + .03, .030, .032), (0, -.055, ZS + .060), gold, bevel=.008, grain=False)
for k in range(8): side(45 * k, rim)
for i in range(8): x, y, _ = pt(22.5 + 45 * i, CR - .115, 0); column(x, y, ZS, M, r=.100, face=()); sphere('cs', .050, pt(22.5 + 45 * i, CR - .17, ZS + .175), gold, seg=14)
# ---- the bones of the dome, and a canopy of stars for the glass to hang from
L = Lump(); Z = lambda t: ZS + .12 + RD * math.sin(t); ne = 12; T0, T1 = .0, math.radians(82)
for i in range(16): a = 22.5 * i + 22.5; R0 = (CR if i % 2 == 0 else AP) - .03; L.limb([pt(a, R0 * math.cos(T0 + (T1 - T0) * k / ne), Z(T0 + (T1 - T0) * k / ne)) for k in range(ne + 1)], .040 if i % 2 == 0 else .024, 8, .030 if i % 2 == 0 else .020)
for t in (28, 54): [L.limb([pt(22.5 * i, ((CR if i % 2 else AP) - .03) * math.cos(rad(t)), Z(rad(t))), pt(22.5 * i + 22.5, ((AP if i % 2 else CR) - .03) * math.cos(rad(t)), Z(rad(t)))], .020, 6) for i in range(16)]
L.done('bones', verd); torus(CR * math.cos(T1) + .02, .055, (CX, 0, Z(T1)), gold, seg=32, n=10); sphere('fin', .11, (CX, 0, Z(T1) + .02), gold, seg=20); cyl('ch', .016, Z(T1) - 3.04, (CX, 0, (Z(T1) + 3.04) / 2), gold, seg=12); empty('hanger', (CX, 0, 2.920)); CANR = .98
n = 56; P = [pt(360 * i / n, CANR - .02, 2.9215) for i in range(n)]; sheet('can', P, [tuple(range(n))[::-1]], [(.5 + .49 * math.cos(2 * math.pi * i / n), .5 + .49 * math.sin(2 * math.pi * i / n)) for i in range(n)], M['canopy']); lathe('cr', [(CANR - .03, 2.905), (CANR + .01, 2.900), (CANR + .025, 2.925), (CANR + .01, 2.955), (CANR - .25, 3.00), (.10, 3.05), (0, 3.05)], (CX, 0, 0), gold, seg=56, smooth=40)
for i in range(3): a = 120 * i + 30; tube('cw', [pt(a, CANR - .06, 2.96), pt(a, .5, 3.22), pt(a, .06, 3.62)], .008, gold)
# ---- the pool underneath
PR = .84; lathe('pb', [(PR, 0), (PR + .02, .02), (PR, .05), (PR - .025, .07), (PR - .025, .22), (PR, .25), (PR + .012, .275), (PR, .305), (PR - .03, .315), (PR - .14, .315), (PR - .16, .30), (PR - .16, .08), (0, .08)], (CX, 0, 0), marble, seg=72, smooth=40); torus(PR - .012, .009, (CX, 0, .305), gold, seg=72, n=8); v = [pt(360 * i / 48, PR - .0235, z) for z in (.085, .212) for i in range(49)]; sheet('pm', v, grid(48, 1), [(i / 48 * 3 + .02, k) for k in (0, 1) for i in range(49)], M['band'], 60)
backcloth('moonpool', [pt(360 * i / 48, .69, .250) for i in range(48)], [tuple(range(48))], [(.5 + .46 * math.cos(2 * math.pi * i / 48), .5 + .46 * math.sin(2 * math.pi * i / 48)) for i in range(48)], picture('atlwater', f'{G}/atl_water.jpg', 1))
# ---- tables and boards
SX, SY = CX, 2.52; marbletable(SX, SY, 1.56, .78, .80, M); empty('song', (SX, SY - .02, .8005)); marbletable(-17.62, 0, 1.60, .94, .76, M, rot=90); empty('streets', (-17.62, 0, .7605), (0, 0, 90))
def bigboard(): box('bb', (1.38, .050, 1.60), (0, -.025, 1.50), marble, bevel=.010, grain=False); [box('be', (1.43, .064, .032), (0, -.032, 1.50 + q * .80), gold, bevel=.007, grain=False) for q in (-1, 1)]; [box('be', (.032, .063, 1.60), (q * .698, -.0315, 1.50), gold, bevel=.007, grain=False) for q in (-1, 1)]
side(45, bigboard); empty('stand', pt(45, AP - .0505, 1.50), (0, 0, -45)); side(-45, lambda: box('stb', (1.04, .020, 1.24), (0, -.010, 1.52), marble, bevel=.005, grain=False)); empty('steps', pt(-45, AP - .0205, 1.52), (0, 0, -135))
# ---- the crab's rock, and a telescope for looking at the city
GX, GY = -13.62, -2.56; boulder(GX, GY, .12, .30, M, seed=41, sq=1.1); boulder(GX - .02, GY, .48, .24, M, seed=43, sq=.8); lathe('gp', [(0, 0), (.19, 0), (.175, .018), (0, .02)], (GX, GY, .662), M['rock'], seg=24, smooth=50); empty('guide', (GX, GY, .683), (0, 0, -145)); anemone(GX - .26, GY - .10, 0, .09, M, 'pink', 'cream', 22, 5); branch(GX + .22, GY + .14, 0, .44, M, 'plum', 44)
QX, QY = -17.02, -2.46; q = Vector((-.80, -.50, .05)).normalized(); c = Vector((QX, QY, 1.28)); [cyl('tl', r, L_, tuple(c + q * o), m, seg=28, rot=(0, 90 - math.degrees(math.asin(q.z)), math.degrees(math.atan2(q.y, q.x)))) for r, L_, o, m in ((.060, .46, .10, bronze), (.072, .05, .34, gold), (.048, .34, -.26, bronze), (.055, .04, -.10, gold), (.055, .035, -.43, gold), (.034, .05, -.47, M['black']))]
for i in range(3): a = rad(120 * i + 20); beam3('tg', (QX + .03 * math.cos(a), QY + .03 * math.sin(a), 1.14), (QX + .36 * math.cos(a), QY + .36 * math.sin(a), .012), .030, .030, M['wood'], bevel=.006); sphere('tf', .022, (QX + .36 * math.cos(a), QY + .36 * math.sin(a), .021), gold, seg=10)
lathe('th', [(0, 0), (.055, 0), (.055, .06), (.026, .08), (.026, .16), (0, .16)], (QX, QY, 1.10), gold, seg=20); sphere('tk', .040, (QX, QY, 1.235), bronze, seg=14); jar(-12.62, 1.36, .54, M, 200); jar(-12.62, -1.36, .46, M, 60); starfish(-16.1, 2.95, .004, .09, M, 'coral', 20)
# ---- the city: a ledge, a drop, and then roofs and towers as far as you can see
DEEP = -9.0; away = lambda x, y: max(0, math.hypot(x - CX, y) - 3.9); m0 = mark(); R = random.Random(21); LIT = []; C1 = ['cream', 'marble', 'marble', 'teal', 'pink', 'sea', 'cream']; C2 = ['coral', 'gold', 'teal', 'coral', 'gold', 'plum']
def ground():
    from mathutils import noise as nz; v, f = [], []; rr = [3.60, 4.6, 5.6, 6.3, 6.8, 7.6, 9, 11, 14, 18, 23, 29, 36, 45, 56, 66]; zz = [-.10, -.16, -.30, -.9, -2.6, -5.6, -7.9, -8.8, DEEP, DEEP, DEEP, DEEP + .2, DEEP + .8, DEEP + 2, DEEP + 4, DEEP + 7]; n = 72
    for r, z in zip(rr, zz):
        for i in range(n + 1): a = 2 * math.pi * i / n; w = min(1, max(0, (r - 4) / 3)); k = 1 + .10 * w * nz.noise(Vector((math.cos(a) * 2.2, math.sin(a) * 2.2, r * .1))) * (r < 12); v.append((CX + r * k * math.cos(a), r * k * math.sin(a), z + w * .5 * nz.noise(Vector((r * k * math.cos(a) * .4, r * k * math.sin(a) * .4, 3.0)))))
    return _finish(mesh('bed', v, grid(n, len(rr) - 1, True), M['dusk']), M['dusk'], 'static', 0, 'box', 60)
ground(); spots = []
def build(az, d, top, r, kind, seed, c1=None, c2=None): x, y, _ = pt(az, d, 0); spots.append((x, y, r * (2.2 if kind == 3 else 1.3))); tower(x, y, DEEP - .2, top, r, M, kind, c1 or R.choice(C1), c2 or R.choice(C2), seed, LIT)
# the palace straight ahead, and its two great towers
build(180, 36, 1.2, 5.6, 1, 1, 'cream', 'gold'); build(169.5, 33, 6.5, 1.7, 0, 2, 'pink', 'coral'); build(190.5, 33, 6.5, 1.7, 0, 3, 'pink', 'coral'); build(180, 25, -4.6, 2.6, 3, 4, 'cream', 'coral'); build(174, 44, 9.5, 1.5, 2, 5, 'marble', 'gold'); build(186, 44, 9.5, 1.5, 2, 6, 'marble', 'gold'); fan('palace', (*pt(180, 35.4, 0)[:2], 3.9), 3.6, M['cream'], (0, 0, 90), 74, 13, .5, edge=gold, m=8, k=4)
for t in range(1500):
    if len(spots) > 92: break
    az = R.uniform(62, 298); d = 11.5 + 40 * R.random() ** 1.15; r = R.uniform(.9, 1.5) * (1 + d / 60); x, y, _ = pt(az, d, 0); kind = R.choice((0, 0, 1, 1, 2, 3)); q = r * (2.2 if kind == 3 else 1.3)
    if (abs(az - 180) < 6.5 and d < 34) or any(math.hypot(x - a, y - b) < (q + c) * 1.06 for a, b, c in spots): continue
    top = DEEP + {0: R.uniform(4.0, 8.5), 1: R.uniform(3.5, 7.0), 2: R.uniform(7, 11), 3: R.uniform(2.6, 3.8)}[kind] * (1 + d / 75); top = min(top, -1.9 + max(0, d - 13) * .34); build(az, d, top, r, kind, 100 + t)
for i in range(16): a = R.uniform(70, 290); r = R.uniform(4.7, 6.0); x, y, _ = pt(a, r, 0); (kelp(x, y, -.4, R.uniform(1.4, 3.4), M, 'kelp', i, .13) if i % 2 else (boulder(x, y, -.35, R.uniform(.35, .8), M, seed=i), branch(x + .3, y + .2, -.3, .8, M, ('plum', 'teal', 'coral')[i % 3], i)))
for q in (-1, 1): [wall('x', XE + .30, *sorted((q * (3.3 + 1.3 * i), q * (4.6 + 1.3 * i))), -10 + 2 * j, -8 + 2 * j, M['stone'], face=-1) for i in range(8) for j in range(8)]
[wall('x', XE + .30, -3.3 + 1.32 * i, -1.98 + 1.32 * i, ZS + .855 * j, ZS + .855 * (j + 1), M['stone'], face=-1) for i in range(5) for j in range(4)]; [box('cn', (.5, 27.6, h), (XE + .22, 0, z), M[m], bevel=0, grain=False) for z, h, m in ((6.1, .30, 'marble'), (5.84, .16, 'gold'))]; [fan('cf', (XE + .26, y, 3.7), .95, M['cream'], (0, 0, -90), 72, 11, .12, edge=gold, m=8, k=4) for y in (-9.5, -6.2, 6.2, 9.5)]
garden('city', m0, away, fog=((5, 15, 36), (17, 50, 96)), thick=.030, sun=(-.35, .10, .93), day=(.30, .50, .74), sky=.50, ripple=.35, zfog=(-8, 9), base=.50)
G5 = [[] for _ in range(5)]; cen = [180, 222, 138, 268, 92]
for w in LIT: a = math.degrees(math.atan2(w[1], w[0] - CX)) % 360; (G5[min(range(5), key=lambda i: abs(a - cen[i]))].append(w) if R.random() < .84 else None)
for i, W_ in enumerate(G5): panes(f'glow{i}', W_, flat('atllit' + 'ab'[i % 2], ((1, .62, .22), (1, .76, .40))[i % 2], .5)); print('glow', i, len(W_))
panorama('deepsea', 'deepview', CX, 0, 70.0, 0, 360, -24, 44, 96); n = 64; backcloth('deeptop', [pt(360 * i / n, 70, 43.9) for i in range(n + 1)] + [pt(360 * (i + .5) / n, 1, 58) for i in range(n)], [(i, i + 1, n + 1 + i)[::-1] for i in range(n)], [(i / n, .992) for i in range(n + 1)] + [((i + .5) / n, .999) for i in range(n)], picture('atldeepview', f'{G}/atl_deepview.jpg', 1))
# ---- light: a deep blue glow from above, and jellyfish lamps
for i, a in enumerate((22.5, 112.5, 202.5, 292.5)): jelly(*pt(a, 2.55, 0)[:2], ZS + .12 + RD * math.sin(math.acos(2.55 / (CR - .03))), 2.74, M, .85, 15, (.55, .80, 1), warm=i % 2 == 0)
lamp('AREA', (CX, 0, 8.0), (.38, .66, 1), 420, 6, (0, 0, 0), 6); lamp('AREA', (CX, 0, .30), (.34, .84, 1), 16, 1.1, (180, 0, 0), 1.1); lamp('AREA', pt(45, AP - 1.15, 2.52), (1, .92, .80), 20, 1.3, (38 * .707, 38 * .707, 0), .2); lamp('AREA', (SX, 1.70, 2.56), (1, .92, .80), 15, 1.4, (-30, 0, 0), .2); lamp('AREA', (-16.70, 0, 2.56), (1, .92, .80), 15, .2, (0, 34, 0), 1.4); lamp('AREA', pt(-45, AP - 1.1, 2.5), (1, .92, .80), 9, .9, (-38 * .707, 38 * .707, 0), .2); lamp('AREA', (XE - 1.0, 0, 2.5), (.8, .92, 1), 9, .2, (0, -40, 0), 1.4)
finish_room('atlantis_dome', 2048, 192)
