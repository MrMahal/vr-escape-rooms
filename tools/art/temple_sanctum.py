"""Lost Temple, section 3: the sanctum under the dome."""
from jungle import *; from jungle import _finish; import art2d
random.seed(12); reset(); G = f'{ASSETS}/gen'
X0, X1, Y0, Y1, H = -18.7, -11.9, -3.4, 3.4, 3.9; CX = (X0 + X1) / 2
wallm = tex('sandstone_blocks_05', 2.4, tint=(.36, .37, .315), key='sanctwall', nor=1.0); floor = tex('slab_tiles', 2.2, tint=(.22, .245, .235), key='sanctfloor', nor=.8); trim = tex('rock_pitted_mossy', 1.5, tint=(.50, .465, .375), key='sancttrim', nor=.9); plain = tex('rock_pitted_mossy', 1.9, tint=(.35, .385, .325), key='sanctplain', nor=.8); slate = tex('sandstone_blocks_08', 5.0, tint=(.60, .53, .40), key='sancttablet', nor=.5); green = tex('old_sandstone_02', 1.2, tint=(.05, .26, .20), key='jade', nor=.5)
bronze = flat('bronze', (.42, .27, .11), .38, 1.0); gold = flat('gold', (.95, .64, .20), .25, 1.0); coal = flat('coal', (.02, .018, .016), .9); dark = flat('darkhole', (.012, .012, .010), 1); red = flat('redpaint', (.36, .055, .03), .8); teal = flat('tealpaint', (.02, .20, .19), .75); bark = tex('bark_willow', .7, tint=(.40, .31, .20), key='vinebark', nor=1.0); wood = tex('medieval_wood', 1.0, tint=(.30, .17, .08), key='boatwood', nor=.7)
art2d.jungle(f'{G}/sunset.png', sunset=True)
if not os.path.exists(f'{G}/daysky.png'): art2d.daysky(f'{G}/daysky.png')
DW, DH, EW, EH = .62, 2.25, .85, 2.55                           # way in, way out
AX, AY, AW, AH, AZ = -17.0, Y0, .46, .72, 1.98                  # idol alcove, south wall
slab(X0, X1, Y0, Y1, 0, floor)
wall('x', X1, Y0, Y1, 0, H, wallm, [(-DW, DW, 0, DH)], face=-1); wall('x', X0, Y0, Y1, 0, H, wallm, [(-EW, EW, 0, EH)], face=1); wall('y', Y1, X0, X1, 0, H, wallm, face=-1); wall('y', Y0, X0, X1, 0, H, wallm, [(AX - AW / 2, AX + AW / 2, AZ - AH / 2, AZ + AH / 2)], face=1)
# ceiling with a round opening, stepped dome, oculus
R0, RO = 2.75, .85
sq = [(-3.4, -3.4), (3.4, -3.4), (3.4, 3.4), (-3.4, 3.4)]; extrude('ceil', sq, .06, (CX, 0, H + .03), plain, holes=[circle(R0, 64)])
prof = [(R0, H), (R0, H + .34), (R0 - .34, H + .34), (R0 - .34, H + .74), (R0 - .74, H + .74), (R0 - .74, H + 1.12), (R0 - 1.18, H + 1.12), (R0 - 1.18, H + 1.46), (RO, H + 1.46), (RO, H + 2.0)]
d = lathe('dome', prof, (CX, 0, 0), plain, seg=64, smooth=20); d.data.flip_normals() if d.data.polygons[0].normal.dot(Vector(d.data.polygons[0].center).normalized() * Vector((1, 1, 0))) > 0 else None
for r, z, h in ((R0 - .02, H - .02, .10), (R0 - .36, H + .32, .08), (R0 - .76, H + .72, .08), (R0 - 1.20, H + 1.10, .08), (RO - .02, H + 1.44, .08)): lathe('dr', [(r + .10, z), (r, z), (r - .03, z + h / 2), (r, z + h), (r + .10, z + h)], (CX, 0, 0), gold if r < 1.0 else trim, seg=64, smooth=30)
for k in range(24):
    a = k * math.pi / 12; box('ds', (.05, .16, .16), (CX + (R0 - .36) * math.cos(a), (R0 - .36) * math.sin(a), H + .56), red if k % 2 else teal, bevel=.008, rot=(45, 0, 0) if 0 else (0, 0, math.degrees(a)), grain=False)
    if k % 2 == 0: b = a + math.pi / 24; box('ds2', (.04, .12, .12), (CX + (R0 - .76) * math.cos(b), (R0 - .76) * math.sin(b), H + .93), gold, bevel=.006, rot=(0, 0, math.degrees(b)), grain=False)
s = plane('sky', 22, 22, (CX, 0, 10.5), picture('daysky', f'{G}/daysky.png', 1), 'dyn', rot=(90, 0, 0)); s['unlit'] = 1; s['nobake'] = 1; empty('moon', (CX, 0, 8.2))
# doorways
def frame(xx, f, w, h):
    for q in (-1, 1): box('dj', (.22, .30, h + .02), (xx + f * .10, q * (w + .14), h / 2 + .01), trim, bevel=.022, grain=False)
    box('dl', (.28, 2 * w + .86, .34), (xx + f * .13, 0, h + .17), trim, bevel=.026)
frame(X1, -1, DW, DH); frame(X0, 1, EW, EH)
gx = {1: [(-EW - .30, EW + .30)], -1: [(-DW - .30, DW + .30)]}
for z, h, dd, m, nm in ((0, .28, .10, trim, 'pl'), (3.02, .12, .10, trim, 'f1'), (3.52, .38, .16, trim, 'co')):
    for ax, p, a0, a1, f, sd in (('x', X0, Y0, Y1, 1, 41), ('x', X1, Y0, Y1, -1, 42), ('y', Y0, X0, X1, 1, 43), ('y', Y1, X0, X1, -1, 44)): blocks(nm, ax, p, a0, a1, z, h, dd, m, f, sd, .7, 1.2, skip=gx[f] if nm == 'pl' and ax == 'x' else (), corner=True)
def band(ax, p, a0, a1, f, z):
    n = int((a1 - a0) / .44); w = (a1 - a0) / n
    for i in range(n):
        c = a0 + (i + .5) * w; m = (red, teal, gold)[i % 3]; s = (.16, .03, .16) if ax == 'y' else (.03, .16, .16); at = (c, p + f * .012, z) if ax == 'y' else (p + f * .012, c, z); box('bd', s, at, m, bevel=.005, grain=False, rot=(0, 45, 0) if ax == 'y' else (45, 0, 0))
for ax, p, a0, a1, f in (('y', Y0, X0 + .3, X1 - .3, 1), ('y', Y1, X0 + .3, X1 - .3, -1), ('x', X0, Y0 + .3, Y1 - .3, 1), ('x', X1, Y0 + .3, Y1 - .3, -1)): band(ax, p, a0, a1, f, 3.33)
for x, y in ((X0 + .30, Y0 + .30), (X0 + .30, Y1 - .30), (X1 - .30, Y0 + .30), (X1 - .30, Y1 - .30)): lathe('cl', [(0, 0), (.30, 0), (.30, .18), (.235, .24), (.21, .30), (.185, 1.5), (.19, 2.62), (.24, 2.70), (.30, 2.78), (.30, 2.98), (0, 2.98)], (x, y, 0), plain, seg=20, smooth=25); lathe('clr', [(.20, 2.44), (.215, 2.45), (.215, 2.53), (.20, 2.54)], (x, y, 0), gold, seg=20)
# twelve stepping stones: three rows of four
for r in range(3):
    for c in range(4): x, y = -13.15 - r * .80, -1.20 + c * .80; box('st', (.72, .72, .03), (x, y, .008), trim, bevel=.008); empty(f'step{r * 4 + c}', (x, y, .0245))
empty('order', (X1 - .274, 0, DH + .17), (0, 0, -90)); empty('order2', (-15.50 + .09, 0, .62), (0, 0, 90))
# stone grille that sinks to open the altar
GX = -15.50; B = [box('gb', (.12, 6.56 - .60, .14), (GX, 0, z), trim, 'move', bevel=.014) for z in (.10, 1.10)] + [cyl('gp', .035, .92, (GX, -2.90 + i * .29, .60), bronze, 'move', 12) for i in range(21) if abs(-2.90 + i * .29) > .55] + [box('gc', (.10, 1.10, .50), (GX, 0, .62), slate, 'move', bevel=.012)]
o = join('grille', B, 'move', (GX, 0, 0)); o['open_loc'] = (0, 0, -1.24)
for q in (-1, 1): box('gpost', (.24, .24, 1.24), (GX, q * 3.10, .62), trim, bevel=.02, grain=False); sphere('gball', .11, (GX, q * 3.10, 1.30), gold, seg=20)
# calendar stone, north wall
KX, KZ, KR = -17.0, 1.62, .86; lathe('kb', [(0, 0), (KR + .14, 0), (KR + .14, .10), (KR + .06, .13), (KR + .02, .13), (KR + .02, .06), (0, .06)], (KX, Y1, KZ), trim, seg=64, rot=(90, 0, 0)); empty('calendar', (KX, Y1 - .062, KZ))
for n, a, b, m in (('cal0', .62, .86, plain), ('cal1', .39, .61, plain), ('cal2', .16, .38, plain)): lathe(n, [(a, 0), (b, 0), (b, .035), (b - .008, .043), (a + .008, .043), (a, .035)], (KX, Y1 - .062, KZ), m, 'dyn', 64, (90, 0, 0), smooth=20)
lathe('kc', [(0, 0), (.15, 0), (.15, .05), (.11, .07), (0, .075)], (KX, Y1 - .062, KZ), gold, seg=40, rot=(90, 0, 0)); extrude('kp', [(-.07, .12), (.07, .12), (0, 0)], .05, (KX, Y1 - .155, KZ + KR - .02), gold, rot=(90, 0, 0)) ; box('kpb', (.22, .16, .16), (KX, Y1 - .09, KZ + KR + .16), trim, bevel=.02); empty('caltext', (KX + 1.50, Y1 - .041, 1.97)); box('ctf', (.98, .05, 1.14), (KX + 1.50, Y1 - .004, 1.97), trim, bevel=.016, grain=False); box('ctb', (.88, .05, 1.04), (KX + 1.50, Y1 - .012, 1.97), slate, bevel=.012, grain=False)  # beside the dial, clear of the pillar; writing 4 mm proud
# offerings chest
QX, QY = -15.95, 2.92; box('qc', (.72, .52, .46), (QX, QY, .23), plain, bevel=.02); box('qr', (.78, .58, .07), (QX, QY, .035), trim, bevel=.014) if 0 else None
B = [box('ql', (.78, .58, .09), (QX, QY, .507), trim, 'move', bevel=.02), box('ql2', (.50, .32, .05), (QX, QY, .57), trim, 'move', bevel=.016), sphere('ql3', .05, (QX, QY, .60), gold, 'move', 16, (1.6, 1, .8))]; o = join('chestlid', B, 'move', (QX, QY + .29, .462)); o['open_loc'] = (0, .06, .30); o['open_rot'] = (-62, 0, 0); empty('chest', (QX, QY, .47))
# offerings shelf and idol alcove, south wall
SZ = 1.10
box('sh', (2.36, .36, .10), (AX, Y0 + .18, SZ - .05), trim, bevel=.016); box('sh2', (2.10, .26, .16), (AX, Y0 + .13, SZ - .17), plain, bevel=.016)
for q in (-1, 1): box('shs', (.22, .28, SZ - .22), (AX + q * .86, Y0 + .14, (SZ - .22) / 2), plain, bevel=.018, grain=False)
for i in range(4): x = AX - .81 + i * .54; lathe('so', [(0, 0), (.115, 0), (.115, .012), (.10, .018), (0, .018)], (x, Y0 + .20, SZ), gold, seg=32); empty(f'offer{i}', (x, Y0 + .20, SZ + .018)); empty(f'offersign{i}', (x, Y0 + .365, SZ - .05))
for q in (-1, 1): wall('x', AX + q * AW / 2, Y0 - .42, Y0, AZ - AH / 2, AZ + AH / 2, plain, face=-q)
slab(AX - AW / 2, AX + AW / 2, Y0 - .42, Y0, AZ - AH / 2, plain); slab(AX - AW / 2, AX + AW / 2, Y0 - .42, Y0, AZ + AH / 2, plain, up=False); wall('y', Y0 - .42, AX - AW / 2, AX + AW / 2, AZ - AH / 2, AZ + AH / 2, green, face=1)
for q in (-1, 1): box('aj', (.12, .12, AH), (AX + q * (AW / 2 + .055), Y0 + .05, AZ), trim, bevel=.016, grain=False); box('ajg', (.03, .02, AH), (AX + q * (AW / 2 + .055), Y0 + .115, AZ), gold, bevel=.004, grain=False)
box('al', (AW + .34, .16, .13), (AX, Y0 + .07, AZ + AH / 2 + .065), trim, bevel=.016); box('as', (AW + .28, .16, .08), (AX, Y0 + .07, AZ - AH / 2 - .04), trim, bevel=.014)
o = join('bars', [cyl('br', .011, AH + .02, (AX - .16 + k * .08, Y0 - .035, AZ), bronze, 'move', 10) for k in range(5)] + [box('brt', (AW - .03, .02, .03), (AX, Y0 - .035, AZ - AH / 2 + .03), bronze, 'move', bevel=.003)], 'move', (AX, Y0 - .035, AZ)); o['open_loc'] = (0, 0, AH + .04); empty('idol', (AX, Y0 - .22, AZ - AH / 2)); empty('clues', (AX - 1.20 - .27, Y0 + .035, 2.0)) if 0 else None
for q, n in ((-1, 'clueL'), (1, 'clueR')): box('cb', (.66, .05, .70), (AX + q * .80, Y0 + .012, 2.02), slate, bevel=.012, grain=False); empty(n, (AX + q * .80, Y0 + .039, 2.02))
# altar and the sun boat
BX = -17.15; box('at1', (.86, 1.30, .14), (BX, 0, .07), trim, bevel=.02); box('at2', (.66, 1.10, .62), (BX, 0, .45), plain, bevel=.02); box('at3', (.80, 1.24, .12), (BX, 0, .82), trim, bevel=.022)
for q in (-1, 1): box('atg', (.015, .90, .05), (BX + q * .334, 0, .60), gold, bevel=.003); box('atg', (.015, .90, .05), (BX + q * .334, 0, .32), gold, bevel=.003)
n = 14; V0 = []; me = bpy.data.meshes.new('hull'); bm = bmesh.new(); rows = []
for i in range(n + 1):
    t = -1 + 2 * i / n; w = .15 * (1 - abs(t) ** 2.6) + .012; z = .10 * abs(t) ** 2.4; y = t * .50; row = []
    for k in range(9): a = math.pi * k / 8; row.append(bm.verts.new((w * math.cos(a), y, .125 + z - .115 * (1 - .5 * abs(t) ** 3) * math.sin(a))))
    for k in range(9): a = math.pi * (8 - k) / 8; row.append(bm.verts.new((max(.002, w - .018) * math.cos(a), y * .97, .125 + z - .098 * (1 - .5 * abs(t) ** 3) * math.sin(a))))
    rows.append(row)
for a, b in zip(rows, rows[1:]):
    for k in range(18): j = (k + 1) % 18; bm.faces.new((a[k], a[j], b[j], b[k]))
bm.faces.new(rows[0][::-1]); bm.faces.new(rows[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); o = obj('hull', me); o.location = (BX, 0, .885); _finish(o, gold, 'static', 0, 'box', 40)
for q in (-1, 1): box('bk', (.05, .16, .03), (BX, q * .20, .892), gold, bevel=.004); lathe('bsun', [(.0, 0), (.07, 0), (.07, .012), (0, .018)], (BX - .006, q * .525, 1.13), gold, seg=24, rot=(0, 90, 0)); cyl('bst', .009, .16, (BX, q * .505, 1.05), gold, seg=10)
cyl('bseat', .062, .035, (BX, 0, .925), gold, seg=32); empty('boat', (BX, 0, .943))
# the way out: double doors, terrace, sunset over the jungle
for q in (-1, 1):
    y0 = q * EW / 2; P = [box('xd', (.10, EW - .004, EH + .03), (X0 - .055, y0, EH / 2 + .01), plain, 'move', bevel=.008, grain=False)]
    for z in (.36, 1.27, 2.18): P.append(box('xb', (.03, EW - .10, .10), (X0 + .004, y0, z), bronze, 'move', bevel=.006, grain=False))
    for z in (.82, 1.72): P.append(lathe('xs', [(0, 0), (.20, 0), (.20, .012), (.16, .024), (.06, .028), (0, .022)], (X0 - .006, y0, z), gold, 'move', 36, (0, 90, 0)))
    if q < 0: P.append(box('xa', (.022, .070, EH + .01), (X0 + .004, 0, EH / 2 + .005), bronze, 'move', bevel=.006, grain=False))
    o = join('exitL' if q < 0 else 'exitR', P, 'move', (X0 - .055, q * (EW + .0), 0)); o['open_rot'] = (0, 0, q * 100); o['ghost'] = 1
TXX = X0 - 2.1; slab(TXX, X0 + 0, -1.6, 1.6, -.002, floor, name='terrace')
for q in (-1, 1): box('tp', (2.0, .26, .80), (X0 - 1.12, q * 1.52, .40), trim, bevel=.02); sphere('tb', .15, (TXX + .02, q * 1.52, 1.0), trim, seg=16); box('tpp', (.34, .34, .90), (TXX + .02, q * 1.52, .45), trim, bevel=.02, grain=False)
box('tp2', (.26, 2.72, .80), (TXX + .02, 0, .40), trim, bevel=.02)
for q in (-1, 1): wall('y', q * EW, X0 - .12, X0, 0, EH, plain, face=-q)
slab(X0 - .12, X0, -EW, EW, EH, plain, up=False); wall('x', X0 - .12, -3.4, 3.4, -.6, 6.4, wallm, [(-EW, EW, 0, EH)], face=-1)
j = plane('sunset', 26, 13, (X0 - 9.0, 0, 1.9), picture('sunsetpic', f'{G}/sunset.png', 1), 'dyn', rot=(0, 0, 90)); j['unlit'] = 1; j['nobake'] = 1
piece('fern_02', 'a', (X0 - 2.6, 1.0, -.25), 0, 1.5, 1100); piece('fern_02', 'b', (X0 - 2.7, -.9, -.25), 120, 1.6, 1100)
# fires and greenery
for i, (x, y) in enumerate(((-12.75, -2.55), (-12.75, 2.55), (-18.05, 1.75), (-18.05, -1.75))): brazier(f'brazier{i}', x, y, trim, bronze, coal)
plants([('fern', -14.8, 3.05, .7), ('cala', -14.4, -3.05, 1.2), ('weed', -16.45, 2.9, 1.0), ('weed', -12.35, 1.2, 1.1)], 14)
for k, (a, l, r) in enumerate(((.5, 1.7, .018), (1.9, 1.2, .015), (3.6, 1.9, .02), (5.2, 1.4, .016))): x, y = CX + (RO - .06) * math.cos(a), (RO - .06) * math.sin(a); vine([(x, y, H + 1.95), (x, y, H + 1.4), (x + .04, y, H + 1.4 - l)], r, bark, 60 + k, .03)
gx, gy = -14.95, -2.35; vine([(gx, gy, 0), (gx + .02, gy, .7), (gx - .02, gy + .02, 1.22)], .045, bark, 31, .012); vine([(gx, gy, 1.02), (gx + .16, gy + .08, 1.18), (gx + .24, gy + .10, 1.20)], .022, bark, 32, .01); empty('guide', (gx - .02, gy + .02, 1.205), (0, 0, 60)); piece('fern_02', 'c', (gx, gy, 0), 0, .45, 900)
empty('spawn', (-12.35, 0, 0), (0, 0, 90))
# light
sun = lamp('SUN', (CX, 0, 9), (1, .74, .46), 6, angle=1.2); sun.rotation_euler = Vector((.20, -.16, -1)).to_track_quat('-Z', 'Y').to_euler(); lamp('AREA', (CX, 0, H + 1.9), (.74, .84, 1), 300, 1.4)
for x, y in ((-12.75, -2.55), (-12.75, 2.55), (-18.05, 1.75), (-18.05, -1.75)): lamp('POINT', (x, y, 1.25), (1, .60, .30), 42, .12)
lamp('POINT', (CX, 0, 3.0), (1, .84, .64), 66, .6); lamp('POINT', (AX, -1.6, 2.7), (1, .84, .64), 48, .4); lamp('POINT', (KX, 1.5, 2.7), (1, .84, .64), 48, .4); lamp('POINT', (AX, Y0 - .14, AZ + .28), (1, .86, .55), 3, .05); lamp('AREA', (X0 - 2.2, 0, 2.6), (1, .60, .34), 60, 1.8, (0, -60, 0)); lamp('POINT', (X0 - 1.2, 0, 2.2), (1, .66, .40), 24, .4)
finish_room('temple_sanctum', 2048, 224)
