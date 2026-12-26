"""Wizard's Academy, section 3: the observatory, a twelve-sided tower room under a painted dome."""
from castle import *; import art2d
random.seed(23); reset(); G = f'{ASSETS}/gen'
if not os.path.exists(f'{G}/dawn.png'): art2d.dawnsky(f'{G}/dawn.png')
AP, CX, H = 3.35, -15.35, 2.95; R = AP / math.cos(math.pi / 12); X1, X0 = CX + AP, CX - AP; HS = R * math.sin(math.pi / 12)      # apothem, side half-width
_lamp = lamp
def lamp(k, at, col, power, *a, **q): _lamp(k, at, col, power * 2.3, *a, **q)
stone = tex('castle_slatesb', 2.6, tint=(.37, .385, .43), key='towwall', nor=1.0); cut = tex('rock_pitted_mossy', 1.6, tint=(.44, .43, .43), key='towcut', nor=.7); floor = tex('marble_01', 1.3, tint=(.26, .29, .40), key='towfloor', nor=.3) if os.path.exists(f'{ASSETS}/tex/marble_01_diff.jpg') else tex('slate_floor_02', 2.0, tint=(.30, .32, .40), key='towfloor'); wood = tex('medieval_wood', 1.1, tint=(.25, .135, .075), key='towwood', nor=.7); dome = tex('medieval_wall_01', 2.4, tint=(.034, .062, .175), key='towdome', nor=.35)
gold = flat('gold', (.86, .58, .20), .26, 1.0); brass = flat('brass', (.72, .46, .15), .28, 1.0); iron = flat('iron', (.05, .05, .055), .45, .9); wax = flat('wax', (.78, .70, .54), .55); velvet = tex('velour_velvet', .6, tint=(.24, .03, .10), key='toadvelvet', nor=.6); straw = tex('roots', .8, tint=(.42, .29, .12), key='neststraw') if os.path.exists(f'{ASSETS}/tex/roots_diff.jpg') else flat('straw', (.42, .29, .12), .9); glassy = flat('scry', (.02, .03, .05), .08, .2)
DW, DH, EW, EH, ER = .58, 2.46, .60, 2.36, .70
def corner(k): a = math.pi / 12 + k * math.pi / 6; return CX + R * math.cos(a), R * math.sin(a)
C = [corner(k) for k in range(12)]; me = [(x, y, 0) for x, y in C]; mesh('floor', me, [tuple(range(12))], floor); 
for r0, r1 in ((1.02, 1.06), (2.42, 2.48)): lathe('inl', [(r0, 0), (r0, .003), (r1, .003), (r1, 0)], (CX, 0, 0), gold, seg=72)
for k in range(12): a = k * math.pi / 6 + math.pi / 12; box('ray', (1.34, .016, .003), (CX + 1.74 * math.cos(a), 1.74 * math.sin(a), .0015), gold, rot=(0, 0, math.degrees(a)), bevel=0)
wall('x', X1, -HS, HS, 0, H, stone, [(-DW, DW, 0, DH)], face=-1)
extrude('wex', [(-HS, 0), (HS, 0), (HS, H), (-HS, H)], .02, (X0 - .01, 0, 0), stone, rot=(90, 0, 90), holes=[gothic(EW, EH, ER)])
for k in range(12):
    if k in (0, 6) : continue
    a = k * math.pi / 6; (xa, ya), (xb, yb) = C[k - 1], C[k]; mesh('wl', [(xa, ya, 0), (xb, yb, 0), (xb, yb, H), (xa, ya, H)], [(3, 2, 1, 0)], stone)
for k in range(12):
    x, y = C[k]; a = math.pi / 12 + k * math.pi / 6; d = .10; lathe('col', [(0, 0), (.17, 0), (.17, .16), (.12, .20), (.10, .24), (.10, H - .34), (.13, H - .28), (.18, H - .18), (.18, H - .10), (0, H - .10)], (x - d * math.cos(a), y - d * math.sin(a), 0), cut, seg=14, smooth=30)
prof = [(AP - .30, H + .02), (AP - .34, H - .02), (AP - .30, H - .12), (AP - .10, H - .20), (R + .02, H - .20)]; o = lathe('corn', prof, (CX, 0, 0), cut, seg=72); 
for f in ([o]):
    p = f.data.polygons[len(f.data.polygons) // 2]; c = Vector(p.center)
    if p.normal.z > 0: f.data.flip_normals()
RD = AP - .30; n = 14; pr = [(RD * math.cos(i * math.pi / 2 / n), H + 2.05 * math.sin(i * math.pi / 2 / n)) for i in range(n + 1)]; pr[-1] = (0, H + 2.05); o = lathe('dome', pr, (CX, 0, 0), dome, seg=72, smooth=80); c = o.data.polygons[4]; ctr = Vector(c.center) if abs(c.center[0]) < 6 else Vector(c.center) - Vector((CX, 0, 0))
if Vector((ctr.x, ctr.y, 0)).dot(Vector((c.normal.x, c.normal.y, 0))) > 0: o.data.flip_normals()
lathe('dr', [(RD + .01, H + .02), (RD - .035, H + .03), (RD - .04, H + .075), (RD + .0, H + .09)], (CX, 0, 0), gold, seg=72); sphere('dt', .16, (CX, 0, H + 2.02), gold, seg=24, scale=(1, 1, .45))
empty('dome', (CX, 0, H)); empty('domesize', (CX + RD, 0, H + 2.05))
# way in from the library, lined up with its passage
for q in (-1, 1): box('dj', (.14, .16, DH + .02), (X1 - .05, q * (DW + .07), DH / 2 + .01), cut, bevel=.02, grain=False)
box('dl', (.18, 2 * DW + .46, .22), (X1 - .06, 0, DH + .11), cut, bevel=.02); slab(X1, X1 + .02, -DW, DW, 0, floor)
# balcony doors and the world outside
surround(X0, EW, EH, ER, .18, .14, cut, 1)
for q in (-1, 1):
    out = [(0, 0), (EW - .004, 0)] + [(EW - abs(y) if 0 else abs(y), z) for y, z in arc(EW - .004, EH - ER, ER, 32, .8)[:17]]; out = [(0, .0), (EW - .004, .0)] + [(y, z) for y, z in arc(EW - .004, EH - ER, ER, 32, .8)[:17]]
    P = [extrude('bd', out if q > 0 else [(-y, z) for y, z in out][::-1], .06, (X0 - .06, 0, .004), wood, 'move', rot=(90, 0, 90))]
    for z in (.40, 1.45): P.append(box('bs', (.018, EW - .10, .06), (X0 - .024, q * (EW / 2 + .02), z), iron, 'move', bevel=.005))
    P.append(sphere('bk', .028, (X0 - .008, q * .085, 1.02), brass, 'move', 14)); o = join('balcL' if q < 0 else 'balcR', P, 'move', (X0 - .06, q * (EW - .036), 0)); o['open_rot'] = (0, 0, q * 100); o['ghost'] = 1
for q in (-1, 1): wall('y', q * EW, X0 - .30, X0 - .02, 0, EH - ER, cut, face=-q)
mesh('bv', [(x, y, z) for x in (X0 - .30, X0 - .02) for y, z in arc(EW, EH - ER, ER, 16, .8)], [(i, 17 + i, 17 + i + 1, i + 1) for i in range(16)], cut); TX = X0 - 1.75
slab(TX, X0, -1.45, 1.45, -.002, cut, name='balcony'); extrude('outer', [(-3, -.5), (3, -.5), (3, 4.4), (-3, 4.4)], .02, (X0 - .29, 0, 0), stone, rot=(90, 0, 90), holes=[gothic(EW, EH, ER)])
box('rail', (.16, 2.90, .10), (TX + .08, 0, 1.0), cut, bevel=.02); box('kerb', (.16, 2.90, .10), (TX + .08, 0, .05), cut, bevel=.014)
for q in (-1, 1): box('rail', (1.30, .16, .10), (X0 - .95, q * 1.37, 1.0), cut, bevel=.02); box('kerb', (1.30, .16, .10), (X0 - .95, q * 1.37, .05), cut, bevel=.014); box('rp', (.22, .22, 1.16), (TX + .08, q * 1.37, .58), cut, bevel=.02, grain=False); sphere('rb', .10, (TX + .08, q * 1.37, 1.24), cut, seg=16)
B = [(0, 0), (.055, 0), (.055, .05), (.030, .09), (.055, .28), (.050, .46), (.026, .68), (.055, .80), (.055, .85), (0, .85)]
for i in range(9): lathe('bal', B, (TX + .08, -1.12 + i * .28, .10), cut, seg=12)
for q in (-1, 1):
    for i in range(4): lathe('bal', B, (X0 - .46 - i * .28, q * 1.37, .10), cut, seg=12)
p = plane('dawn', 30, 15, (X0 - 11, 0, 2.6), picture('dawnp', f'{G}/dawn.png', 1), 'dyn', rot=(0, 0, 90)); p['unlit'] = 1; p['nobake'] = 1
# telescope stand: a brass pillar; the game builds the moving tube
SX, SY = CX + .15, 1.90; lathe('tp', [(0, 0), (.34, 0), (.34, .06), (.26, .10), (.12, .16), (.07, .30), (.06, .80), (.10, .92), (.13, .96), (.13, 1.0), (0, 1.0)], (SX, SY, 0), brass, seg=32); empty('scope', (SX, SY, 1.0)); 
for i, (dx, dy) in enumerate(((-.62, -.18), (.62, -.18))): lathe('wp', [(0, 0), (.15, 0), (.15, .05), (.05, .10), (.035, .70), (.06, .82), (.06, .86), (0, .86)], (SX + dx, SY + dy, 0), brass, seg=20); empty(f'wheel{i}', (SX + dx, SY + dy, .86))
# scrying glass that shows what the telescope sees, north-west wall
a = rad(120); GX, GY = CX + (AP - .02) * math.cos(a), (AP - .02) * math.sin(a); f = math.degrees(a) - 90
lathe('sg', [(.52, 0), (.52, .05), (.56, .09), (.62, .09), (.66, .04), (.66, 0)], (GX, GY, 1.72), gold, seg=56, rot=(90, 0, f)); lathe('sgb', [(0, .012), (.53, .012), (.53, 0)], (GX, GY, 1.72), glassy, seg=56, rot=(90, 0, f)); empty('scry', (GX - .030 * math.cos(a), GY - .030 * math.sin(a), 1.72), (0, 0, f))
for k in range(12): b = k * math.pi / 6; u = .59 * math.cos(b); sphere('sgk', .022, (GX - .085 * math.cos(a) - u * math.sin(a), GY - .085 * math.sin(a) + u * math.cos(a), 1.72 + .59 * math.sin(b)), gold, seg=10)
# star chart on a slanted desk, south-west; almanac tablet, south-east
a = rad(222); DX, DY = CX + 2.55 * math.cos(a), 2.55 * math.sin(a); f = 222 - 90; box('dk', (1.10, .60, .05), (DX, DY, .98), wood, bevel=.012, rot=(24, 0, f)); box('dkl', (.92, .40, .82), (DX, DY, .43), wood, bevel=.012, rot=(0, 0, f)); empty('chart', (DX, DY, .98), (24, 0, f))
a = rad(300); GX2, GY2 = CX + (AP - .02) * math.cos(a), (AP - .02) * math.sin(a); box('al', (1.02, .05, 1.16), (GX2 - .02 * math.cos(a), GY2 - .02 * math.sin(a), 1.62), wood, bevel=.012, rot=(0, 0, 300 - 270)); empty('almanac', (GX2 - .048 * math.cos(a), GY2 - .048 * math.sin(a), 1.62), (0, 0, 300 - 270 + 180))
# dragon's nest in the middle of the floor
NX = CX - .35; lathe('np', [(0, 0), (.62, 0), (.62, .10), (.50, .14), (.40, .20), (.36, .52), (.44, .60), (.52, .62), (.52, .68), (0, .68)], (NX, 0, 0), cut, seg=36); r = random.Random(3)
for i in range(46): a = r.uniform(0, 6.283); q = r.uniform(.26, .36); cyl('nst', r.uniform(.006, .011), r.uniform(.26, .42), (NX + q * math.cos(a), q * math.sin(a), .70 + r.uniform(0, .10)), straw, seg=5, rot=(r.uniform(74, 106), 0, math.degrees(a) + r.uniform(-26, 26)))
lathe('nb', [(0, .69), (.20, .70), (.30, .78), (.36, .74), (.40, .685)], (NX, 0, 0), straw, seg=24); empty('egg', (NX, 0, .71))
for i in range(6): a = rad(60 * i + 30); empty(f'sign{i}', (NX + .92 * math.cos(a), .92 * math.sin(a), 1.32), (0, 0, 0))
# furniture and candles round the edge
def ring(deg, q): a = rad(deg); return CX + q * math.cos(a), q * math.sin(a)
x, y = ring(38, 2.75); model('wooden_stool_01', (x, y, 0), 20, 1.12, budget=2000); hs = max((o.matrix_world @ Vector(c)).z for o in bpy.data.objects if o.type == 'MESH' and 'stool' in o.name.lower() for c in o.bound_box); lathe('cush', [(0, 0), (.15, .004), (.18, .03), (.165, .058), (.09, .07), (0, .062)], (x, y, hs - .002), velvet, seg=28); empty('guide', (x, y, hs + .060), (0, 0, 130 - 0))
for i, d in enumerate((-32, 150, 205, 284, 84)): x, y = ring(d, 2.92); cluster(f'c{i}', (x, y, 0), wax, 6, 10 + i, .13, (.08, .36)); lamp('POINT', (x - .1 * math.cos(rad(d)), y - .1 * math.sin(rad(d)), .55), (1, .62, .30), 17, .12)
x, y = ring(-62, 2.80); model('vintage_cabinet_01', (x, y, 0), 0, .0001) if 0 else None; x, y = ring(330, 2.85)
# an orrery hanging from the top of the dome
OZ = H + 1.02; cyl('orr', .010, H + 1.98 - OZ, (CX, 0, (H + 1.98 + OZ) / 2), gold, seg=10); sphere('ors', .115, (CX, 0, OZ), gold, seg=28)
for i, (q, tx, tz) in enumerate(((.24, 14, 0), (.36, -18, 40), (.48, 11, 100), (.60, -8, 160))):
    lathe('orb', [(q - .006, -.005), (q + .006, -.005), (q + .006, .005), (q - .006, .005), (q - .006, -.005)], (CX, 0, OZ), gold, seg=64, rot=(tx, 0, tz))
    m = Matrix.Rotation(rad(tz), 4, 'Z') @ Matrix.Rotation(rad(tx), 4, 'X') @ Vector((q * math.cos(i * 2.1), q * math.sin(i * 2.1), 0)); sphere('orp', (.030, .046, .038, .058)[i], (CX + m.x, m.y, OZ + m.z), flat(f'orp{i}', ((.80, .36, .18), (.20, .42, .80), (.78, .66, .40), (.55, .26, .60))[i], .35), seg=20)
    m2 = Matrix.Rotation(rad(tz), 4, 'Z') @ Vector((q, 0, 0))
    for sg in (-1, 1): cyl('oa', .0035, q, (CX + sg * m2.x / 2, sg * m2.y / 2, OZ), gold, seg=6, rot=(0, 90, tz))
# two bookcases against the walls, and the banners of the four houses
book = picture('books', f'{G}/books.png', .62)
for i, (deg, w) in enumerate(((60, 1.20), (270, 1.30))):
    o, _, _ = bookcase(f'tbc{i}', 0, 0, w, wood, book, height=2.30, seed=31 + i, shelves=5); set_origin(o, (0, 0, 0)); o.rotation_euler = (0, 0, rad(deg + 180)); o.location = (CX + (AP - .002) * math.cos(rad(deg)), (AP - .002) * math.sin(rad(deg)), 0)
if not os.path.exists(f'{G}/banner3.png'): art2d.banners(G)
for i, deg in enumerate((30, 330, 150, 210)):
    c, sn = math.cos(rad(deg)), math.sin(rad(deg)); q = AP - .045; bx, by = CX + q * c, q * sn; f = deg - 90
    cloth = picture(f'banner{i}', f'{G}/banner{i}.png', .85); b = plane('ban', .74, 1.50, (bx, by, 1.80), cloth, rot=(0, 0, f)); cyl('banr', .014, .86, (CX + (AP - .040) * c, (AP - .040) * sn, 2.56), gold, seg=12, rot=(0, 90, f))
    for sg in (-1, 1): sphere('bane', .026, (CX + (AP - .040) * c - sg * .43 * sn, (AP - .040) * sn + sg * .43 * c, 2.56), gold, seg=12)
empty('spawn', (X1 - .65, 0, 0), (0, 0, 90))
lamp('POINT', (CX, 0, 2.6), (1, .76, .50), 52, .35); lamp('AREA', (CX, 0, H - .25), (.40, .52, 1), 46, 3.6, (180, 0, 0)); lamp('POINT', (NX, 0, 1.35), (1, .62, .34), 12, .15); lamp('AREA', (X0 - 1.6, 0, 2.6), (.62, .60, .86), 26, 1.6, (0, -60, 0)); lamp('AREA', ring(300, 2.0) + (2.7,), (1, .80, .56), 14, .5, (50, 0, 30))
finish_room('wizard_tower', 2048, 224)
