"""Pharaoh's Pyramid, section 3: the Golden Chamber, high up inside, with a wall that opens on the sunrise."""
from pharaoh import *
random.seed(73); reset(); X0, X1, W, H = -18.8, -11.9, W3, 3.9; CX = (X0 + X1) / 2; M = mats(); gold, plain = M['gold'], M['plain']; EW, EH, DW, DH = .66, 2.06, 1.16, 2.42
gw = tex('sandstone_blocks_08', 2.4, tint=(.80, .60, .33), key='phagoldwall', nor=.9); M['wall'] = gw
room(X0, X1, H, M, east=(EW, EH), west=(DW, DH)); 
mg = picture('phafrieze', f'{G}/mus_frieze.png', .82); P = 1.24 * 4
for i, (ax, p, s0, s1, f) in enumerate((('y', W, X0, X1, -1), ('y', -W, X0, X1, 1), ('x', X1, -W, -EW - .32, -1), ('x', X1, EW + .32, W, -1), ('x', X0, -W, -DW - .32, 1), ('x', X0, DW + .32, W, 1))):
    mural(ax, p, s0, s1, 1.86, 3.10, mg, f, P, .13 * i)
    for z in (1.838, 3.122): run(ax, p, s0, s1, z, .044, .026, gold, f, .006)
    dado(ax, p, s0, s1, .19, .70, M, f); run(ax, p, s0, s1, .72, .05, .034, gold, f, .008)
for x in (-13.6, -15.35, -17.1): box('bm', (.34, 2 * W - .02, .22), (x, 0, H - .108), M['signs'], bevel=0, grain=False); [box('bme', (.012, 2 * W - .02, .024), (x + q * .174, 0, H - .205), gold, bevel=.002, grain=False) for q in (-1, 1)]
gate(X1, -1, EW, EH, M, 0); gate(X0, 1, DW, DH, M)
# two great leaves that slide apart into the wall
TH = .62; PX = X0 - TH
for q in (-1, 1): wall('y', q * DW, PX, X0, 0, DH, plain, [(X0 - .40, X0 - .14, 0, DH)], face=-q)
slab(PX, X0, -DW, DW, DH, plain, up=False); slab(PX, X0, -DW, DW, 0, M['floor']); dx = X0 - .27
for i, q in enumerate((-1, 1)):
    D = [box('lf', (.14, DW - .003, DH - .006), (dx, q * DW / 2, DH / 2), plain, 'move', bevel=.004, grain=False)]; fx = dx + .07
    for z0, z1, m in ((.16, .30, M['lapis']), (2.12, 2.26, M['lapis'])): D.append(box('lb', (.010, DW - .10, z1 - z0), (fx + .005, q * DW / 2, (z0 + z1) / 2), m, 'move', bevel=.002, grain=False))
    for z in (.14, .32, 2.10, 2.28): D.append(box('lg', (.014, DW - .10, .020), (fx + .006, q * DW / 2, z), gold, 'move', bevel=.003, grain=False))
    # half a rising sun on each leaf
    D.append(extrude('hs', [(0, -.34)] + [(q * .34 * math.sin(t), -.34 * math.cos(t)) for t in [math.pi * k / 24 for k in range(1, 24)]] + [(0, .34)], .020, (fx + .008, q * .002, 1.22), gold, 'move', rot=(90, 0, 90), bevel=.004) if q > 0 else extrude('hs', ([(0, -.34)] + [(q * .34 * math.sin(t), -.34 * math.cos(t)) for t in [math.pi * k / 24 for k in range(1, 24)]] + [(0, .34)])[::-1], .020, (fx + .008, q * .002, 1.22), gold, 'move', rot=(90, 0, 90), bevel=.004))
    for k in range(9): a = (k + .5) * math.pi / 9; L = .44 if k % 2 else .34; o = box('hr', (.012, .034, L), (fx + .006, q * (.42 + L / 2) * math.sin(a), 1.22 + (.42 + L / 2) * math.cos(a)), (gold, M['red'])[k % 2], 'move', bevel=.003, rot=(-q * math.degrees(a), 0, 0), grain=False); D.append(o)
    if i == 0: D.append(box('lc', (.020, .060, DH - .012), (dx - .078, 0, DH / 2), plain, 'move', bevel=.003, grain=False))  # covers the crack between the leaves
    o = join(f'leaf{i}', D, 'move', (dx, q * DW / 2, 0)); o['open_loc'] = (0, q * (DW - .02), 0)
# a little terrace outside, and the desert at sunrise
TX0 = PX - 1.75; slab(TX0, PX, -2.1, 2.1, 0, M['floor']); [box('tp', (.26, 4.2, .92), (TX0 + .13, 0, .46), M['wall'], bevel=.014, grain=False), box('tpt', (.34, 4.3, .08), (TX0 + .13, 0, .95), plain, bevel=.014)]; [(box('ts', (PX - TX0 - .26, .26, .92), ((PX + TX0 + .26) / 2, q * 1.97, .46), M['wall'], bevel=.014), box('tst', (PX - TX0 - .20, .34, .08), ((PX + TX0 + .24) / 2, q * 1.97, .95), plain, bevel=.014)) for q in (-1, 1)]
wall('x', PX, -6, 6, -3, 8, M['wall'], [(-DW, DW, 0, DH)], face=-1)
sk = backdrop('desertview', 34, -18.5, 14.8, 90, 270, (PX - .5, 0, 0), picture('pha_desertp', f'{G}/pha_desert.jpg', 1), n=60, u=(.25, .75))
# the sun boat on its stand, south side
BX, BY, BL = -15.45, -W + .72, 3.3; block(BX - 1.30, BX + 1.30, BY - .40, BY + .40, .52, M, body=M['signs'])
def hull():
    n, m = 40, 10; v = []; f = []
    for i in range(n + 1):
        t = i / n * 2 - 1; a = abs(t); x = BX + t * BL / 2 * (1 - .10 * max(0, a - .8) * 5 * .5); z = .80 + .10 * a ** 2 + (.95 * max(0, (a - .62) / .38) ** 2.0); w = .30 * (1 - a ** 2.6) ** .75 + .022; d = .235 * (1 - a ** 3) + .035
        for j in range(m + 1): p = math.pi * j / m; v.append((x, BY - w * math.cos(p), z - d * math.sin(p) ** .8))
    for i in range(n):
        for j in range(m): k = i * (m + 1) + j; f.append((k, k + 1, k + m + 2, k + m + 1))
    k0 = len(v); v += [((v[i * (m + 1)][0] + v[i * (m + 1) + m][0]) / 2, BY, v[i * (m + 1)][2]) for i in range(n + 1)]
    for i in range(n): f += [(i * (m + 1), (i + 1) * (m + 1), k0 + i + 1, k0 + i), (k0 + i, k0 + i + 1, (i + 1) * (m + 1) + m, i * (m + 1) + m)]
    o = mesh('hull', v, f, gold, smooth=50); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); return v, n, m
v, n, m = hull()
for q in (0, m): tube('gun', [(v[i * (m + 1) + q][0], v[i * (m + 1) + q][1], v[i * (m + 1) + q][2] + .006) for i in range(0, n + 1, 2)], .014, M['lapis'], seg=8)
for t in (0, n):
    x, y, z = v[t * (m + 1)][0], BY, v[t * (m + 1)][2]; s = -1 if t == 0 else 1
    for k in range(7): a = rad(-54 + 18 * k); sphere('bl', .115, (x + s * .02 + s * .10 * math.cos(a) * .5, y + .115 * math.sin(a), z + .115 * math.cos(a)), (M['lapis'], gold)[k % 2], seg=8, scale=(.24, .24, 1)); bpy.context.object.rotation_euler = (-a, 0, 0)
    ring_ = lathe('br', [(.030, 0), (.055, .008), (.055, .034), (.030, .042)], (x, y, z - .05), M['red'], seg=20)
for a, b in ((-.50, .24), (.50, .24)): [cyl('cp', .014, .52, (BX + a * .9, BY + q * b * .72, 1.03), gold, seg=10) for q in (-1, 1)]
box('cr', (1.10, .46, .035), (BX, BY, 1.305), M['red'], bevel=.008); box('crg', (1.14, .50, .018), (BX, BY, 1.285), gold, bevel=.005); [box('crs', (1.0, .010, .05), (BX, BY + q * .245, 1.255), M['mat'], bevel=0, grain=False) for q in (-1, 1)]; sphere('orb', .155, (BX, BY, 1.115), M['glow'], seg=28); lathe('orbs', [(0, 0), (.13, 0), (.10, .06), (.06, .10), (.10, .15), (0, .15)], (BX, BY, .84), gold, seg=26); lamp('POINT', (BX, BY + .1, 1.42 - .30), (1, .70, .34), 9, .15)
for k in range(5):
    for q in (-1, 1): x = BX - .86 + k * .43; tube('oar', [(x, BY + q * .24, .96), (x - .10, BY + q * .50, .66)], .009, M['wood'], seg=6); box('ob', (.05, .012, .18), (x - .125, BY + q * .555, .595), M['green'], bevel=.004, rot=(q * 40, 18, 0), grain=False)
for x in (-.72, .72): box('st', (.09, .40, .16), (BX + x, BY, .60), M['wood'], bevel=.01, grain=False)
# sand timers, north side
NX = -13.95; block(NX - .92, NX + .92, W - .84, W - .04, .78, M, body=M['stars']); empty('timers', (NX, W - .44, .7805))
# the broken eye, north wall
EX = -16.55; box('eb', (1.44, .10, 1.44), (EX, W - .05, 1.52), plain, bevel=.018, grain=False); box('ebg', (1.34, .012, 1.34), (EX, W - .104, 1.52), gold, bevel=.004); empty('eye', (EX, W - .1115, 1.52))
# the little pyramid, in front of the great door
KX = -17.05; block(KX - .34, KX + .40, -.94, .94, .62, M, body=M['lapis']); empty('climb', (KX, 0, .6205), (0, 0, 90))
for x, y in ((X1 - .34, W - .34), (X1 - .34, -W + .34), (X0 + .34, W - .34), (X0 + .34, -W + .34)): column(x, y, 0, H - .22, .20, M)
for i, (x, y) in enumerate(((X0 + .62, 2.05), (X0 + .62, -2.05), (-12.20, -1.20))): firebowl(i, x, y, M)
GX, GY = -12.62, 1.62; plinth(GX, GY, .92, .40, plain, gold); empty('guide', (GX, GY, .921), (0, 0, 130)); empty('steps', (X1 - .035, -1.74, 1.68), (0, 0, -90)); empty('spawn', (-12.5, 0, 0))
# treasure
model('treasure_chest', (-13.05, -W + .36, 0), 0, .95, budget=5500); model('brass_vase_01', (-13.62, -W + .30, 0), 0, 1.2, budget=4500); model('brass_vase_03', (-17.35, -W + .30, 0), 0, 2.2, budget=2600); model('brass_pot_01', (-17.66, -W + .34, 0), 0, 1.3, budget=3500)
for x in (-13.0, -15.35, -17.7): lamp('POINT', (x, 0, H - .60), (1, .76, .46), 18, .2)
lamp('AREA', (NX, W - 1.15, 3.1), (1, .82, .56), 12, 1.3, (-36, 0, 0), .12); lamp('AREA', (EX, W - 1.15, 3.1), (1, .82, .56), 14, 1.3, (-38, 0, 0), .12); lamp('AREA', (BX, BY + 1.0, 3.0), (1, .78, .46), 16, 2.2, (30, 0, 0), .12); lamp('AREA', (KX + 1.0, 0, 2.9), (1, .80, .50), 12, 1.0, (0, 34, 0))
s = lamp('SUN', (TX0, 0, 5), (1, .72, .44), 2.2, angle=3); s.rotation_euler = (rad(62), 0, rad(-90)); s.data.use_shadow = True
finish_room('pharaoh_king', 2048, 224)
