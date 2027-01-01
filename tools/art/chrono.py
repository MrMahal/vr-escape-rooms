"""Set pieces for the Time Machine: a sloping attic with rain on the skylights, the fan door, clocks that stopped at four, a brass cabin with buttoned leather, and a white garden at the far end of time."""
from theatre import *
from theatre import _finish
from atlantis import ring, torus, Lump, sheet, grid
import sleuth, timeart; timeart.make()
W1, KNEE, H1, RIDGE = 2.8, 2.20, 3.15, 1.75      # the attic: half its width, where the slope starts, the top, and where the slope stops
DR, DZ = 1.25, 1.02; FLOORGAP = math.sqrt(DR * DR - DZ * DZ)      # the round doorways, and half their width at the floor
pol = lambda r, t, x: (x, r * math.sin(t), DZ + r * math.cos(t))      # clockwise from twelve, looking west


def mats():
    M = sleuth.mats(); P = lambda k, n, r=.8, t=0: M.update({k: picture('chr' + k, f'{G}/chr_{n}.jpg', r)}) or M[k].__setitem__('tile', t)
    M.update(wood=tex('fine_grained_wood', 1.3, tint=(.34, .170, .090), key='chrwood', nor=.45), oak=tex('fine_grained_wood', 1.2, tint=(.52, .310, .165), key='chroak', nor=.4), floor=tex('old_wooden_floor_02', 2.2, tint=(.60, .385, .235), key='chrfloor', nor=.5), beam=tex('weathered_planks', 1.5, tint=(.40, .255, .155), key='chrbeam', nor=.8), crate=tex('weathered_planks', 1.1, tint=(.66, .49, .31), key='chrcrate', nor=.6), leather=tex('brown_leather', .8, tint=(.47, .100, .078), key='chrleather', nor=.5), plaster=flat('chrplaster', (.80, .73, .60), .85), marble=tex('marble_01', 1.5, tint=(.90, .87, .90), key='chrmarble', nor=.1),
        gold=flat('chrbrass', (.88, .62, .27), .26, 1.0), copper=flat('chrcopper', (.74, .375, .225), .30, 1.0), steel=flat('chrsteel', (.60, .61, .64), .26, 1.0), iron=flat('chriron', (.065, .066, .076), .48, .7), petrol=flat('chrpetrol', (.018, .092, .115), .34), teal=flat('chrteal', (.030, .190, .190), .34), cream=flat('chrcream', (.86, .78, .62), .45), red=flat('chrred', (.50, .050, .045), .36), black=flat('chrblack', (.016, .015, .020), .6), glass=flat('chrglass', (.50, .66, .68), .05, .35), rope=flat('chrrope', (.62, .48, .30), .9), straw=flat('chrstraw', (.74, .55, .24), .9), bulb=flat('chrbulb', (.55, .80, 1), .3, 0, (.30, .62, 1), 5.0), leaf=flat('chrleaf', (.10, .28, .13), .6), white=flat('chrwhite', (.90, .88, .84), .5),
        glow=flat('chrglow', (1, .86, .60), .5, 0, (1, .70, .36), 4.0))
    P('ages', 'ages', .8); P('views', 'views', .5); P('paper', 'paper', .85, .95); P('blue', 'blue', .8); P('chalk', 'chalk', .9); P('rug', 'rug', .95); P('dials', 'dials', .45); P('great', 'great', .45); P('door', 'door', .42); M['rain'] = picture('chrrain', f'{G}/chr_rain.jpg', .3, 0, .85); M['frame'] = M['wood']; M['dark'] = M['black']; M['brass'] = M['gold']; M['tin'] = M['plaster']; M['trunk'] = M['leather']; M['hide'] = M['rope']; return M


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
    lathe('tn', [(DR, x - .35), (DR, x - .190)], (0, 0, DZ), M['copper'], seg=72, rot=(0, 90, 0)); slab(x - .35, x, -DR, DR, 0, M['floor']); box('sill', (.160, 2 * b + .02, .010), (x - .120, 0, .0012), M['gold'], bevel=.002, grain=False); box('slit', (.126, 2 * b + .03, .0115), (x - .120, 0, .0012), M['black'], bevel=0, grain=False)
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
