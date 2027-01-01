"""Set pieces for the Time Machine: a sloping attic with rain on the skylights, the fan door, clocks that stopped at four, a brass cabin with buttoned leather, and a white garden at the far end of time."""
from theatre import *
from theatre import _finish
from atlantis import ring, torus, Lump, sheet, grid
import sleuth, timeart, atlantis as atl; timeart.make()
from viking import backcloth
from PIL import Image
W1, KNEE, H1, RIDGE = 2.8, 2.20, 3.15, 1.75      # the attic: half its width, where the slope starts, the top, and where the slope stops
DR, DZ = 1.25, 1.02; FLOORGAP = math.sqrt(DR * DR - DZ * DZ)      # the round doorways, and half their width at the floor
pol = lambda r, t, x: (x, r * math.sin(t), DZ + r * math.cos(t))      # clockwise from twelve, looking west


def mats():
    M = sleuth.mats(); P = lambda k, n, r=.8, t=0: M.update({k: picture('chr' + k, f'{G}/chr_{n}.jpg', r)}) or M[k].__setitem__('tile', t)
    M.update(wood=tex('fine_grained_wood', 1.3, tint=(.34, .170, .090), key='chrwood', nor=.45), oak=tex('fine_grained_wood', 1.2, tint=(.52, .310, .165), key='chroak', nor=.4), floor=tex('old_wooden_floor_02', 2.2, tint=(.60, .385, .235), key='chrfloor', nor=.5), beam=tex('weathered_planks', 1.5, tint=(.40, .255, .155), key='chrbeam', nor=.8), crate=tex('weathered_planks', 1.1, tint=(.66, .49, .31), key='chrcrate', nor=.6), leather=tex('brown_leather', .8, tint=(.47, .100, .078), key='chrleather', nor=.5), plaster=flat('chrplaster', (.80, .73, .60), .85), marble=tex('marble_01', 1.5, tint=(.90, .87, .90), key='chrmarble', nor=.1),
        gold=flat('chrbrass', (.88, .62, .27), .26, 1.0), copper=flat('chrcopper', (.74, .375, .225), .30, 1.0), steel=flat('chrsteel', (.60, .61, .64), .26, 1.0), iron=flat('chriron', (.065, .066, .076), .48, .7), petrol=flat('chrpetrol', (.018, .092, .115), .34), teal=flat('chrteal', (.030, .190, .190), .34), cream=flat('chrcream', (.86, .78, .62), .45), red=flat('chrred', (.50, .050, .045), .36), black=flat('chrblack', (.016, .015, .020), .6), glass=flat('chrglass', (.50, .66, .68), .05, .35), rope=flat('chrrope', (.62, .48, .30), .9), straw=flat('chrstraw', (.74, .55, .24), .9), bulb=flat('chrbulb', (.55, .80, 1), .3, 0, (.30, .62, 1), 5.0), leaf=flat('chrleaf', (.10, .28, .13), .6), white=flat('chrwhite', (.90, .88, .84), .5),
        aqua=flat('chraqua', (.30, .95, .88), .4, 0, (.20, .90, .80), 2.2), petalA=flat('chrpetala', (.93, .47, .60), .7, 0, (.90, .32, .50), .16), petalB=flat('chrpetalb', (.20, .62, .58), .7, 0, (.10, .62, .56), .16), petalC=flat('chrpetalc', (.97, .82, .66), .7, 0, (1, .66, .44), .16), birch=tex('marble_01', .5, tint=(.74, .68, .72), key='chrbirch', nor=.6), soil=flat('chrsoil', (.075, .052, .045), .95),
        glow=flat('chrglow', (1, .86, .60), .5, 0, (1, .70, .36), 4.0))
    P('ages', 'ages', .8); P('paper', 'paper', .85, .95); P('blue', 'blue', .8); P('chalk', 'chalk', .9); P('rug', 'rug', .95); P('dials', 'dials', .45); P('great', 'great', .45); P('door', 'door', .42); P('heavens', 'heavens', .55); P('plate', 'plate', .35); M['vault'] = M['heavens']; M['views'] = picture('chrviews', f'{G}/chr_views.jpg', .35, 0, .62); M['rain'] = picture('chrrain', f'{G}/chr_rain.jpg', .3, 0, .85); M['frame'] = M['wood']; M['dark'] = M['black']; M['brass'] = M['gold']; M['tin'] = M['plaster']; M['trunk'] = M['leather']; M['hide'] = M['rope']; return M


AGE = lambda k: ((k % 4) / 4 + .0006, .5 - .5 * (k // 4) + .001, (k % 4) / 4 + .2494, 1 - .5 * (k // 4) - .001)
BLUE = lambda k: ((k % 2) / 2 + .001, .5 - .5 * (k // 2) + .001, (k % 2) / 2 + .499, 1 - .5 * (k // 2) - .001)
DIAL = AGE
def discpic(name, at, r, mat, M, axis, face, uv, kind='static', n=40, inset=.985):
    """A round picture on a wall, or anything else flat that faces along x or y."""
    q = 1 if (axis == 'x') == (face > 0) else -1; cu, cv, ru, rv = (uv[0] + uv[2]) / 2, (uv[1] + uv[3]) / 2, (uv[2] - uv[0]) / 2 * inset, (uv[3] - uv[1]) / 2 * inset; v, w = [at], [(cu, cv)]
    for i in range(n): a = 2 * math.pi * i / n; u, z = r * math.cos(a), r * math.sin(a); v.append(AX(axis, at[0] if axis == 'x' else at[1], face, 0, (at[1] if axis == 'x' else at[0]) + q * u, at[2] + z)); w.append((cu + ru * math.cos(a), cv + rv * math.sin(a)))
    o = sheet(name, v, [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)], w, M[mat]); o['kind'] = kind; return o
def lay(axis, face): return (0, 90 * face, 0) if axis == 'x' else (-90 * face, 0, 0)
def dial(axis, pos, a, z, r, k, M, face, rim='gold', deep=.045, n=40):
    """A round clock or gauge in a metal case, stuck at four like everything else in here."""
    c = lambda d: AX(axis, pos, face, d, a, z); lathe('dc', [(0, 0), (r + .022, 0), (r + .022, deep * .7), (r + .010, deep), (r - .003, deep), (r - .006, deep * .72), (0, deep * .72)], c(0), M[rim], seg=n, rot=lay(axis, face), smooth=50); return discpic('df', c(deep * .72 + .0022), r - .008, 'great' if k < 0 else 'dials', M, axis, face, (0, 0, 1, 1) if k < 0 else DIAL(k), n=n)


# ---------------------------------------------------------------- the attic
def slope_(s, u, x, d=0.0):
    """A point on the sloping ceiling: s is which side, u goes from the knee (0) to the top (1), d is how far into the room."""
    a, b = (W1, KNEE), (RIDGE, H1); L = math.hypot(a[0] - b[0], b[1] - a[1]); n = (-(b[1] - a[1]) / L, -(a[0] - b[0]) / L); return (x, s * (a[0] + (b[0] - a[0]) * u + n[0] * d), a[1] + (b[1] - a[1]) * u + n[1] * d)
def slopes(x0, x1, M, lights=((), ())):
    """Both slopes and the flat bit in the middle, with skylights let into them. Each light is (from, to)."""
    for s, LS in zip((-1, 1), lights):
        xs = sorted({x0, x1, *[a for q in LS for a in q]})
        for a, b in zip(xs, xs[1:]):
            lit_ = any(q[0] <= a and b <= q[1] for q in LS)
            for u0, u1 in (((0, .13), (.87, 1)) if lit_ else ((0, 1),)): o = mesh('slp', [slope_(s, u0, a), slope_(s, u0, b), slope_(s, u1, b), slope_(s, u1, a)], [(0, 1, 2, 3)[::-1 if s < 0 else 1]], M['plaster']); o.data.flip_normals() if (o.data.polygons[0].normal.z > 0) else None
        for a, b in LS:
            q = [slope_(s, .13, a, -.10), slope_(s, .13, b, -.10), slope_(s, .87, b, -.10), slope_(s, .87, a, -.10)]; o = sheet('rain', q, [(0, 1, 2, 3)], [(0, 0), (1, 0), (1, 1), (0, 1)], M['rain']); o.data.flip_normals() if o.data.polygons[0].normal.z > 0 else None
            E = [((a, .13), (b, .13)), ((b, .13), (b, .87)), ((b, .87), (a, .87)), ((a, .87), (a, .13))]
            for (xa, ua), (xb, ub) in E: o = mesh('rvl', [slope_(s, ua, xa), slope_(s, ub, xb), slope_(s, ub, xb, -.10), slope_(s, ua, xa, -.10)], [(0, 1, 2, 3)], M['cream']); c = Vector(slope_(s, .5, (a + b) / 2, -.05)); f = o.data.polygons[0]; o.data.flip_normals() if f.normal.dot(c - Vector(f.center)) < 0 else None
            up = tuple(Vector(slope_(s, 0, 0, 1)) - Vector(slope_(s, 0, 0, 0)))
            for (xa, ua), (xb, ub) in E: beam3('skf', slope_(s, ua, xa, .012), slope_(s, ub, xb, .012), .075, .050, M['wood'], up=up, bevel=.006)
            for k in (1, 2): x = a + (b - a) * k / 3; beam3('skb', slope_(s, .13, x, -.070), slope_(s, .87, x, -.070), .030, .040, M['wood'], up=up, bevel=.004)
            beam3('skm', slope_(s, .5, a, -.0705), slope_(s, .5, b, -.0705), .030, .040, M['wood'], up=up, bevel=.004)
            m = Vector(slope_(s, .5, (a + b) / 2, .10)); l = lamp('AREA', tuple(m), (.62, .76, 1), 26, b - a - .1, (0, 0, 0), .9); l.rotation_euler = Vector(up).to_track_quat('-Z', 'Y').to_euler()
    slab(x0, x1, -RIDGE, RIDGE, H1, M['plaster'], up=False)
def trusses(xs, M):
    for x in xs:
        for s in (-1, 1): up = tuple(Vector(slope_(s, 0, 0, 1)) - Vector(slope_(s, 0, 0, 0))); beam3('tr', slope_(s, -.02, x, .045), slope_(s, 1.03, x, .045), .13, .10, M['beam'], up=up, bevel=.012); box('tp', (.11, .10, .13), (x, s * (W1 - .13), KNEE - .115), M['beam'], bevel=.012, rot=(s * 40, 0, 0), grain=False)
        box('tc', (.13, 2 * RIDGE + .12, .12), (x, 0, H1 - .060), M['beam'], bevel=.012)
def gable(x, face, M, hole=True, mat='paper'):
    """An end wall with sloping shoulders, and the round way through."""
    O = [(-W1, 0), (-W1, KNEE), (-RIDGE, H1), (RIDGE, H1), (W1, KNEE), (W1, 0)]
    if hole: a = math.acos(-DZ / DR); O += [(DR * math.sin(t), DZ + DR * math.cos(t)) for t in np.linspace(a, -a, 64)]
    o = mesh('gab', [(x, y, z) for y, z in O], [tuple(range(len(O)))], M[mat]); o.data.flip_normals() if o.data.polygons[0].normal.x * face < 0 else None; bpy.ops.object.select_all(action='DESELECT'); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.triangulate(bm, faces=bm.faces, ngon_method='EAR_CLIP'); bm.to_mesh(o.data); bm.free(); return o
def hoop(x0, x1, r0, r1, mat, kind='static', seg=72, z=DZ): return lathe('hp', [(r0, x0), (r1, x0), (r1, x1), (r0, x1), (r0, x0)], (0, 0, z), mat, kind, seg, (0, 90, 0), 40)
def bolts(x, r, n, M, face, mat='gold', s=.020, lo=.05):
    for i in range(n):
        y, z = r * math.sin(2 * math.pi * i / n), DZ + r * math.cos(2 * math.pi * i / n)
        if z > lo: lathe('bt', [(0, .9 * s), (.6 * s, .75 * s), (.95 * s, .25 * s), (s, 0), (0, 0)][::-1], (x, y, z), M[mat], seg=12, rot=(0, 90 * face, 0))
def slices(x, M, n=12):
    """The clock door, in twelve slices laid one behind the next, with one gold hand in front that gathers them up. All of them turn about the middle."""
    uvp = lambda y, z: (.5 + .5 * .998 * y / DR, .5 + .5 * .998 * (z - DZ) / DR); R_ = DR + .045; t = .0085
    for i in range(n):
        a0, a1 = 2 * math.pi * i / n - .004, 2 * math.pi * (i + 1) / n + .030; A = np.linspace(a0, a1, 8); P = [(0, DZ)] + [(R_ * math.sin(a), DZ + R_ * math.cos(a)) for a in A]; xf = x - .010 * i; m = len(P); v = [(xf, *p) for p in P] + [(xf - t, *p) for p in P]; f = [tuple(range(m)), tuple(range(2 * m - 1, m - 1, -1))] + [(j, j + m, (j + 1) % m + m, (j + 1) % m) for j in range(m)]; uv = [uvp(min(DR, max(-DR, y)), min(DZ + DR, max(DZ - DR, z))) for _, y, z in v]; o = sheet('sl', v, f, uv, M['door'], 30)
        bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); o = join('fan_' + 'abcdefghijkl'[i], [o], 'move', (xf, 0, DZ)); o.visible_shadow = False
    L = DR * .90; q = x + .012; O = [extrude('ha', [(-.030, -.20), (-.018, .0), (-.026, L * .58), (-.075, L * .62), (0, L), (.075, L * .62), (.026, L * .58), (.018, 0), (.030, -.20), (0, -.26)], .012, (q, 0, DZ), M['gold'], 'move', rot=(90, 0, 90), bevel=.002), lathe('hb', [(0, .040), (.050, .036), (.088, .014), (.094, 0), (0, 0)][::-1], (q, 0, DZ), M['gold'], 'move', 36, (0, 90, 0)), sphere('hj', .032, (q + .036, 0, DZ), M['red'], 'move', 20)]; o = join('hand', O, 'move', (q, 0, DZ)); o.visible_shadow = False
def fanway(M, x=-3.5):
    """The brass ring round the way in, and the gap in the floor that the door turns in."""
    hoop(x - .055, x + .045, DR, DR + .125, M['gold']); hoop(x + .044, x + .058, DR + .012, DR + .030, M['copper']); hoop(x + .044, x + .058, DR + .096, DR + .114, M['copper']); bolts(x + .044, DR + .063, 24, M, 1, 'copper'); b = math.sqrt(DR * DR - DZ * DZ)
    lathe('tn', [(DR, x - .35), (DR, x - .190)], (0, 0, DZ), M['copper'], seg=72, rot=(0, 90, 0)).data.flip_normals(); lamp('POINT', (x - .27, 0, DZ), (1, .76, .48), 7, .12); slab(x - .35, x, -DR, DR, 0, M['floor']); box('sill', (.160, 2 * b + .02, .010), (x - .120, 0, .0012), M['gold'], bevel=.002, grain=False); box('slit', (.126, 2 * b + .03, .0115), (x - .120, 0, .0012), M['black'], bevel=0, grain=False)
    for px, f in ((x - .054, -1), (x - .191, 1)):      # the dark slot the slices live in: nobody can see past the edge of it
        v = []; N = 72; r0, r1 = DR + .0005, DR + .42
        for i in range(N): a = 2 * math.pi * i / N; v += [(px, r0 * math.sin(a), DZ + r0 * math.cos(a)), (px, r1 * math.sin(a), DZ + r1 * math.cos(a))]
        o = mesh('sk', v, [(2 * i, 2 * ((i + 1) % N), 2 * ((i + 1) % N) + 1, 2 * i + 1) for i in range(N)], M['black']); o.data.flip_normals() if o.data.polygons[0].normal.x * f < 0 else None
    lathe('so', [(DR + .42, x - .191), (DR + .42, x - .054)], (0, 0, DZ), M['black'], seg=72, rot=(0, 90, 0))


def tesla(x, y, z, M, h=.95, s=1.0):
    """A coil of copper on a wooden stand, with a brass doughnut on top that hums."""
    O = [cyl('tb', .17, .05, (0, 0, .025), M['wood'], seg=32, bevel=.008), cyl('tc', .125, .03, (0, 0, .065), M['petrol'], seg=32, bevel=.004), cyl('tx', .060, h - .22, (0, 0, .08 + (h - .22) / 2), M['cream'], seg=24)]; n = 22
    for i in range(n): O.append(torus(.0625, .0085, (0, 0, .12 + (h - .32) * i / (n - 1)), M['copper'], (0, 0, 0), 24, 6))
    O += [torus(.135, .0065, (0, 0, .10 + .020 * i), M['copper'], (0, 0, 0), 30, 6) for i in range(4)] + [cyl('tp', .085, .014, (0, 0, h - .135), M['wood'], seg=28), cyl('tq', .018, .07, (0, 0, h - .10), M['gold'], seg=14), torus(.115, .046, (0, 0, h - .05), M['gold'], (0, 0, 0), 40, 14), sphere('tt', .070, (0, 0, h - .045), M['gold'], seg=22), sphere('tk', .018, (0, 0, h + .040), M['bulb'], seg=12)]; return place('tesla', O, x, y, z, 0, s)
def pipe(P, r, M, mat='copper', joints=True, seg=3):
    """A bent metal pipe with collars where it turns."""
    Q = [Vector(P[0])]
    for a, b, c in zip(P, P[1:], P[2:]): a, b, c = Vector(a), Vector(b), Vector(c); k = min(.07, (b - a).length * .4, (c - b).length * .4); Q += [b + (a - b).normalized() * k, b, b + (c - b).normalized() * k]
    Q.append(Vector(P[-1])); tube('pp', [tuple(q) for q in Q], r, M[mat], seg=seg)
    if joints:
        for a, b in zip(P, P[1:]):
            a, b = Vector(a), Vector(b); d = (b - a).normalized(); L = (b - a).length
            for t in ((.10, L - .10) if L > .35 else ()): o = cyl('pj', r * 1.45, .035, tuple(a + d * t), M['gold'], seg=16, bevel=.003); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = d.to_track_quat('Z', 'Y'); bpy.context.view_layer.update()
def teapot(x, y, z, M, rot=0, mat='cream', s=1.0):
    O = [lathe('tp', [(0, 0), (.045, 0), (.050, .006), (.078, .035), (.084, .062), (.070, .098), (.042, .114), (.040, .120), (0, .120)], (0, 0, 0), M[mat], seg=30), lathe('tl', [(0, .118), (.044, .118), (.040, .128), (.018, .138), (.008, .142), (.013, .152), (.010, .162), (0, .164)], (0, 0, 0), M[mat], seg=26), tube('ts', [(.066, 0, .040), (.110, 0, .052), (.122, 0, .090), (.150, 0, .112)], .0125, M[mat], seg=3), tube('th', [(-.066, 0, .088), (-.118, 0, .100), (-.128, 0, .050), (-.072, 0, .034)], .0070, M[mat], seg=3), lathe('tg', [(.0815, .058), (.0852, .060), (.0852, .066), (.0815, .068), (.0815, .058)], (0, 0, 0), M['gold'], seg=30)]; return place('teapot', O, x, y, z, rot, s)
def cup(x, y, z, M, mat='cream', s=1.0): return place('cup', [lathe('cs', [(0, .002), (.030, 0), (.056, .010), (.058, .013), (.030, .006), (0, .006)], (0, 0, 0), M[mat], seg=24), lathe('cu', [(0, .008), (.018, .008), (.034, .030), (.038, .056), (.035, .056), (.031, .030), (.014, .013), (0, .013)], (0, 0, 0), M[mat], seg=24), lathe('ct', [(0, .046), (.0345, .046)], (0, 0, 0), M['wood'], seg=20), tube('ch', [(.035, 0, .046), (.058, 0, .044), (.055, 0, .024), (.030, 0, .024)], .0035, M[mat], seg=2)], x, y, z, 30, s)
def longcase(x, y, rot, M, h=2.08):
    """A grandfather clock. It's four o'clock."""
    w, g = M['wood'], M['gold']; O = [box('lb', (.46, .28, .46), (0, 0, .23), w, bevel=.010), box('lc', (.48, .30, .05), (0, 0, .475), w, bevel=.012, grain=False), box('lk', (.50, .31, .07), (0, 0, .035), w, bevel=.010, grain=False), box('lt', (.33, .22, .92), (0, .02, .95), w, bevel=.006), box('lh', (.46, .28, .48), (0, 0, h - .42), w, bevel=.008), box('lg', (.50, .31, .05), (0, 0, h - .675), w, bevel=.012, grain=False), box('lf', (.52, .32, .05), (0, 0, h - .165), w, bevel=.012, grain=False), extrude('lp', [(-.25, 0), (.25, 0), (.25, .03), (.16, .07), (.07, .14), (0, .165), (-.07, .14), (-.16, .07), (-.25, .03)], .27, (0, 0, h - .140), w, rot=(90, 0, 0), bevel=.004), sphere('lo', .030, (0, 0, h + .045), g, seg=14), *[sphere('lo', .024, (q * .21, 0, h - .095), g, seg=12) for q in (-1, 1)], box('ld', (.20, .006, .70), (0, -.093, .96), M['black'], bevel=.002, grain=False)]
    O += [box('le', (.016, .010, .70), (q * .104, -.094, .96), g, bevel=.002, grain=False) for q in (-1, 1)] + [cyl('lw', .020, .16, (q * .045, -.108, 1.06 + .05 * q), g, seg=14) for q in (-1, 1)] + [cyl('lr', .004, .44, (0, -.103, .98), g, seg=8), lathe('lq', [(0, 0), (.050, 0), (.050, .006), (.030, .012), (0, .014)], (0, -.100, .74), g, seg=26, rot=(90, 0, 0)), lathe('ln', [(.170, 0), (.190, 0), (.190, .014), (.170, .014), (.170, 0)], (0, -.140, h - .42), g, seg=40, rot=(90, 0, 0)), discpic('lz', (0, -.1425, h - .42), .172, 'dials', M, 'y', -1, DIAL(4))]; return place('longcase', O, x, y, 0, rot)
def crate(x, y, s, rot, M, z=0, h=None):
    """A packing case with battens."""
    h = h or s; O = [box('kb', (s - .03, s - .03, h - .03), (0, 0, h / 2), M['crate'], bevel=.004)]
    for a in (-1, 1):
        for b in (-1, 1): O += [box('kp', (.055, .055, h), (a * (s / 2 - .0275), b * (s / 2 - .0275), h / 2), M['crate'], bevel=.005)]
        for zz in (.035, h - .035): O += [box('kr', (s - .11, .030, .07), (0, a * (s / 2 - .015), zz), M['crate'], bevel=.004), box('kr', (.030, s - .11, .07), (a * (s / 2 - .015), 0, zz), M['crate'], bevel=.004)]
    O.append(box('kt', (s + .01, s + .01, .018), (0, 0, h + .006), M['crate'], bevel=.004)); return place('crate', O, x, y, z, rot)
def armillary(x, y, z, M, r=.30):
    """A globe lamp inside brass rings, hung from the top."""
    cyl('ad', .010, H1 - z - r, (x, y, (H1 + z + r) / 2), M['gold'], seg=10); lathe('ac', [(0, .030), (.060, .026), (.072, 0), (0, 0)][::-1], (x, y, H1 - .030), M['gold'], seg=24)
    for i, (a, b, q) in enumerate(((90, 0, 1.0), (0, 0, .97), (66, 40, .93), (58, -50, .86))): torus(r * q, .0095, (x, y, z), M['gold' if i != 2 else 'copper'], (a, 0, b), 44, 6)
    sphere('ag', r * .40, (x, y, z), M['glow'], seg=26); [sphere('ak', .020, (x + r * .9 * math.cos(a), y + r * .9 * math.sin(a), z + .06 * math.sin(a * 2)), M[m], seg=12) for a, m in ((.5, 'petrol'), (2.3, 'copper'), (4.4, 'red'))]; lamp('POINT', (x, y, z - r - .06), (1, .78, .50), 46, .16)


# ---------------------------------------------------------------- inside the machine
W2, SP2, RI2 = 2.5, 2.10, 1.10; H2 = SP2 + RI2      # half the width of the cabin, where its roof starts to curve, and how far up the curve goes
def dots(name, P, r, mat, n=8, kind='static', flat_=.7):
    """Lots of little studs in one mesh. P is a list of (place, which way they stick out)."""
    v, f = [], []
    for c, d in P:
        c, d = Vector(c), Vector(d).normalized(); a = d.cross(Vector((0, 0, 1)) if abs(d.z) < .9 else Vector((1, 0, 0))).normalized(); b = d.cross(a); k = len(v)
        for q, h in ((1.0, 0), (.78, .55)): v += [tuple(c + (a * math.cos(2 * math.pi * i / n) + b * math.sin(2 * math.pi * i / n)) * r * q + d * r * h * flat_) for i in range(n)]
        v.append(tuple(c + d * r * flat_)); f += [(k + i, k + (i + 1) % n, k + n + (i + 1) % n, k + n + i) for i in range(n)] + [(k + n + i, k + n + (i + 1) % n, k + 2 * n) for i in range(n)]
    return mesh(name, v, f, mat, kind, 70)
def quilt(s, x0, x1, z0, z1, M, holes=(), px=.34, pz=.27, deep=.036, fine=9):
    """Buttoned leather on a side wall. Holes are (x, z, r) rounds left out of it."""
    nx, nz = round((x1 - x0) / px * fine), round((z1 - z0) / pz * fine); X = np.linspace(x0, x1, nx + 1); Z = np.linspace(z0, z1, nz + 1); U = lambda x, z: ((x - x0) / px, (z - z0) / pz); H_ = lambda x, z: deep * (abs(math.sin(math.pi * (U(x, z)[0] + U(x, z)[1])) * math.sin(math.pi * (U(x, z)[0] - U(x, z)[1])))) ** .45; v = [(x, s * (W2 - .004 - H_(x, z)), z) for z in Z for x in X]; inn = lambda x, z: any(math.hypot(x - a, z - b) < h for a, b, h in holes); f = [q for q in grid(nx, nz) if not inn(sum(v[i][0] for i in q) / 4, sum(v[i][2] for i in q) / 4)]
    o = mesh('qlt', v, [q[::-1] for q in f] if s < 0 else f, M['leather'], smooth=75); m = sum(p.normal.y for p in o.data.polygons); o.data.flip_normals() if m * s > 0 else None
    B = [(x0 + px * (i + j) / 2, z0 + pz * (i - j) / 2) for i in range(60) for j in range(-30, 60)]; dots('btn', [((x, s * (W2 - .006), z), (0, -s, 0)) for x, z in B if x0 - .01 < x < x1 + .01 and z0 + .01 < z < z1 - .01 and not any(math.hypot(x - a, z - b) < h + .055 for a, b, h in holes)], .014, M['gold']); return o
def porthole(x, s, z, k, M, r=.345, h=.44):
    """A round brass window in a side wall, with another age going past outside it."""
    y = s * W2; C = [(r * math.cos(2 * math.pi * i / 64), r * math.sin(2 * math.pi * i / 64)) for i in range(64)]; c = r + .098; O = [(c * math.cos(2 * math.pi * i / 64), c * math.sin(2 * math.pi * i / 64)) for i in range(64)]
    extrude('po', O, .034, (x, s * (W2 - .036), z), M['copper'], rot=(90, 0, 0), holes=[C[::-1]], bevel=.005); torus(r + .028, .026, (x, s * (W2 - .052), z), M['gold'], (90, 0, 0), 56, 12); torus(r + .004, .010, (x, s * (W2 - .056), z), M['steel'], (90, 0, 0), 48, 8); torus(c, .010, (x, s * (W2 - .048), z), M['gold'], (90, 0, 0), 64, 8)
    dots('pr', [((x + (r + .075) * math.cos(a), s * (W2 - .0528), z + (r + .075) * math.sin(a)), (0, -s, 0)) for a in np.linspace(0, 2 * math.pi, 13)[:-1]], .015, M['gold'], 10); [box('ph', (.05, .055, .05), (x + q * (r + .055), s * (W2 - .070), z), M['gold'], bevel=.008, grain=False) for q in (-1,)]
    lathe('pt', [(r + .002, -.0145), (r + .002, .060)] if s > 0 else [(r + .002, .0145), (r + .002, -.060)], (x, y, z), M['black'], seg=48, rot=(-90, 0, 0)); d = .125; u0, v1 = (k % 4) / 4, 1 - .5 * (k // 4); w = .46
    plane('pv', 2 * w, 2 * w, (x, y + s * d, z), M['views'], rot=(0, 0, 0 if s > 0 else 180), uv=(u0 + .0008, v1 - .4992, u0 + .2492, v1 - .0008))
    for a, b, face in (((x - w, x - w), None, 1), ((x + w, x + w), None, -1)): wall('x', a[0], min(y + s * .05, y + s * d), max(y + s * .05, y + s * d), z - w, z + w, M['black'], face=face)
    for zz, up in ((z - w, True), (z + w, False)): slab(x - w, x + w, min(y + s * .05, y + s * d), max(y + s * .05, y + s * d), zz, M['black'], up=up)
def endwall(x, face, M, mat='petrol'):
    """The flat end of the cabin: a round-topped plate with the round way through in it, and rivets all along the edge."""
    a = math.acos(-DZ / DR); O = [(-W2, 0), (-W2, SP2)] + [(-W2 * math.cos(math.pi * i / 36), SP2 + RI2 * math.sin(math.pi * i / 36)) for i in range(1, 36)] + [(W2, SP2), (W2, 0)] + [(DR * math.sin(t), DZ + DR * math.cos(t)) for t in np.linspace(a, -a, 64)]
    o = mesh('end', [(x, y, z) for y, z in O], [tuple(range(len(O)))], M[mat]); o.data.flip_normals() if o.data.polygons[0].normal.x * face < 0 else None; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.triangulate(bm, faces=bm.faces, ngon_method='EAR_CLIP'); bm.to_mesh(o.data); bm.free()
    P = [(-(W2 - .09), z) for z in np.arange(1.10, SP2, .16)] + [((W2 - .09), z) for z in np.arange(1.10, SP2, .16)] + [(-(W2 - .09) * math.cos(t), SP2 + (RI2 - .09) * math.sin(t)) for t in np.linspace(0, math.pi, 26)]; dots('rv', [((x, y, z), (face, 0, 0)) for y, z in P], .016, M['gold']); return o
def doorring(x, face, M):
    """The brass ring round a round doorway, standing out from the wall at x towards face."""
    a, b = sorted((x - face * .01, x + face * .045)); hoop(a, b, DR, DR + .125, M['gold']); q = sorted((x + face * .044, x + face * .058)); hoop(*q, DR + .012, DR + .030, M['copper']); hoop(*q, DR + .096, DR + .114, M['copper']); bolts(x + face * .044, DR + .063, 24, M, face, 'copper')
def tunnel_(x0, x1, M, mat='copper'): lathe('tn', [(DR, x0), (DR, x1)], (0, 0, DZ), M[mat], seg=72, rot=(0, 90, 0)).data.flip_normals(); slab(x0, x1, -FLOORGAP - .01, FLOORGAP + .01, 0, M['floor']); lamp('POINT', ((x0 + x1) / 2, 0, DZ), (1, .76, .48), 32 * abs(x1 - x0), .12)      # a soft light in the way through, or the lining's nearly black
def halves(x, M):
    """The great clock face in two halves, which slide apart into the wall. It says four o'clock."""
    R_ = DR + .045; t = .05; n = 60; K = DR - .012
    for s, nm in ((1, 'faceN'), (-1, 'faceS')):
        A = np.linspace(0, math.pi, n + 1); m = n + 1; C = lambda r, x_: [(x_, s * r * math.sin(a), DZ + r * math.cos(a)) for a in A]; v = [(x, 0, DZ)] + C(K, x) + C(R_, x) + [(x - t, 0, DZ)] + C(R_, x - t); I, O, B = 1, 1 + m, 2 + 2 * m; E_ = len(v); v += [v[j] for j in (0, B - 1, B, O, I, B + n, O + n, I + n)]; f = [(0, I + i, I + i + 1) for i in range(n)] + [(I + i, O + i, O + i + 1, I + i + 1) for i in range(n)] + [(O + i, B + i, B + i + 1, O + i + 1) for i in range(n)] + [(B - 1, B + i + 1, B + i) for i in range(n)] + [(E_, E_ + 1, E_ + 2, E_ + 3, E_ + 4), (E_, E_ + 7, E_ + 6, E_ + 5, E_ + 1)]
        U = lambda r, a: (.5 + .4985 * s * r * math.sin(a), .5 + .4985 * r * math.cos(a)); uv = [(.5, .5)] + [U(K / DR, a) for a in A] + [U(1, a) for a in A] + [(.5, .5)] + [U(1, a) for a in A] + [(.5, .994)] * 8; o = sheet('hf', v, f, uv, M['great'], 30)
        bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); join(nm, [o], 'move', (x, s * DR / 2, DZ)).visible_shadow = False
def pocket(x0, x1, half, M):
    """The dark slot a pair of sliding halves goes into, between two plates with a round hole in each."""
    Z0, Z1 = DZ - DR - .06, DZ + DR + .08; slab(x0, x1, -half, half, Z0, M['black']); slab(x0, x1, -half, half, Z1, M['black'], up=False); [wall('y', s * half, x0, x1, Z0, Z1, M['black'], face=-s) for s in (-1, 1)]; r = DR + .0006; a = math.acos((DZ - Z0) / r) if (DZ - Z0) < r else 0; P = [(r * math.sin(t), DZ + r * math.cos(t)) for t in np.linspace(0, 2 * math.pi, 73)[:-1]]; O = [(-half - .02, Z0 - .02), (half + .02, Z0 - .02), (half + .02, Z1 + .02), (-half - .02, Z1 + .02)]
    for px in (x0 - .0031, x1 + .0031): extrude('pl', O, .006, (px, 0, 0), M['black'], rot=(90, 0, 90), holes=[P[::-1]], smooth=10)
def lever(x, y, z, M, lean=18, rot=0, col='red', h=.20):
    """A brass lever with a round knob, on its own little slot."""
    return place('lever', [box('la', (.055, .15, .012), (0, 0, .006), M['gold'], bevel=.003, grain=False), box('lb', (.014, .12, .004), (0, 0, .0125), M['black'], bevel=0, grain=False), cyl('lc', .008, h, (0, -math.sin(rad(lean)) * h / 2, math.cos(rad(lean)) * h / 2), M['steel'], seg=12, rot=(lean, 0, 0)), sphere('ld', .024, (0, -math.sin(rad(lean)) * h, math.cos(rad(lean)) * h), M[col], seg=16)], x, y, z, rot)
def seat(x, y, M, rot=0, h=.60, r=.30):
    """A round leather stool on a brass foot."""
    lathe('sf', [(0, 0), (r * .86, 0), (r * .86, .02), (r * .30, .07), (.045, .13), (.045, h - .16), (r * .55, h - .12), (r * .92, h - .10), (0, h - .10)], (x, y, 0), M['gold'], seg=36); lathe('sc', [(0, h - .10), (r * .96, h - .10), (r * 1.02, h - .07), (r * 1.02, h - .03), (r * .90, h - .004), (r * .55, h), (0, h - .004)], (x, y, 0), M['leather'], seg=40); sphere('sb', .018, (x, y, h - .002), M['gold'], seg=12)


# ---------------------------------------------------------------- the garden at the far end of time
W3, GZ, RX = 3.2, 1.42, -18.30; SKY = (-15.35, 0, 1.6)      # half its width, how high the middle of the great ring is, and where it stands
def petals(name, P, M, mats_, seed=1, s=.050):
    """A cloud of blossom: lots of little puffs, each one eight flat sides, in a few colours."""
    R = random.Random(seed); L = [([], []) for _ in mats_]
    for c, r in P:
        c = Vector(c); n = int(150 * (r / .40) ** 2)
        for _ in range(n):
            d = Vector((R.gauss(0, 1), R.gauss(0, 1), R.gauss(0, 1))).normalized(); q = c + Vector((d.x, d.y, d.z * .72)) * r * R.uniform(.62, 1.0); a = (d + Vector((R.uniform(-.5, .5), R.uniform(-.5, .5), R.uniform(-.5, .5)))).normalized(); u = a.cross(Vector((.3, .2, 1))).normalized(); w = a.cross(u); k = s * R.uniform(.7, 1.35); v, f = L[min(len(L) - 1, int(R.random() ** 1.6 * len(L)))]; b = len(v)
            v += [tuple(q + u * k), tuple(q + w * k), tuple(q - u * k), tuple(q - w * k), tuple(q + a * k * .55), tuple(q - a * k * .55)]; f += [(b + i, b + (i + 1) % 4, b + 4) for i in range(4)] + [(b + (i + 1) % 4, b + i, b + 5) for i in range(4)]
    for (v, f), m in zip(L, mats_): mesh(name, v, f, M[m], smooth=None)
def whitetree(x, y, z, h, M, seed, cols=('petalA', 'petalC'), r=.46, lean=(0, 0)):
    """A white tree with its head full of blossom."""
    R = random.Random(seed); O = Lump(); tips = []; q0 = Vector((x, y, z - .05)); q1 = Vector((x + lean[0] * .4 + R.uniform(-.06, .06), y + lean[1] * .4 + R.uniform(-.06, .06), z + h * .36)); q2 = Vector((x + lean[0], y + lean[1], z + h * .62)); O.limb([q0, (q0 + q1) / 2 + Vector((.03, -.02, 0)), q1, (q1 + q2) / 2 + Vector((-.02, .03, 0)), q2], .085, 12, .050, cap=False)
    for k in range(6):
        a = 6.283 * k / 6 + R.uniform(-.3, .3); d = h * R.uniform(.17, .27); b = q1.lerp(q2, R.uniform(.55, 1)); e = Vector((q2.x + d * math.cos(a), q2.y + d * math.sin(a), q2.z + h * R.uniform(.10, .26))); O.limb([b, b.lerp(e, .5) + Vector((0, 0, -.04)), e], .034, 8, .016); tips.append((tuple(e + Vector((0, 0, .06))), r * R.uniform(.72, 1.0)))
    tips.append(((q2.x, q2.y, q2.z + h * .30), r * 1.1)); O.done('wt', M['birch'], smooth=60); petals('wb', tips, M, cols, seed)
def tub(x, y, M, r=.46, h=.44):
    """A round marble planter with a brass rim."""
    lathe('tb', [(0, 0), (r * .80, 0), (r * .86, .03), (r * .80, .07), (r * .86, h * .5), (r, h - .05), (r * 1.04, h - .02), (r * 1.02, h), (r * .88, h), (r * .86, h - .05), (0, h - .05)], (x, y, 0), M['marble'], seg=44, smooth=40); torus(r * 1.01, .014, (x, y, h - .012), M['gold'], seg=48, n=8); lathe('ts', [(r * .865, h - .045), (0, h - .030)], (x, y, 0), M['soil'], seg=32); torus(r * .835, .010, (x, y, .075), M['aqua'], seg=44, n=6)
def balustrade(axis, pos, a0, a1, M, face, h=.96, every=.205):
    """White marble, with a brass rail and a line of soft light along the foot. Axis and pos say which way it runs, as with a wall."""
    L = a1 - a0; m = (a0 + a1) / 2; A = lambda d, a, z: AX(axis, pos, face, d, a, z); B = lambda w, l, hh: SZ(axis, w, l, hh); box('bk', B(.26, L, .13), A(0, m, .065), M['marble'], bevel=.010, grain=False); box('bt', B(.20, L, .070), A(0, m, h - .085), M['marble'], bevel=.012, grain=False); box('bs', B(.010, L - .10, .022), A(.131, m, .070), M['aqua'], bevel=0, grain=False); P = [(.020, 0), (.052, .0), (.052, .035), (.036, .055), (.030, .09), (.056, .25), (.060, .33), (.044, .46), (.026, .58), (.030, .62), (.046, .645), (.046, .70), (.02, .70)]
    n = max(1, round(L / every)); k = h - .12 - .13; v, f = [], []; sg = 14
    for i in range(n):
        c = A(0, a0 + L * (i + .5) / n, .130)
        for j, (r, z) in enumerate(P): b = len(v); v += [(c[0] + r * math.cos(2 * math.pi * q / sg), c[1] + r * math.sin(2 * math.pi * q / sg), c[2] + z / .70 * k) for q in range(sg)]; f += [(b - sg + q, b - sg + (q + 1) % sg, b + (q + 1) % sg, b + q) for q in range(sg)] if j else []
    mesh('bl', v, f, M['marble'], smooth=50); tube('br', [A(0, a0, h - .018), A(0, m, h - .018), A(0, a1, h - .018)], .034, M['gold'], seg=1)
def pier(x, y, M, h=1.10, lamp_=True):
    """A square marble post, with a globe of light on it if you want one."""
    box('pb', (.34, .34, .16), (x, y, .08), M['marble'], bevel=.012, grain=False); box('pp', (.27, .27, h - .22), (x, y, .16 + (h - .22) / 2), M['marble'], bevel=.010, grain=False); box('pc', (.35, .35, .065), (x, y, h - .0325), M['marble'], bevel=.014, grain=False); box('pg', (.290, .290, .022), (x, y, h - .078), M['gold'], bevel=.004, grain=False)
    if lamp_: lathe('pl', [(0, 0), (.085, 0), (.085, .018), (.050, .040), (.046, .075), (.064, .090), (0, .090)], (x, y, h), M['gold'], seg=26); sphere('po', .105, (x, y, h + .178), M['glow'], seg=24); lamp('POINT', (x, y, h + .34), (1, .78, .52), 2.6, .10)
def front(x, M, w=2.74, sp=2.10, rise=1.28):
    """The nose of the machine, from outside: enamel, brass and two big lamps."""
    a = math.acos(-DZ / DR); O = [(-w, 0), (-w, sp)] + [(-w * math.cos(math.pi * i / 40), sp + rise * math.sin(math.pi * i / 40)) for i in range(1, 40)] + [(w, sp), (w, 0)] + [(DR * math.sin(t), DZ + DR * math.cos(t)) for t in np.linspace(a, -a, 64)]
    o = mesh('end', [(x, y, z) for y, z in O], [tuple(range(len(O)))], M['petrol']); o.data.flip_normals() if o.data.polygons[0].normal.x > 0 else None; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.triangulate(bm, faces=bm.faces, ngon_method='EAR_CLIP'); bm.to_mesh(o.data); bm.free()
    atl.hoop(x - .035, w + .060, 0, sp, rise + .060, M, .11, .17, 34, 'gold'); atl.hoop(x - .030, w - .30, 0, sp, rise - .30, M, .05, .022, 34, 'copper'); C = [(s * (w - .20), z) for s in (-1, 1) for z in np.arange(.20, sp, .20)] + [((w - .20) * math.cos(t), sp + (rise - .20) * math.sin(t)) for t in np.linspace(.05, math.pi - .05, 30)]; dots('rv', [((x, y, z), (-1, 0, 0)) for y, z in C], .020, M['gold']); doorring(x, -1, M)
    for s in (-1, 1):
        y, z = s * 1.86, 1.94; lathe('hl', [(0, 0), (.16, 0), (.20, .05), (.235, .20), (.262, .225), (.262, .262), (.225, .262), (.205, .215), (0, .190)], (x, y, z), M['gold'], seg=44, rot=(0, -90, 0), smooth=45); cyl('hg', .200, .010, (x - .222, y, z), M['glow'], seg=40, rot=(0, 90, 0), bevel=.003); torus(.235, .010, (x - .262, y, z), M['copper'], (0, 90, 0), 44, 8); lamp('SPOT', (x - .30, y, z), (1, .80, .52), 30, .10, (0, 62, 180 - s * 12)) if False else None
    plane('np', 1.30, 1.30 * 260 / 1400, (x - .0110, 0, 2.60), M['plate'], rot=(0, 0, -90)); box('nb', (.010, 1.34, .285), (x - .0050, 0, 2.60), M['gold'], bevel=.003, grain=False)
def hull(x0, x1, M, w=2.74, sp=2.10, rise=1.28):
    """The outside of the machine, going back behind its nose."""
    A = [(-w, -.30), (-w, sp)] + [(-w * math.cos(math.pi * i / 26), sp + rise * math.sin(math.pi * i / 26)) for i in range(1, 26)] + [(w, sp), (w, -.30)]; m = len(A); N = 5; v = [(x0 + (x1 - x0) * j / N, y, z) for j in range(N + 1) for y, z in A]; o = mesh('hull', v, [(j * m + i, j * m + i + 1, (j + 1) * m + i + 1, (j + 1) * m + i) for j in range(N) for i in range(m - 1)], M['petrol'], smooth=40); o.data.flip_normals() if o.data.polygons[0].normal.y > 0 else None
    for x in np.arange(x1 - 1.3, x0, -1.3): atl.hoop(x, w + .035, 0, sp, rise + .035, M, .09, .036, 26, 'gold')
def greatring(M):
    """The great ring the machine opens: brass, as thick as your arm, with a groove of light round it and the hours in copper."""
    x = RX; hoop(x - .10, x + .10, DR, DR + .26, M['gold'], z=GZ); [hoop(x + s * .099 - .008, x + s * .099 + .008, DR + .020, DR + .050, M['copper'], z=GZ) for s in (-1, 1)]; [hoop(x + s * .099 - .008, x + s * .099 + .008, DR + .205, DR + .235, M['copper'], z=GZ) for s in (-1, 1)]; hoop(x + .098, x + .104, DR + .118, DR + .140, M['aqua'], z=GZ)
    for i in range(12):
        a = 2 * math.pi * i / 12; y, z = (DR + .129) * math.sin(a), GZ + (DR + .129) * math.cos(a)
        if z > .62: lathe('rg', [(0, .034), (.030, .030), (.052, .012), (.056, 0), (0, 0)][::-1], (x + .099, y, z), M['copper'], seg=22, rot=(0, 90, 0)); sphere('rj', .026, (x + .124, y, z), M['aqua'], seg=14)
    for s in (-1, 1): extrude('rb', [(0, 0), (.52, 0), (.52, .10), (.40, .16), (.26, .46), (.20, .86), (.14, .90), (0, .62)], .30, (x, s * 1.10, .40), M['marble'], rot=(90, 0, 90) if s > 0 else (90, 0, -90), bevel=.012, smooth=30)
def skies():
    """The far end of time, all the way round, and the top of the sky."""
    src, es = f'{G}/chr_vista.jpg', f'{G}/chr_east.jpg'; E = (-52, 62); r = 66.0
    for i, (a, b) in enumerate(((64, 141.333), (141.333, 218.667), (218.667, 296))): shell_(f'sky_{i}', slice_(src, f'chr_sky{i}', a, b, E, (64, 296), 2048), a, b, *E, r)
    for i, (a, b) in enumerate(((0, 64), (-64, 0))): shell_(f'sky_s{i}', slice_(es, f'chr_side{i}', a, b, E, (-64, 64), 1024), a, b, *E, r, 30)
    t = f'{G}/chr_top.jpg'; n = 512; im = Image.open(src).convert('RGB'); im = im.resize((928, 456), Image.LANCZOS) if im.size[0] > 928 else im; c = np.median(np.asarray(im, 'f4')[1:5].reshape(-1, 3), 0); q = np.random.default_rng(4); a = np.zeros((n, n, 3), 'f4') + c; m = 150; sy, sx, sv = q.integers(2, n - 2, m), q.integers(2, n - 2, m), q.random(m) ** 2.5 * 190 + 30
    for dy, dx, w in ((0, 0, 1), (0, 1, .4), (0, -1, .4), (1, 0, .4), (-1, 0, .4)): np.add.at(a, (sy + dy, sx + dx), (sv * w)[:, None] * np.array((.95, .93, 1)))
    Image.fromarray(a.clip(0, 255).astype('u1')).save(t, quality=94); v, uv, f = [], [], []; rr = math.cos(rad(62)) * 1.02
    for j in range(7):
        e = rad(61.4 + 28.5 * j / 6)
        for i in range(48): a = 2 * math.pi * i / 48; h = math.cos(e) / rr; v.append((SKY[0] + r * 1.006 * math.cos(e) * math.cos(a), SKY[1] + r * 1.006 * math.cos(e) * math.sin(a), SKY[2] + r * 1.006 * math.sin(e))); uv.append((.5 + .49 * h * math.cos(a), .5 + .49 * h * math.sin(a)))
    f = [(j * 48 + i, (j + 1) * 48 + i, (j + 1) * 48 + (i + 1) % 48, j * 48 + (i + 1) % 48) for j in range(6) for i in range(48)]; backcloth('sky_top', v, f, uv, picture('chrsky_top', sleuth.dim(t), 1))
def slice_(src, name, a0, a1, E, A, px):
    """One piece of a painted sky, between these angles."""
    p = f'{G}/{name}.jpg'
    if not os.path.exists(p) or os.path.getmtime(p) < os.path.getmtime(src): Image.MAX_IMAGE_PIXELS = None; im = Image.open(src); W_, H_ = im.size; u = lambda a: (A[1] - a) / (A[1] - A[0]) * W_; c = im.crop((round(u(a1)), 0, round(u(a0)), H_)); c.resize((px, max(4, round(px * c.size[1] / c.size[0] / 4) * 4)), Image.LANCZOS).save(p, quality=95)
    return sleuth.dim(p)
def shell_(name, pic, a0, a1, e0, e1, r, n=40, m=24): return sleuth.shell(name, pic, a0, a1, e0, e1, r, n, m, 'dyn', SKY, 'chr' + name)
def beach():
    """Sixteen sixty, on the far side of the ring: the painted beach wrapped round the middle of the ring, with its sand laid out flat so that somebody can walk on it."""
    A0, A1, E0, E1 = 80, 280, -60, 60; eye, zs, R = 1.5, .405, 42.0; n, EL = 72, [-88, -74] + [-60 + 3.0 * i for i in range(18)] + [-6 + 1.0 * i for i in range(13)] + [6 + 54 / 12 * i for i in range(1, 13)]; EL = sorted(set(EL)); v, uv, f = [], [], []
    for e in EL:
        for i in range(n + 1):
            a = A1 + (A0 - A1) * i / n; d = (math.cos(rad(a)) * math.cos(rad(e)), math.sin(rad(a)) * math.cos(rad(e)), math.sin(rad(e))); k = min(R, (eye - .005) / -d[2]) if d[2] < 0 else R; v.append((RX + k * d[0], k * d[1], .40 + eye + k * d[2])); uv.append((i / n, (max(E0, e) - E0) / (E1 - E0)))
    for j in range(len(EL) - 1):
        for i in range(n): q = j * (n + 1) + i; f.append((q, q + 1, q + n + 2, q + n + 1))
    im = Image.open(f'{G}/chr_dawn.jpg'); p = f'{G}/chr_beach_vista.jpg'
    if not os.path.exists(p) or os.path.getmtime(p) < os.path.getmtime(f'{G}/chr_dawn.jpg'): im.resize((2048, 1228), Image.LANCZOS).save(p, quality=95)
    o = backcloth('beach', v, f, uv, picture('chrbeach', p, 1)); o.hide_render = 'look' in sys.argv[0] and not os.environ.get('BEACH'); return o
