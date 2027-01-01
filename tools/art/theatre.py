"""Set pieces for the Magician's Theatre: velvet, star cabinets, capes and hatboxes, scenery seen from behind, and a whole gold auditorium."""
from sleuth import *
from sleuth import _finish
from airship import trunk
import sleuth, theatart; theatart.make()
W3 = 2.8; WS = 3.2; PIT = -1.35      # half the width of the first two rooms, and of the stage; how far down the seats are


def mats():
    M = sleuth.mats(); P = lambda k, n, r=.8, t=0: M.update({k: picture('thea' + k, f'{G}/thea_{n}.jpg', r)}) or M[k].__setitem__('tile', t)
    M.update(wood=tex('fine_grained_wood', 1.3, tint=(.34, .150, .085), key='theawood', nor=.45), oak=tex('fine_grained_wood', 1.2, tint=(.50, .285, .145), key='theaoak', nor=.4), floor=tex('old_wooden_floor_02', 2.3, tint=(.50, .330, .215), key='theafloor', nor=.5), boards=tex('dark_planks', 1.8, tint=(.40, .300, .225), key='theaboards', nor=.6), stage=tex('old_wooden_floor_02', 2.1, tint=(.62, .415, .250), key='theastage', nor=.45), brick=tex('brick_wall_04', 1.35, tint=(.56, .330, .270), key='theabrick', nor=.9), timber=tex('weathered_planks', 1.5, tint=(.62, .47, .31), key='theatimber', nor=.6), canvas=tex('hessian_230', .5, tint=(.74, .66, .52), key='theacanvas', nor=.4),
        velvet=tex('velour_velvet', .7, tint=(.52, .045, .070), key='theavelvet', nor=.6), seat=tex('velour_velvet', .5, tint=(.46, .050, .070), key='theaseat', nor=.3), plaster=flat('theaplaster', (.80, .72, .58), .8), gold=flat('theagold', (.90, .63, .25), .28, 1.0), gilt=flat('theagilt', (.84, .58, .22), .42, .65), silver=flat('theasilver', (.86, .87, .90), .14, 1.0), mirror=flat('theamirror', (.90, .92, .94), .035, 1.0), white=flat('theawhite', (.92, .90, .86), .7), felt=flat('theafelt', (.030, .025, .030), .75), rope=flat('thearope', (.66, .53, .35), .9), trunk=flat('theatrunk', (.155, .060, .045), .5), hide=flat('theahide', (.40, .215, .105), .6), sand=flat('theasand', (.46, .38, .26), .95), baize=flat('theabaize', (.045, .205, .130), .95), navy=flat('theanavy', (.035, .045, .145), .6), plum=flat('theaplum', (.25, .050, .165), .6), teal=flat('theateal', (.035, .215, .215), .5), rose=flat('thearose', (.80, .060, .110), .55), pink=flat('theapink', (.92, .55, .58), .6), black=flat('theablack', (.020, .018, .022), .4), iron=flat('theairon', (.070, .068, .074), .5, .8), cream=flat('theacream', (.88, .80, .64), .55),
        glow=flat('theaglow', (1, .86, .60), .5, 0, (1, .70, .36), 4.0), milk=flat('theamilk', (1, .90, .74), .4, 0, (1, .74, .42), 2.2))
    P('posters', 'posters'); P('cards', 'cards', .55); P('paper', 'paper', .85, .62); P('stars', 'stars', .7, .80); P('scene', 'scene', .9); P('front', 'front', .55); P('dome', 'dome', .8); P('rug', 'rug', .95); P('notes', 'notes', .8); M['frame'] = M['wood']; M['dark'] = M['black']; M['brass'] = M['gold']; M['tin'] = M['plaster']; M['paper3'] = M['paper2']; return M


CARD = lambda k: ((k % 4) / 4 + .0008, .5 - .5 * (k // 4) + .001, (k % 4) / 4 + .2492, 1 - .5 * (k // 4) - .001)
BILL = lambda k: ((k % 2) / 2 + .001, .5 - .5 * (k // 2) + .001, (k % 2) / 2 + .499, 1 - .5 * (k // 2) - .001)
def playbill(axis, pos, a, z, k, M, face, w=.80): return framed(axis, pos, a, z, w, w * 1.375, 'posters', M, face, uv=BILL(k))


def fall(axis, pos, a0, a1, z0, z1, M, mat='velvet', amp=.045, every=.17, flare=.25, rows=6, seed=0, kind='static', name='fall', dy=None, face=1):
    """Velvet hanging in deep folds. amp is how far the folds come forward; flare makes them fuller at the hem. face says which side you look at it from: the other side bakes black."""
    n = max(8, int((a1 - a0) / every * 8)); v, f = [], []
    for j in range(rows + 1):
        t = j / rows; z = z0 + (z1 - z0) * t; k = amp * (1 + flare * (1 - t))
        for i in range(n + 1): a = a0 + (a1 - a0) * i / n; q = (a - a0) / every * 2 * math.pi; d = k * (math.sin(q + .5 * math.sin(a * 2.1 + seed)) + .25 * math.sin(2 * q + 1)); v.append((pos + d, a, z) if axis == 'x' else (a, pos + d, z))
    for j in range(rows):
        for i in range(n): p = j * (n + 1) + i; f.append((p, p + 1, p + n + 2, p + n + 1))
    if dy is not None: v = [(x, y + dy(y, (z - z0) / (z1 - z0)), z) for x, y, z in v]
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], [q[::-1] for q in f] if (face > 0) != (axis == 'x') else f); o = obj(name, me); _finish(o, M[mat], kind, 0, 'box', 80); return o


def swag(p, q, drop, M, mat='velvet', w=.34, fringe=True, n=22, face=(-1, 0)):
    """A scallop of cloth hung between two points, with gold fringe along the bottom. face is which way it bulges, on the ground plan."""
    p, q = Vector(p), Vector(q); F = Vector((*face, 0)); v, f = [], []; m = 6
    for j in range(m + 1):
        t = j / m
        for i in range(n + 1): u = i / n; b = 4 * u * (1 - u); c = p.lerp(q, u); v.append(tuple(c + F * (.020 + .085 * b * math.sin(math.pi * (.15 + .75 * t)) + .016 * b * math.sin(t * 19)) + Vector((0, 0, -(w * .18 * (1 - b) + drop * b) * t - .05 * b * 0))))
    for j in range(m):
        for i in range(n): a = j * (n + 1) + i; f.append((a, a + 1, a + n + 2, a + n + 1))
    o = mesh('swag', v, f, M[mat], smooth=80); o.data.flip_normals() if sum((p_.normal.dot(F) * p_.area for p_ in o.data.polygons)) < 0 else None; E = v[m * (n + 1):]
    if fringe: mesh('fringe', [tuple(Vector(a) + F * .004) for a in E] + [tuple(Vector(a) + F * .006 - Vector((0, 0, .050))) for a in E], [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], M['gilt']); fr = bpy.context.scene.objects[-1]; fr.data.flip_normals() if sum(p_.normal.dot(F) for p_ in fr.data.polygons) < 0 else None


def starcab(x, y, rot, M, h=1.98, w=.90, d=.78, cloth_='stars', open_=0):
    """A magician's cabinet: star cloth in gold frames, a little tented roof, and castors so nothing could possibly be hidden underneath."""
    g = M['gold']; O = []; A = O.append; z0 = .13
    for s in (-1, 1):
        for q in (-1, 1): A(box('ca', (.055, .055, h), (s * (w / 2 - .0275), q * (d / 2 - .0275), z0 + h / 2), g, bevel=.006, grain=False)); A(sphere('cw', .046, (s * (w / 2 - .06), q * (d / 2 - .06), .047), M['black'], seg=12)); A(cyl('cx', .016, .05, (s * (w / 2 - .06), q * (d / 2 - .06), .110), M['iron'], seg=10))
        A(box('cp', (.020, d - .11, h - .11), (s * (w / 2 - .028), 0, z0 + h / 2), M[cloth_], bevel=0, grain=False))
        for z in (z0 + .0275, z0 + h - .0275): A(box('cr', (.050, d - .11, .055), (s * (w / 2 - .0275), 0, z), g, bevel=.005, grain=False))
    for q in (-1, 1):
        for z in (z0 + .0275, z0 + h - .0275): A(box('cr', (w - .11, .050, .055), (0, q * (d / 2 - .0275), z), g, bevel=.005, grain=False))
        if q > 0 or not open_: A(box('cq', (w - .11, .020, h - .11), (0, q * (d / 2 - .028), z0 + h / 2), M[cloth_], bevel=0, grain=False))
    if not open_:
        A(box('cm', (.040, .034, h - .11), (0, -d / 2 + .020, z0 + h / 2), g, bevel=.005, grain=False)); [A(sphere('ck', .022, (s * .055, -d / 2 - .010, z0 + h * .5), g, seg=14)) for s in (-1, 1)]
        for s in (-1, 1): A(extrude('cs', [((.115 if i % 2 == 0 else .048) * math.cos(math.pi / 2 + math.pi * i / 5), (.115 if i % 2 == 0 else .048) * math.sin(math.pi / 2 + math.pi * i / 5)) for i in range(10)], .012, (s * .205, -d / 2 + .0120, z0 + h * .70), g, rot=(90, 0, 0), bevel=.002))
    A(box('cb', (w + .03, d + .03, .045), (0, 0, z0 - .0225 + .002), g, bevel=.008, grain=False)); t = z0 + h; A(box('ct', (w + .10, d + .10, .050), (0, 0, t + .025), g, bevel=.012, grain=False)); a, b = (w + .04) / 2, (d + .04) / 2; A(mesh('cv', [(-a, -b, t + .049), (a, -b, t + .049), (a, b, t + .049), (-a, b, t + .049), (-.05, -.05, t + .26), (.05, -.05, t + .26), (.05, .05, t + .26), (-.05, .05, t + .26)], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], M['velvet'])); A(sphere('cz', .055, (0, 0, t + .30), g, seg=18)); return place('starcab', O, x, y, 0, rot)


def cape(x, y, z, M, col='velvet', lining='gold', L=1.22, rot=0, seed=0, wide=.24):
    """A cloak on a hanger, hanging from a rail at height z that runs along x."""
    q = random.Random(seed); n, m = 44, 9; v, f = [], []; k0 = q.uniform(0, 6)
    for j in range(m + 1):
        t = j / m; a, b = wide * (.74 + .26 * min(1, t * 3.2)) * (1 + .16 * t), (.050 + .085 * min(1, t * 2.4)) * (1 + .35 * t); r = .020 + .030 * t
        for i in range(n): th = 2 * math.pi * i / n; w = 1 + (r / .12) * math.sin(th * 9 + k0 + .6 * t) * min(1, t * 2); v.append((b * w * math.cos(th), a * w * math.sin(th), -.10 - (.055 * (abs(math.sin(th)) ** 3) * (1 - t)) - (L - .10) * t))
    for j in range(m):
        for i in range(n): a, b = j * n + i, j * n + (i + 1) % n; f.append((a, a + n, b + n, b))
    f.append(tuple(range(n))[::-1]); f.append(tuple(range(m * n, m * n + n)))
    O = [mesh('kb', v, f, M[col], smooth=80), cyl('kn', .0055, .075, (0, 0, -.062), M['iron'], seg=8), lathe('kc', [(.062, -.115), (.082, -.085), (.088, -.050), (.078, -.046), (.055, -.080), (.050, -.105)], (0, 0, 0), M[lining], seg=26, smooth=80), sphere('kd', .017, (.100, 0, -.128), M['gold'], seg=12)]; O.append(tube('kh', [(0, 0, -.030), (0, 0, .004), (0, .018, .020), (0, .030, .004)], .0038, M['iron'], seg=2)); return place('cape', O, x, y, z, rot + 90)


def hatbox(x, y, z, r, h, k, M, rot=0, band='gold'):
    O = [cyl('hb', r, h, (0, 0, h / 2), M[k], seg=36), cyl('hl', r + .008, .055, (0, 0, h + .004), M[k], seg=36, bevel=.004), cyl('hr', r + .0095, .016, (0, 0, h - .004), M[band], seg=36), box('hs', (2 * r + .022, .030, .0015), (0, 0, h + .0325), M[band], bevel=0, grain=False)]
    for s in (-1, 1): O.append(box('hv', (.0015, .030, h + .02), (s * (r + .0088), 0, h / 2 + .01), M[band], bevel=0, grain=False)); O.append(tube('ho', [(0, 0, h + .034), (s * .045, .018, h + .066), (s * .085, 0, h + .060), (s * .050, -.018, h + .040), (0, 0, h + .034)], .0065, M[band], seg=3))
    return place('hatbox', O, x, y, z, rot)


def dove(x, y, z, rot, M, s=1.0, name=None, kind='static'):
    w = M['white']; O = [sphere('db', .058, (0, 0, .062), w, seg=18, scale=(.82, 1.42, .92)), sphere('dh', .034, (0, -.072, .122), w, seg=16), sphere('dn', .036, (0, -.052, .092), w, seg=14, scale=(.9, 1, 1.3)), lathe('dk', [(0, 0), (.009, .002), (0, .024)], (0, -.102, .120), M['gilt'], seg=8, rot=(96, 0, 0))]
    for q in (-1, 1): O += [sphere('dw', .050, (q * .036, .018, .072), w, seg=14, scale=(.36, 1.45, .78)), sphere('de', .0052, (q * .0275, -.088, .130), M['black'], seg=8), cyl('dl', .004, .03, (q * .018, 0, .013), M['pink'], seg=6)]
    O.append(box('dt', (.060, .105, .012), (0, .118, .060), w, bevel=.005, rot=(-12, 0, 0), grain=False)); return place(name or 'dove', O, x, y, z, rot, s, kind)


def birdcage(x, y, z, M, r=.17, h=.34):
    """A brass cage with a dove in it, who's off duty."""
    O = [cyl('bb', r + .012, .020, (0, 0, .010), M['gold'], seg=32, bevel=.004), cyl('bp', .006, 2 * r * .8, (0, 0, .11), M['oak'], seg=8, rot=(0, 90, 0))]; n = 20
    for i in range(n): a = 2 * math.pi * i / n; c, s = math.cos(a), math.sin(a); O.append(tube('bw', [(r * c, r * s, .018), (r * c, r * s, h * .5), (r * c, r * s, h * .78), (r * .72 * c, r * .72 * s, h * 1.06), (0, 0, h * 1.16)], .0024, M['gold'], seg=1))
    for zz in (h * .30, h * .70): O.append(tube('br', [(r * math.cos(a), r * math.sin(a), zz) for a in np.linspace(0, 2 * math.pi, 25)[:-1]], .0032, M['gold'], seg=1, cyclic=True))
    O += [sphere('bk', .015, (0, 0, h * 1.17), M['gold'], seg=12), tube('bo', [(.030 * math.cos(t), 0, h * 1.17 + .038 + .028 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 13)[:-1]], .004, M['gold'], seg=1, cyclic=True)]; place('cage', O, x, y, z, 20); dove(x, y, z + .108, 30, M, .92)


def sandbag(x, y, z, M, s=1.0, rope=0):
    O = [lathe('sb', [(0, -.40), (.070, -.395), (.105, -.34), (.115, -.22), (.095, -.10), (.045, -.030), (.030, -.010), (.045, .020), (.030, .024), (0, .012)], (0, 0, 0), M['sand'], seg=20, smooth=80), cyl('sk', .036, .016, (0, 0, -.018), M['rope'], seg=14)]
    if rope: O.append(cyl('sr', .011, rope, (0, 0, rope / 2), M['rope'], seg=8))
    return place('sandbag', O, x, y, z, 0, s)


def pinrail(x0, x1, y, M, H, z=1.02, face=-1, n=7, seed=3):
    """The rail where all the ropes from above are tied off: pegs, coils and lines going up into the dark."""
    q = random.Random(seed); box('pr', (x1 - x0, .11, .10), ((x0 + x1) / 2, y, z), M['oak'], bevel=.012)
    for s in (x0 + .12, x1 - .12): box('pp', (.10, .10, z - .05), (s, y, (z - .05) / 2), M['oak'], bevel=.010)
    for i in range(n):
        x = x0 + (x1 - x0) * (i + .5) / n; lathe('pg', [(0, -.16), (.012, -.155), (.014, .05), (.020, .07), (.024, .12), (.018, .16), (0, .17)], (x, y, z + .05), M['wood'], seg=12); cyl('pl', .010, H - z - .10, (x, y + face * .020, z + .10 + (H - z - .10) / 2), M['rope'], seg=7)
        r0, d = q.uniform(.085, .115), q.uniform(.24, .36); [tube('pc', [(x + (r0 + .010 * k) * math.sin(t) + .008 * k, y + face * (.030 + .012 * k), z + .05 - (d + .02 * k) * .5 * (1 - math.cos(t))) for t in np.linspace(0, 2 * math.pi, 13)[:-1]], .0095, M['rope'], seg=1, cyclic=True) for k in range(3)]


def flatback(x, y, rot, w, h, M, lean=7, paint=None, words=None):
    """A piece of scenery. From behind it's only canvas on a wooden frame."""
    O = [box('fc', (w - .02, .008, h - .02), (0, .024, h / 2), M['canvas'], bevel=0, grain=False)]
    for s in (-1, 1): O.append(box('fs', (.075, .030, h), (s * (w / 2 - .0375), .0, h / 2), M['timber'], bevel=.003))
    for z in (.0375, h * .5, h - .0375): O.append(box('fs', (w - .15, .029, .075), (0, .0, z), M['timber'], bevel=.003))
    L = math.hypot(w - .15, h * .5) * .96; O.append(box('fb', (L, .026, .055), (0, -.002, h * .25), M['timber'], bevel=.003, rot=(0, -math.degrees(math.atan2(h * .5, w - .15)), 0)))
    for a, b in ((-1, 0), (1, 0), (-1, 1), (1, 1)): O.append(mesh('fg', [(a * (w / 2 - .005), -.0162, b * h + (1 - 2 * b) * .005), (a * (w / 2 - .24), -.0162, b * h + (1 - 2 * b) * .005), (a * (w / 2 - .005), -.0162, b * h + (1 - 2 * b) * .24)], [(0, 1, 2)[::1 if (a < 0) == (b == 0) else -1]], M['cream']))
    o = join('flatback', O, 'static', (0, 0, 0)); o.matrix_world = Matrix.Translation((x, y, 0)) @ Matrix.Rotation(rad(rot), 4, 'Z') @ Matrix.Rotation(rad(-lean), 4, 'X'); bpy.context.view_layer.update(); return o


def table(x, y, w, d, h, M, top='wood', baize=None, rot=0, leg=.032):
    """A plain table with turned legs. h is the top of it."""
    O = [box('tt', (w, d, .036), (0, 0, h - .018), M[top], bevel=.008), box('ta', (w - .12, d - .12, .075), (0, 0, h - .0735), M[top], bevel=.004, grain=False)]
    if baize: O.append(box('tb', (w - .07, d - .07, .004), (0, 0, h + .0008), M[baize], bevel=.001, grain=False))
    for a in (-1, 1):
        for b in (-1, 1): O.append(lathe('tl', [(0, 0), (leg * .8, 0), (leg, .03), (leg * .62, .07), (leg, .16), (leg * .74, .30), (leg * 1.1, h * .62), (leg * 1.1, h - .11), (0, h - .11)], (a * (w / 2 - .09), b * (d / 2 - .09), 0), M[top], seg=14))
    return place('table', O, x, y, 0, rot)


def roundtable(x, y, h, r, M, cloth='velvet'):
    """A little round table with a fringed cloth, the sort things appear on."""
    n = 60; v = [(0, 0, h)] + [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), h) for i in range(n)]; L = [(1.02, .012), (1.05, .10), (1.07, .24)]
    for k, d in L: v += [(r * (k + .030 * (d / .24) * math.sin(2 * math.pi * i / n * 10)) * math.cos(2 * math.pi * i / n), r * (k + .030 * (d / .24) * math.sin(2 * math.pi * i / n * 10)) * math.sin(2 * math.pi * i / n), h - d) for i in range(n)]
    f = [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)] + [(1 + j * n + i, 1 + (j + 1) * n + i, 1 + (j + 1) * n + (i + 1) % n, 1 + j * n + (i + 1) % n) for j in range(3) for i in range(n)]; E = v[1 + 3 * n:]; O = [mesh('rt', v, f, M[cloth], smooth=60), mesh('rf', [(a * 1.006, b * 1.006, c + .004) for a, b, c in E] + [(a * 1.012, b * 1.012, c - .045) for a, b, c in E], [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], M['gilt']), lathe('rl', [(0, 0), (r * .62, 0), (r * .60, .020), (.050, .050), (.030, .10), (.040, h * .4), (.024, h * .55), (.040, h - .20), (.040, h - .02), (0, h - .02)], (0, 0, 0), M['gold'], seg=24)]; return place('roundtable', O, x, y, 0)


def worklight(x, y, M, h=1.72, power=26):
    """The ghost light: one bulb in a cage on a pole, left burning so the stage is never quite dark."""
    lathe('wl', [(0, 0), (.20, 0), (.20, .020), (.06, .045), (.022, .07), (.016, .14), (.016, h), (.034, h + .005), (.034, h + .05), (0, h + .05)], (x, y, 0), M['iron'], seg=24); sphere('wb', .048, (x, y, h + .115), M['glow'], seg=18, scale=(1, 1, 1.2)).visible_shadow = False
    for i in range(6): a = math.pi * i / 3; tube('wc', [(x + .030 * math.cos(a), y + .030 * math.sin(a), h + .04), (x + .085 * math.cos(a), y + .085 * math.sin(a), h + .10), (x + .075 * math.cos(a), y + .075 * math.sin(a), h + .19), (x, y, h + .225)], .003, M['iron'], seg=1)
    tube('wr', [(x + .084 * math.cos(a), y + .084 * math.sin(a), h + .125) for a in np.linspace(0, 2 * math.pi, 13)[:-1]], .003, M['iron'], seg=1, cyclic=True); lamp('POINT', (x, y, h + .12), (1, .78, .50), power, .06)


# ---------------------------------------------------------------- the auditorium
ARC = (-28.0, 7.6)     # where the curve of the balconies is struck from, and how wide
def horse(off=0, n=54, x0=-21.2):
    """Once round a balcony, from the stage on one side to the stage on the other, as (x, y, outward x, outward y)."""
    cx, r = ARC; L = cx - x0; L = -L; R = r + off; P = []; S = L; total = 2 * S + math.pi * r
    for i in range(n + 1):
        s = total * i / n
        if s < S: P.append((x0 - s, R, 0, 1))
        elif s > S + math.pi * r: P.append((cx + (s - S - math.pi * r), -R, 0, -1))
        else: a = math.pi / 2 + (s - S) / r; P.append((cx + R * math.cos(a), R * math.sin(a), math.cos(a), math.sin(a)))
    return P


def ribbon(name, rings, mat, kind='static', smooth=None, flip=False, uv=None):
    """Skin between rows of points that all have the same number in them."""
    n = len(rings[0]); v = [p for r in rings for p in r]; f = [(j * n + i, (j + 1) * n + i, (j + 1) * n + i + 1, j * n + i + 1) for j in range(len(rings) - 1) for i in range(n - 1)]; f = [q[::-1] for q in f] if flip else f
    o = mesh(name, v, f, mat, kind, smooth)
    if uv: l = o.data.uv_layers.active.data; [setattr(l[i], 'uv', uv(*divmod(q.vertex_index, n))) for i, q in enumerate(o.data.loops)]
    return o


_SEAT = {}
def chairs(spots, M):
    """Hundreds of tip-up theatre seats from one little mesh. Each spot is (x, y, z, which way it looks in degrees)."""
    if 'm' not in _SEAT:
        g, v = M['gilt'], M['seat']; B = [(.245 * math.cos(t), .30 + .10 * math.sin(t)) for t in np.linspace(0, math.pi, 7)] + [(-.245, 0), (.245, 0)]; O = [extrude('q', B, .060, (0, .22, .44), v, rot=(90, 0, 0), bevel=0), extrude('q', [(a * 1.09, b * 1.05) for a, b in B], .030, (0, .262, .43), g, rot=(90, 0, 0), bevel=0), box('q', (.46, .40, .085), (0, .0, .43), v, bevel=0, grain=False)] + [box('q', (.045, .40, .30), (s * .275, .03, .47), g, bevel=0, grain=False) for s in (-1, 1)] + [box('q', (.045, .30, .32), (s * .275, .05, .16), M['iron'], bevel=0, grain=False) for s in (-1, 1)]
        o = join('seat', O, 'static', (0, 0, 0)); _SEAT['m'] = o.data.copy(); bpy.data.objects.remove(o)
    for x, y, z, r in spots: o = bpy.data.objects.new('seat', _SEAT['m'].copy()); bpy.context.scene.collection.objects.link(o); o['kind'] = 'static'; o.location = (x, y, z); o.rotation_euler = (0, 0, rad(r))


def auditorium(M, TIER=((1.55, 1.0), (4.15, .92), (6.55, .84)), top=9.7):
    """Everything past the footlights: the pit, the stalls, three gold balconies, boxes, and a painted ceiling with a chandelier."""
    cx, r = ARC; n = 54; xb = cx - r - 3.2; g, v, cr = M['gilt'], M['velvet'], M['cream']; front = M['front']; arc = [0]
    P0 = horse(0, n); L = 0
    for a, b in zip(P0, P0[1:]): L += math.hypot(b[0] - a[0], b[1] - a[1]); arc.append(L)
    rep = round(L / 1.9)
    # the floor of the stalls goes gently up to the back
    fz = lambda x: PIT + max(0, (-22.5 - x)) * .060; slab_ = [(-19.0, fz(-19)), (-22.5, fz(-22.5)), (-29, fz(-29)), (xb, fz(xb))]; w = r + 3.2; mesh('af', [(x, s * w, z) for x, z in slab_ for s in (-1, 1)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(3)], M['plum'])
    spots = []
    for k in range(13):
        R = 9.4 + k * .98; c = -12.6
        for i in range(-14, 15):
            a = i * .60 / R
            if abs(i) < 1 or abs(R * math.sin(a)) > 6.6 or (c - R * math.cos(a)) < -34.4: continue
            x, y = c - R * math.cos(a), R * math.sin(a); spots.append((x, y, fz(x), 90 - math.degrees(a) * 1.0))
    # the rail round the orchestra, and what the orchestra left behind
    Rl = lambda R, z: [(-12.6 - R * math.cos(a), R * math.sin(a), z) for a in np.linspace(-.88, .88, 31)]; ribbon('ar', [Rl(8.55, PIT), Rl(8.55, PIT + .84)], M['wood'], flip=True); ribbon('ar', [Rl(8.62, PIT + .84), Rl(8.62, PIT)], M['wood'], flip=True); ribbon('ap', [Rl(8.48, PIT + .83), Rl(8.48, PIT + .90), Rl(8.69, PIT + .90), Rl(8.69, PIT + .83)], v, flip=True)
    for x, y, q in ((-20.3, -2.2, 20), (-20.5, -1.0, 8), (-20.55, .5, 0), (-20.4, 1.8, -14), (-20.0, 3.0, -24)): lathe('ms', [(0, 0), (.16, 0), (.15, .014), (.016, .03), (.014, .86), (0, .86)], (x, y, PIT), M['iron'], seg=12); box('mt', (.46, .018, .32), (x, y, PIT + 1.0), M['wood'], bevel=.004, rot=(-24, 0, 90 + q), grain=False); box('mp', (.37, .004, .26), (x + .014, y, PIT + 1.016), M['cream'], bevel=0, rot=(-24, 0, 90 + q), grain=False); plane('mn', .356, .2447, (x + .014 + .0040 * .9135 * math.cos(rad(q)), y + .0040 * .9135 * math.sin(rad(q)), PIT + 1.016 + .0040 * .4067), M['notes'], rot=(-24, 0, 90 + q))
    # outer walls and the ceiling
    Q = horse(3.2, n); ribbon('aw', [[(x, y, PIT - .3) for x, y, *_ in Q], [(x, y, top) for x, y, *_ in Q]], M['paper3'], uv=lambda j, i: (arc[i] / 1.4, (PIT - .3 if j == 0 else top) / 1.4))
    N = 64; ro = 9.1; ring_ = [(cx + 1.0 + ro * math.cos(2 * math.pi * i / N), ro * math.sin(2 * math.pi * i / N), top + .55) for i in range(N)]; o = mesh('ad', ring_, [tuple(range(N))[::-1]], M['dome']); l = o.data.uv_layers.active.data; [setattr(l[i], 'uv', (.5 + .5 * (o.data.vertices[q.vertex_index].co.x - cx - 1.0) / ro, .5 + .5 * o.data.vertices[q.vertex_index].co.y / ro)) for i, q in enumerate(o.data.loops)]
    C = lambda R, z: [(cx + 1.0 + R * math.cos(2 * math.pi * i / N), R * math.sin(2 * math.pi * i / N), z) for i in range(N + 1)]; ribbon('ac', [C(ro, top + .55), C(ro + .05, top + .30), C(ro + .32, top + .10), C(ro + .36, top - .02)], g, smooth=50, flip=True)
    X0, X1, Y = xb - .5, -11.8, w + .2; outer = [(X0, -Y), (X1, -Y), (X1, Y), (X0, Y)]; hole = [(p[0], p[1]) for p in C(ro + .30, 0)[:-1]]; extrude('at', outer, .04, (0, 0, top + .02), cr, rot=(0, 0, 0), holes=[hole], bevel=0)
    # the balconies
    for t, (z, h) in enumerate(TIER):
        b = horse(0, n); O = lambda off, zz: [(x + nx * off, y + ny * off, zz) for x, y, nx, ny in b]; ribbon('bf', [O(0, z), O(-.055, z + h * .42), O(0, z + h)], front, smooth=70, uv=lambda j, i: (arc[i] / L * rep, j / 2)); ribbon('bp', [O(-.055, z + h - .005), O(-.060, z + h + .055), O(.075, z + h + .075), O(.13, z + h + .050), O(.13, z + h - .005)], v, smooth=60); ribbon('bi', [O(.10, z + h), O(.10, z - .02)], M['wood'])
        ribbon('bm', [O(.10, z - .10), O(-.085, z - .09), O(-.10, z - .03), O(-.035, z + .012), O(.02, z + .012)], g, smooth=60); rise = .78; ribbon('bt', [O(.08, z + .0), O(1.0, z + .02), O(1.02, z + .32), O(1.95, z + .34), O(1.97, z + .64), O(3.2, z + .66)], M['plum']); ribbon('bu', [O(3.2, z - .02), O(.06, z - .10)], cr)
        for row, off in enumerate((.56, 1.52) if t < 2 else (.56,)):
            m = int((L + row * 2.0) / .66); H = horse(off, m)
            for i, (x, y, nx, ny) in enumerate(H[:-1]):
                if i % 11 == 5: continue
                spots.append((x, y, z + .02 + .32 * row, math.degrees(math.atan2(ny, nx)) - 90))
        H = horse(.34, 18)
        for i, (x, y, nx, ny) in enumerate(H): z0 = (PIT + .2 if t == 0 else TIER[t - 1][0] + .0); lathe('bc', [(.075, z0), (.075, z0 + .10), (.050, z0 + .14), (.040, z - .42), (.050, z - .38), (.050, z - .34), (.085, z - .20), (.10, z - .09)], (x + nx * .0, y + ny * .0, 0), g, seg=10) if i % 2 == 0 or t == 0 else None
        for i, (x, y, nx, ny) in enumerate(horse(-.13, 18)):
            if i % 2: sphere('bl', .072, (x, y, z + h * .30), M['milk'], seg=10).visible_shadow = False; lathe('bk', [(0, -.085), (.030, -.08), (.045, -.05), (.040, -.045), (0, -.045)], (x, y, z + h * .30), g, seg=10); lamp('POINT', (x - nx * .10, y - ny * .10, z + h * .30), (1, .70, .38), 5, .08)
    chairs(spots, M); print('seats', len(spots), flush=True); chandelier(cx + 1.0, 0, top + .5, M)


def chandelier(x, y, z, M, drop=2.1):
    g = M['gold']; cyl('hc', .025, drop, (x, y, z - drop / 2), g, seg=10); c = z - drop
    for R, zz, n in ((1.15, 0, 20), (.78, .42, 14), (.42, .80, 8)):
        tube('hr', [(x + R * math.cos(t), y + R * math.sin(t), c + zz) for t in np.linspace(0, 2 * math.pi, 41)[:-1]], .032, g, seg=2, cyclic=True)
        for i in range(n): a = 2 * math.pi * i / n; px, py = x + R * math.cos(a), y + R * math.sin(a); cyl('hp', .016, .13, (px, py, c + zz + .08), M['cream'], seg=8); sphere('hb', .034, (px, py, c + zz + .175), M['glow'], seg=8, scale=(1, 1, 1.5)).visible_shadow = False; lathe('hd', [(0, -.20), (.020, -.16), (.006, -.10), (.013, -.06), (0, -.03)], (px, py, c + zz), M['milk'], seg=6)
        for i in range(6): a = math.pi * i / 3; tube('hs', [(x + R * math.cos(a), y + R * math.sin(a), c + zz), (x + R * .5 * math.cos(a), y + R * .5 * math.sin(a), c + zz - .10), (x, y, c + zz + .12)], .014, g, seg=1)
    sphere('he', .16, (x, y, c - .12), g, seg=16); lathe('hf', [(0, -.50), (.030, -.44), (.010, -.36), (.045, -.28), (0, -.22)], (x, y, c), M['milk'], seg=10)


def stagebox(x, y, z, rot, M, r=.95, h=.84):
    """A private box: half a drum of gilt front, red curtains, two chairs, and nobody in it."""
    def f():
        g, v = M['gilt'], M['velvet']; A = np.linspace(-90, 90, 17); R = lambda q, zz: [(q * math.sin(rad(a)), -q * .72 * math.cos(rad(a)), zz) for a in A]; ribbon('xf', [R(r, 0), R(r * 1.05, h * .42), R(r, h)], M['front'], smooth=70, flip=True, uv=lambda j, i: (i / 16 * 1.5, j / 2)); ribbon('xp', [R(r + .05, h - .005), R(r + .06, h + .06), R(r - .09, h + .07), R(r - .12, h - .005)], v, smooth=60, flip=True); ribbon('xi', [R(r - .08, h), R(r - .08, 0)], M['wood'], flip=True); ribbon('xm', [R(.0, -.52), R(r * .55, -.30), R(r + .05, -.09), R(r + .08, -.03), R(r + .01, .012)], g, smooth=60, flip=True); mesh('xb', R(r, .02), [tuple(range(17))], M['plum'])
        box('xw', (2 * r + .1, .02, 2.25), (0, .36, 1.125), M['plum'], bevel=0, grain=False); [wall('x', q * (r - .02), 0, .36, 0, 2.25, M['plum'], face=-q) for q in (-1, 1)]; [fall('y', -.02, q * (r - .17) - .17, q * (r - .17) + .17, .06, 2.02, M, amp=.022, every=.085, seed=q, rows=3) for q in (-1, 1)]; swag((-r + .02, -.05, 2.10), (r - .02, -.05, 2.10), .34, M, face=(0, -1)); box('xh', (2 * r + .16, .12, .12), (0, -.02, 2.19), g, bevel=.02, grain=False); [box('xc', (.10, .09, 2.2), (q * (r + .03), -.01, 1.1), g, bevel=.012, grain=False) for q in (-1, 1)]; [chairs([(q * .36, -.02, .03, 0)], M) for q in (-1, 1)] if 0 else None
    turned(f, x, y, rot, z)
