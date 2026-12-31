"""Pirate Galleon, section 3: the captain's cabin, with great windows across the stern."""
from ship import *
random.seed(73); reset(); M = mats(); r = random.Random(9)
X0, X1, W, H = -18.9, -11.9, 3.1, 2.85; DW, DH = .60, 2.08
M['hull'] = tex('weathered_brown_planks', 1.75, tint=(.62, .48, .31), key='shipcream', nor=.8); M['over'] = tex('wooden_planks', 1.7, tint=(.56, .50, .40), key='shipceil', nor=.8); green = tex('wooden_panels', 1.0, tint=(.05, .17, .15), key='shipgreen', nor=.6) if False else flat('shipgreen', (.035, .135, .118), .5); wood = tex('lacquered_cherry_wood', .9, tint=(.33, .145, .075), key='shipmahog', nor=.5); gilt = flat('gilt', (.80, .50, .15), .22, 1.0); velvet = tex('velour_velvet', .5, tint=(.42, .035, .045), key='shipvelvet', nor=.8); sheet = tex('rough_linen', .5, tint=(.62, .57, .47), key='shiplinen', nor=.7)
AX0, AX1, AZ0, AZ1 = -17.42, -16.18, .62, 1.52                                # secret cupboard behind the portrait
decked(X0, X1, W, H, M, ribs=(-12.02, -13.55, -15.10, -18.0), ports=((), [(AX0, AX1, AZ0, AZ1)]), low=wood, beams=(-12.02, -13.55, -15.10, -16.60, -18.0), knees=False)
for x in (-13.55, -15.10, -18.0): [knee(x, s, W, H, M['beam']) for s in (-1, 1)]
# panelling along both sides: a green field framed in gold between the ribs
for s, a, b in ((1, -13.46, -12.12), (1, -15.0, -13.65), (1, -17.9, -15.2), (-1, -13.46, -12.12), (-1, -15.0, -13.65)):
    n = max(1, round((b - a) / 1.35)); w = (b - a) / n
    for i in range(n): c = a + w * (i + .5); box('pf', (w - .16, .018, .86), (c, s * (W - .004), 1.06), green, bevel=.006, grain=False); [box('pg', (w - .16, .026, .022), (c, s * (W - .008), 1.06 + e * .43), gilt, bevel=.004) for e in (-1, 1)]; [box('pg', (.022, .026, .86), (c + e * (w - .16) / 2, s * (W - .008), 1.06), gilt, bevel=.004, grain=False) for e in (-1, 1)]
for s in (-1, 1): box('rail', (X1 - X0, .07, .055), ((X0 + X1) / 2, s * (W - .035), 1.635), gilt, bevel=.012) if False else None

# ---- east bulkhead with the way in
bulkhead(X1, W, H, -1, wood, [(-DW, DW, 0, DH)])
for q in (-1, 1): box('dj', (.12, .15, DH + .02), (X1 - .05, q * (DW + .075), DH / 2 + .01), M['beam'], bevel=.016, grain=False)
box('dl', (.14, 2 * DW + .40, .17), (X1 - .06, 0, DH + .085), M['beam'], bevel=.018); lathe('dcr', [(0, 0), (.13, 0), (.15, .02), (.12, .045), (.05, .06), (0, .06)], (X1 - .12, 0, DH + .30), gilt, seg=24, rot=(0, -90, 0))

# ---- the stern: windows wall to wall, doors to the gallery in the middle, a seat under each side
SY, SZ0, SZ1, GD = 2.52, .92, 2.36, .56; bulkhead(X0, W, H, 1, wood, [(-SY, -GD - .12, SZ0, SZ1), (GD + .12, SY, SZ0, SZ1), (-GD, GD, 0, SZ1)])
for s in (-1, 1):
    a, b = GD + .12, SY; w = (b - a) / 2
    for i in range(2): q0, q1 = a + w * i, a + w * (i + 1); lattice('win', X0 - .02, min(s * q0, s * q1), max(s * q0, s * q1), SZ0, SZ1, M, 3, 5, mat=M['cream'])
    box('wsl', (.16, b - a + .14, .06), (X0 + .06, s * (a + b) / 2, SZ0 - .03), gilt, bevel=.012); box('wmu', (.13, .12, SZ1 + .02), (X0 + .03, s * (GD + .06), SZ1 / 2 + .01), M['beam'], bevel=.016, grain=False); box('wmp', (.05, .05, SZ1 - .2), (X0 + .10, s * (GD + .06), SZ1 / 2), gilt, bevel=.012, grain=False)
    sy = s * 1.80; box('seat', (.56, 2.10, .40), (X0 + .29, sy, .22), wood, bevel=.012); box('seatb', (.60, 2.14, .05), (X0 + .30, sy, .44), M['beam'], bevel=.012); [box('cush', (.52, .68, .10), (X0 + .29, sy + (k - 1) * .70, .505), velvet, bevel=.04, grain=False) for k in range(3)]
    [box('spn', (.012, .60, .26), (X0 + .575, sy + (k - 1) * .68, .22), green, bevel=.005, grain=False) for k in range(3)]
box('whd', (.17, 2 * SY + .30, .15), (X0 + .06, 0, SZ1 + .075), M['beam'], bevel=.018); box('whg', (.05, 2 * SY + .30, .03), (X0 + .155, 0, SZ1 + .06), gilt, bevel=.008)
for s in (-1, 1):      # the pair of doors, opening outwards
    y0, y1 = (0.004, GD - .004) if s > 0 else (-GD + .004, -.004); P = lattice('sd', X0 - .03, y0, y1, .52, SZ1 - .01, M, 3, 5, .055, .045, M['cream'], 'move') + [box('sdp', (.045, GD - .008, .515), (X0 - .03, (y0 + y1) / 2, .262), M['cream'], 'move', bevel=.006, grain=False), box('sdq', (.014, GD - .16, .36), (X0 - .003, (y0 + y1) / 2, .27), green, 'move', bevel=.006, grain=False), sphere('sdk', .020, (X0 + .015, s * .06, 1.02), gilt, 'move', 12)]
    o = join(f'sterndoor{0 if s < 0 else 1}', P, 'move'); set_origin(o, (X0 - .03, s * (GD - .004), 0)); o['open_rot'] = (0, 0, s * -105)
# the stern gallery outside
slab(X0 - 1.25, X0, -1.9, 1.9, -.01, M['deck'])
for i in range(17): y = -1.8 + i * .225; baluster(X0 - 1.15, y, 0, .86, M['red'])
for s in (-1, 1): [baluster(X0 - .95 + k * .24, s * 1.86, 0, .86, M['red']) for k in range(4)]; box('gr2', (1.16, .10, .06), (X0 - .62, s * 1.86, .885), gilt, bevel=.014)
box('gr1', (.10, 3.84, .06), (X0 - 1.15, 0, .885), gilt, bevel=.014); lamp6((X0 - 1.15, 1.86, .912), M, .40); lamp6((X0 - 1.15, -1.86, .912), M, .40)
backdrop('nightview', 26, -11.5, 18.4, 0, 360, (-9, 0, 0), picture('ship_vista_night', f'{G}/ship_vista_night.jpg', 1), n=80); backdrop('dawnview', 25.4, -11.24, 18.0, 0, 360, (-9, 0, 0), picture('ship_vista_dawn', f'{G}/ship_vista_dawn.jpg', 1), n=80)

# ---- the helm: a wheel on its stand with the compass tipped up behind it, set so you look over it and out of the windows
HX = -15.55; box('hb', (.66, .90, .07), (HX, 0, .035), M['beam'], bevel=.016)
for q in (-1, 1): extrude('hs', [(-.27, .06), (.27, .06), (.13, .28), (.10, .90), (.13, 1.02), (-.13, 1.02), (-.10, .90), (-.13, .28)], .07, (HX - .05, q * .20, 0), wood, rot=(90, 0, 0), bevel=.008)
box('hbr', (.12, .41, .16), (HX - .05, 0, .93), M['beam'], bevel=.010); cyl('hax', .038, .46, (HX + .07, 0, .93), M['brass'], seg=18, rot=(0, 90, 0)); box('htop', (.38, .74, .05), (HX - .05, 0, 1.045), wood, bevel=.012); shipwheel('wheel', (HX + .30, 0, .93), -90, M, .42)
CX, CZ = HX - .10, 1.56; lathe('bin', [(0, -.13), (.05, -.13), (.105, -.105), (.150, -.05), (.166, -.004), (.166, .006), (.180, .008), (.180, .022), (.158, .022), (.156, .0), (0, .0)], (CX, 0, CZ), M['brass'], seg=44, rot=(0, 60, 0)); lathe('bst', [(0, 0), (.15, 0), (.15, .025), (.07, .05), (.042, .10), (.036, .34), (.055, .38), (0, .38)], (CX - .06, 0, 1.07), M['brass'], seg=30)
empty('compass', (CX + .010, 0, CZ + .006), (0, 0, 90))
for q in (-1, 1): cyl('bnp', .017, .82, (CX - .10, q * .33, 1.47), M['brass'], seg=14); sphere('bnk', .028, (CX - .10, q * .33, 1.07 + .82), M['brass'], seg=14)
box('hbd', (.035, .98, .34), (CX - .085, 0, 1.985), wood, bevel=.010); empty('lamps', (CX - .064, 0, 1.985), (0, 0, 90))
# the map on its own sloping stand, right beside the wheel
TX, TY = -15.62, 1.02; t = rad(34); box('msb', (.026, .90, .66), (TX, TY, 1.22), wood, bevel=.008, rot=(0, -math.degrees(t), 0)); box('msl', (.07, .90, .035), (TX + .335 * math.sin(t) + .03, TY, 1.22 - .335 * math.cos(t)), M['beam'], bevel=.008); cyl('msp', .034, .95, (TX - .03, TY, .53), wood, seg=18); [box('msf', (.62 if q else .09, .09 if q else .62, .06), (TX - .02, TY, .03), M['beam'], bevel=.012) for q in (0, 1)]; empty('mapstand', (TX + .013 * math.cos(t), TY, 1.22 + .013 * math.sin(t)), (0, 0, 90))

# ---- the captain's portrait, and what's behind it
D = .66; yb = -W - D; wall('y', yb, AX0, AX1, AZ0, AZ1, velvet, face=1); wall('x', AX0, yb, -W, AZ0, AZ1, velvet, face=1); wall('x', AX1, yb, -W, AZ0, AZ1, velvet, face=-1); slab(AX0, AX1, yb, -W, AZ0, velvet); slab(AX0, AX1, yb, -W, AZ1, velvet, up=False)
coins(((AX0 + AX1) / 2 + .06, -W - .32, AZ0), 1.08, .58, .26, M, 3); model('brass_goblets', (AX1 - .28, -W - .22, AZ0 + .13), 50, .75, budget=3500); empty('hoard', ((AX0 + AX1) / 2, -W - .30, AZ0 + .30), (0, 0, 180))
for i, c in enumerate(((.55, .02, .05), (.02, .22, .50), (.03, .38, .16), (.40, .08, .46))): lathe('gem', [(0, 0), (.022, .012), (.030, .024), (.022, .034), (0, .034)], (AX0 + .22 + i * .19, -W - .10 - .05 * (i % 2), AZ0 + .10 + .03 * (i % 2)), flat(f'jewel{i}', c, .08), seg=8, smooth=5, rot=(20 * i, 14, 0))
fw, fh = AX1 - AX0 + .10, AZ1 - AZ0 + .10; pc = ((AX0 + AX1) / 2, -W + .045, (AZ0 + AZ1) / 2); P = [box('pbk', (fw, .03, fh), pc, M['dark'], 'move', bevel=.004)]
for e in (-1, 1): P += [box('pfr', (fw + .10, .07, .075), (pc[0], pc[1] + .015, pc[2] + e * fh / 2), gilt, 'move', bevel=.018), box('pfr', (.075, .07, fh - .06), (pc[0] + e * fw / 2, pc[1] + .015, pc[2]), gilt, 'move', bevel=.018, grain=False)]
o = join('portrait', P, 'move'); set_origin(o, pc); o['open_loc'] = (1.36, 0, 0); empty('portraitface', (pc[0], pc[1] + .017, pc[2]), (0, 0, 180)); box('prl', (2.86, .03, .035), (pc[0] + .66, -W + .02, AZ1 + .13), gilt, bevel=.008)

# ---- sand tray, north side
SX, SY2 = -14.32, W - .72; box('stt', (1.16, 1.02, .05), (SX, SY2, .74), M['beam'], bevel=.012); [[box('stl', (.08, .08, .72), (SX + a * .50, SY2 + b * .43, .36), M['beam'], bevel=.012, grain=False) for a in (-1, 1)] for b in (-1, 1)]
for q in (-1, 1): box('sts', (1.10, .05, .15), (SX, SY2 + q * .465, .82), wood, bevel=.010); box('stu', (.05, .88, .15), (SX + q * .525, SY2, .82), wood, bevel=.010)
slab(SX - .5, SX + .5, SY2 - .44, SY2 + .44, .845, tex('coast_sand_01', .7, tint=(.80, .66, .43), key='traysand', nor=.8)); empty('sand', (SX, SY2, .847), (0, 0, 0))

# ---- pearl board on a round table, south side
PX, PY = -13.02, -W + 1.02; model('round_wooden_table_01', (PX, PY, 0), 20, 1.0, budget=2500); bpy.context.view_layer.update(); th = max((o.matrix_world @ Vector(c)).z for o in bpy.data.objects if o.type == 'MESH' and 'round_wooden' in o.name for c in o.bound_box); print('table top', th); empty('pearls', (PX, PY, th), (0, 0, 180)); model('WoodenChair_01', (-12.27, -W + .50, 0), 48, 1.0, budget=2500)

# ---- captain's desk by the north window, with her map
DX, DY = -17.05, W - .78; box('dt', (1.50, .80, .05), (DX, DY, .78), wood, bevel=.014); box('dtl', (1.30, .60, .012), (DX, DY - .02, .81), green, bevel=.004)
for q in (-1, 1):
    box('dp', (.40, .70, .74), (DX + q * .50, DY, .385), wood, bevel=.012, grain=False); [box('dd', (.34, .02, .19), (DX + q * .50, DY - .357, .17 + k * .225), wood, bevel=.008, grain=False) for k in range(3)]; [sphere('dk', .014, (DX + q * .50, DY - .375, .17 + k * .225), gilt, seg=10) for k in range(3)]
model('seadogs_compass', (DX + .46, DY + .10, .806), 30, 1.15, budget=3500); model('brass_candleholders', (DX - .52, DY + .20, .803), 0, .62, budget=9000, drop=('candleholder_01',)) if os.path.exists(f'{ASSETS}/models/brass_candleholders') else None; model('book_encyclopedia_set_01', (DX + .50, DY + .26, .806), 0, .8, budget=2500) if False else None; empty('guide', (DX + .30, DY + .20, .806), (0, 0, 20))
model('ArmChair_01', (DX + .05, DY - .98, 0), 170, .95, budget=5000) if False else None

# ---- bunk, sea chest, a model of the ship, cutlasses
BX, BY = -12.62, W - .62; box('bk', (1.22, .98, .46), (BX, BY, .24), wood, bevel=.012); box('bm', (1.16, .90, .16), (BX, BY, .54), sheet, bevel=.05, grain=False); box('bq', (.86, .94, .06), (BX - .16, BY, .64), velvet, bevel=.028, grain=False); box('bp', (.30, .62, .13), (BX + .42, BY, .67), sheet, bevel=.055, grain=False); box('bb', (1.22, .05, .30), (BX, BY - .48, .58), wood, bevel=.012)
for i in range(2): box('bpf', (.50, .014, .28), (BX - .29 + i * .58, BY - .495, .24), green, bevel=.006, grain=False)
model('GothicCommode_01', (-14.35, -W + .40, 0), 180, .80, budget=5000); bpy.context.view_layer.update(); ch = max((o.matrix_world @ Vector(c)).z for o in bpy.data.objects if o.type == 'MESH' and 'Commode' in o.name for c in o.bound_box); model('dutch_ship_medium', (-14.35, -W + .42, ch - .002), 0, .030, budget=16000); print('commode', ch)
for q in (-1, 1): model('wooden_handle_saber', (-12.75 + q * .02, -W + .16, 1.50), 0, .85, budget=1800, tilt=(0, q * 48), prefix=f'sab{q}')
o = plane('rug', 2.7, 1.9, (-14.15, 0, .012), picture('shiprug', f'{G}/rug.png', .9), 'static', rot=(-90, 0, 90)); chest('capchest', (-18.35 if False else -15.72, W - .42, 0), 180, M, .78, .46, .30, .19)
LN = ((-13.0, -.75, 2.02), (-15.0, 1.25, 2.02), (-16.6, -1.1, 2.05), (-17.6, 1.0, 2.05))
for x, y, z in LN: lamp6((x, y, z), M, .34, H)
empty('spawn', (-12.55, 0, 0), (0, 0, 90))
# light
for s in (-1, 1): lamp('AREA', (X0 - .5, s * 1.6, 1.7), (.50, .66, 1), 70, 1.8, (0, -90, 0), 1.3)
lamp('AREA', (X0 - .5, 0, 1.4), (.50, .66, 1), 45, 1.0, (0, -90, 0), 1.9)
for x, y, z in LN: lamp('POINT', (x, y, z - .06), (1, .68, .37), 44, .10)
lamp('AREA', (-15.3, 0, 2.5), (1, .80, .58), 34, 4.5, (0, 0, 0), 3.0); lamp('POINT', ((AX0 + AX1) / 2, -W - .20, AZ1 - .10), (1, .74, .40), 12, .08); lamp('POINT', (DX - .4, DY, 1.25), (1, .68, .37), 12, .06); lamp('POINT', (PX, PY + .2, 1.55), (1, .74, .46), 14, .15); lamp('POINT', (SX, 1.8, 1.7), (1, .74, .46), 12, .15); lamp('POINT', (-16.8, -1.9, 1.9), (1, .74, .46), 11, .15)
finish_room('galleon_cabin', 2048, 224)
