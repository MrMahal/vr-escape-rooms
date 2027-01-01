"""Set pieces for the Pirate Galleon: a leaning hull with ribs, deck beams and knees, gunports, gratings, lanterns, rope, chests."""
from castle import *; from castle import mesh; from lib import _finish
from jungle import piece
from palace import backdrop
import shipart; shipart.make(); G = f'{ASSETS}/gen'


_lamp = lamp
def lamp(kind, at, color, power, *a, **q): return _lamp(kind, at, color, power * 1.45, *a, **q)     # everything a bit brighter than it was first drawn


def mats():
    """Finishes shared by the three decks."""
    M = dict(hull=tex('weathered_brown_planks', 1.75, tint=(.35, .245, .165), key='shiphull', nor=1.0), deck=tex('raw_plank_wall', 1.85, tint=(.43, .29, .18), key='shipdeck', nor=.9), over=tex('wooden_planks', 1.7, tint=(.27, .17, .105), key='shipover', nor=.9), up=tex('weathered_planks', 1.6, tint=(.135, .225, .225), key='shipbulk', nor=1.0), redh=tex('weathered_brown_planks', 1.75, tint=(.36, .085, .055), key='shipredhull', nor=1.0), redb=tex('weathered_planks', 1.6, tint=(.34, .085, .055), key='shipredbulk', nor=1.0),
        beam=tex('rough_wood', 1.3, tint=(.30, .185, .11), key='shipbeam', nor=.8), dark=tex('old_wood_floor', 1.2, tint=(.15, .092, .06), key='shipdark', nor=.7), pale=tex('wooden_planks', 1.15, tint=(.50, .36, .225), key='shippale', nor=.8), spar=tex('rough_wood', .9, tint=(.47, .33, .205), key='shipspar', nor=.6), rope=tex('medieval_wood', .16, tint=(.55, .43, .27), key='shiprope', nor=1.0), sack=tex('hessian_230', .42, tint=(.50, .41, .29), key='shipsack', nor=.8),
        iron=flat('iron', (.055, .055, .062), .48, .85), brass=flat('brass', (.76, .45, .13), .21, 1.0), red=flat('shipred', (.40, .055, .035), .55), glass=flat('lampglow', (1, .80, .48), .2, 0, (1, .62, .26), 3.2), black=flat('darkhole', (.008, .009, .012), 1), wax=flat('wax', (.78, .70, .54), .55), cream=flat('cream', (.72, .62, .44), .6), teal=flat('shipteal', (.03, .20, .21), .5))
    return M


def profile(W, H):
    """Half the ship's cross-section, from the deck up: out at the waterline, leaning in at the top."""
    return [(W - .12, 0), (W, .48), (W, 1.60), (W - .10, 2.12), (W - .27, H)]


def strip(s, p, q, x0, x1, mat, holes=()):
    """One flat run of hull planking on side s, from section point p up to q. Holes are x0,x1,z0,z1."""
    L = math.hypot(q[0] - p[0], q[1] - p[1]); T = lambda z: (z - p[1]) / (q[1] - p[1]) * L; xs = sorted({x0, x1, *[h[0] for h in holes], *[h[1] for h in holes]}); ts = sorted({0, L, *[T(h[2]) for h in holes], *[T(h[3]) for h in holes]}); v = []; f = []; idx = {}
    def at(x, t):
        k = (round(x, 5), round(t, 5))
        if k not in idx: idx[k] = len(v); v.append((x, s * (p[0] + (q[0] - p[0]) * t / L), p[1] + (q[1] - p[1]) * t / L))
        return idx[k]
    for a, b in zip(xs, xs[1:]):
        for c, e in zip(ts, ts[1:]):
            if any(h[0] < (a + b) / 2 < h[1] and T(h[2]) < (c + e) / 2 < T(h[3]) for h in holes): continue
            f.append((at(a, c), at(b, c), at(b, e), at(a, e)))
    o = mesh('hull', v, f, mat)
    if o.data.polygons[0].normal.y * s > 0: o.data.flip_normals()
    return o


def side(s, x0, x1, W, H, mat, ports=(), low=None):
    """One side of the hull. `low` paints everything up to the gunport heads another colour."""
    P = profile(W, H)
    for i, (p, q) in enumerate(zip(P, P[1:])): strip(s, p, q, x0, x1, low if low and i < 2 else mat, ports if i == 1 else ())


def rib(x, s, W, H, mat, w=.17, d=.12):
    """An oak frame standing against the hull."""
    P = profile(W, H); v = []; f = []
    for y, z in P: v += [(x - w / 2, s * (y - d), z), (x + w / 2, s * (y - d), z), (x + w / 2, s * (y + .02), z), (x - w / 2, s * (y + .02), z)]
    for i in range(len(P) - 1): a, b = i * 4, i * 4 + 4; f += [(a, a + 1, b + 1, b), (a + 1, a + 2, b + 2, b + 1), (a + 3, a, b, b + 3)]
    if s > 0: f = [tuple(reversed(q)) for q in f]
    o = mesh('rib', v, f, mat); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.bevel(bm, geom=[e for e in bm.edges if len(e.link_faces) == 2 and abs(e.verts[0].co.x - e.verts[1].co.x) < 1e-4 and abs(e.verts[0].co.y) < W - d + .01], offset=.014, segments=1, affect='EDGES'); bm.to_mesh(o.data); bm.free()
    if sum(p.normal.y * p.area for p in o.data.polygons) * s > 0: o.data.flip_normals()      # they face into the ship
    box_uv(o); return o


def beam(x, W, H, mat, w=.22, d=.20): box('beam', (w, 2 * (W - .24), d), (x, 0, H - d / 2), mat, bevel=.018, grain=False)


def knee(x, s, W, H, mat, d=.20, t=.13, L=.62, Z=.62):
    """The curved bracket between a beam and a rib."""
    P = profile(W, H); n = 9; top = H - d + .01
    def wall(z):
        for (y0, z0), (y1, z1) in zip(P, P[1:]):
            if z0 <= z <= z1: return y0 + (y1 - y0) * (z - z0) / (z1 - z0) - .05
        return P[-1][0]
    o = [(wall(top) + .02, top), (wall(top) - L, top), (wall(top) - L, top - .07)] + [(wall(top) - .13 - (L - .13) * math.cos(a) ** 1.0 * 1.0 if False else wall(top) - .13 - (L - .19) * (1 - math.sin(a)), top - .07 - (Z - .12) * (1 - math.cos(a))) for a in [math.pi / 2 * k / n for k in range(n + 1)]] + [(wall(top - Z) - .10, top - Z), (wall(top - Z) + .02, top - Z)]
    return extrude('knee', [(s * y, z) for y, z in o], t, (x, 0, 0), mat, rot=(90, 0, 90), bevel=.008)


def decked(x0, x1, W, H, M, ribs=(), hole=None, ports=((), ()), beams=None, knees=True, low=None, wallm=None):
    """Floor, hull both sides, planks overhead, ribs and beams. hole is a hatch in the deck above: x0,x1,y0,y1. ports is (north, south)."""
    slab(x0, x1, -W + .11, W - .11, 0, M['deck']); T = W - .26
    if hole:
        a, b, c, d = hole
        for q in ((x0, a, -T, T), (b, x1, -T, T), (a, b, -T, c), (a, b, d, T)): slab(*q, H, M['over'], up=False, name='ceil')
    else: slab(x0, x1, -T, T, H, M['over'], up=False, name='ceil')
    side(1, x0, x1, W, H, wallm or M['hull'], ports[0], low); side(-1, x0, x1, W, H, wallm or M['hull'], ports[1], low)
    for x in ribs:
        for s in (-1, 1): rib(x, s, W, H, M['beam'])
    for x in (beams if beams is not None else ribs):
        if hole and hole[0] - .11 < x < hole[1] + .11: 
            for s in (-1, 1): y0, y1 = (hole[3] if s > 0 else -W + .24), (W - .24 if s > 0 else hole[2]); box('beam', (.22, y1 - y0, .20), (x, (y0 + y1) / 2, H - .10), M['beam'], bevel=.018, grain=False)
        else: beam(x, W, H, M['beam'])
        if knees:
            for s in (-1, 1): knee(x, s, W, H, M['beam'])
    for s in (-1, 1):       # waterway along the deck, and a clamp under the beams
        box('ww', (x1 - x0, .13, .11), ((x0 + x1) / 2, s * (W - .155), .055), M['dark'], bevel=.02)


def bulkhead(x, W, H, face, mat, holes=(), eps=.0):
    """A wall across the ship, trimmed to the hull."""
    P = profile(W, H); xs = sorted({*[h[0] for h in holes], *[h[1] for h in holes]}); o = wall('x', x, -W, W, 0, H, mat, holes, face=face); return o


def grating(x0, x1, y0, y1, z, M, n=.135, depth=.20):
    """An open hatch with a lattice cover. You look up through it at the sky."""
    for a, b, c, d, f in ((x0, x1, y0, y0, 1), (x0, x1, y1, y1, -1)): wall('y', c, a, b, z, z + depth + .05, M['beam'], face=f)
    for q, f in ((x0, 1), (x1, -1)): wall('x', q, y0, y1, z, z + depth + .05, M['beam'], face=f)
    for q in (x0, x1): box('coam', (.10, y1 - y0 + .20, .07), (q + (-.05 if q == x0 else .05), (y0 + y1) / 2, z - .02), M['dark'], bevel=.012, grain=False)
    for q in (y0, y1): box('coam', (x1 - x0, .10, .07), ((x0 + x1) / 2, q + (-.05 if q == y0 else .05), z - .02), M['dark'], bevel=.012)
    k = round((x1 - x0) / n); [box('gr', (.042, y1 - y0, .05), (x0 + (x1 - x0) * i / k, (y0 + y1) / 2, z + depth - .03), M['dark'], bevel=.003, grain=False) for i in range(1, k)]
    k = round((y1 - y0) / n); [box('gr', (x1 - x0, .042, .04), ((x0 + x1) / 2, y0 + (y1 - y0) * i / k, z + depth + .005), M['dark'], bevel=.003) for i in range(1, k)]


def port(x, s, W, M, w=.80, z0=.74, z1=1.42, lid=True):
    """An open gunport with its lid propped up outside."""
    y = s * W; o = s * .24
    for q in (-1, 1): box('pj', (.07, .26, z1 - z0 + .14), (x + q * (w / 2 + .034), y + s * .085, (z0 + z1) / 2), M['red'], bevel=.010, grain=False)
    box('ph', (w + .14, .26, .07), (x, y + s * .085, z1 + .034), M['red'], bevel=.010); box('ps', (w + .18, .30, .07), (x, y + s * .075, z0 - .034), M['red'], bevel=.012)
    if lid: box('plid', (w, .06, z1 - z0), (x, y + s * .50, z1 + .20), M['red'], bevel=.008, rot=(s * 62, 0, 0), grain=False); [cyl('pr', .010, .62, (x + q * w * .36, y + s * .40, z1 + .33), M['rope'], seg=6, rot=(s * 62, 0, 0)) for q in (-1, 1)] if False else None


def tube(name, pts, r, mat, kind='static', seg=2, cyclic=False, order=3):
    """Rope along a smooth line."""
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = seg; cu.resolution_u = 4; s = cu.splines.new('NURBS'); s.points.add(len(pts) - 1); s.use_endpoint_u = not cyclic; s.use_cyclic_u = cyclic; s.order_u = order
    for p, q in zip(s.points, pts): p.co = (*q, 1)
    t = obj(name + '_c', cu); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(t); return _finish(obj(name, me), mat, kind, 0, 'box', 60)


def coil(at, r, M, turns=5, layers=2, t=.020, tail=None):
    """A rope coiled down on the deck."""
    P = []; n = 14
    for l in range(layers):
        for i in range(turns * n): a = 2 * math.pi * i / n; k = i / (turns * n); q = r * (1 - .62 * k) if l % 2 == 0 else r * (.38 + .62 * k); P.append((at[0] + q * math.cos(a), at[1] + q * math.sin(a), at[2] + t + l * t * 1.8))
    if tail: P += [(P[-1][0] + (tail[0] - P[-1][0]) * k, P[-1][1] + (tail[1] - P[-1][1]) * k, at[2] + t) for k in (.35, .7, 1)]
    return tube('coil', P, t, M['rope'], seg=1)


def hank(at, M, h=.42, w=.11, n=5, face=(0, 1), t=.013):
    """A hank of rope hung over a pin."""
    for i in range(n): a = (i - (n - 1) / 2) * .018; dx, dy = -face[1], face[0]; P = [(at[0] + dx * w * .5 * c + face[0] * (.02 + .012 * abs(i - 2)) + dx * a, at[1] + dy * w * .5 * c + face[1] * (.02 + .012 * abs(i - 2)) + dy * a, at[2] - h * k) for c, k in ((0, 0), (.8, .08), (1, .4), (.9, .85), (0, 1.0 + .03 * i), (-.9, .85), (-1, .4), (-.8, .08))]; tube('hank', P, t, M['rope'], seg=1, cyclic=True)


def lamp6(at, M, h=.34, hang=0, name=None):
    """A six-sided brass ship's lantern with a lit candle. `at` is its base; hang draws the hook and chain up to that height."""
    x, y, z = at; r = h * .27; pal = [math.pi / 3 * k for k in range(6)]
    lathe('lb', [(0, 0), (r * 1.12, 0), (r * 1.12, h * .05), (r * .92, h * .10), (0, h * .10)], at, M['brass'], seg=6, smooth=10); lathe('lt', [(r * 1.12, h * .66), (r * 1.16, h * .70), (r * .62, h * .86), (r * .34, h * .90), (r * .34, h * .96), (0, h)], at, M['brass'], seg=6, smooth=10); lathe('lg', [(r * .90, h * .10), (r * .90, h * .67)], at, M['glass'], seg=6, smooth=10)
    for a in pal: cyl('lp', h * .017, h * .60, (x + r * 1.0 * math.cos(a), y + r * 1.0 * math.sin(a), z + h * .38), M['brass'], seg=6)
    lathe('lr', [(h * .085 + h * .014 * math.cos(t), h * .014 * math.sin(t)) for t in [k * math.pi / 3 for k in range(7)]], (x, y, z + h * 1.06), M['brass'], seg=16, rot=(90, 0, 30))
    if hang: cyl('lc', .006, hang - z - h * 1.12, (x, y, (hang + z + h * 1.12) / 2), M['iron'], seg=6); lathe('lh', [(.0, 0), (.03, 0), (.02, -.02), (0, -.03)], (x, y, hang - .002), M['iron'], seg=10)


def cask(at, M, r=.30, h=.80, rot=(0, 0, 0)):
    """A small ship's cask. Stands on its end, or lies down if it's turned."""
    P = []; prof = [(0, .02), (r * .84, .02), (r * .84, 0), (r * .88, 0), (r * .965, h * .22), (r, h * .5), (r * .965, h * .78), (r * .88, h), (r * .84, h), (r * .84, h - .02), (0, h - .02)]; P.append(lathe('ck', prof, (0, 0, 0), M['spar'], seg=24))
    for t in (.07, .27, .73, .93): q = r * (.88 + .12 * math.sin(math.pi * t)); P.append(lathe('ckh', [(q - .004, h * t - .018), (q + .006, h * t - .018), (q + .006, h * t + .018), (q - .004, h * t + .018)], (0, 0, 0), M['iron'], seg=24))
    o = join('cask', P, 'static'); o.location = at; o.rotation_euler = [rad(v) for v in rot]; bpy.context.view_layer.update(); return o


def sack(at, M, h=.46, r=.22, seed=1, lie=False):
    """A tied sack, no two the same."""
    q = random.Random(seed); o = lathe('sack', [(0, 0), (r * .80, 0), (r * 1.0, h * .14), (r * 1.02, h * .42), (r * .78, h * .72), (r * .26, h * .86), (r * .20, h * .90), (r * .36, h * .99), (r * .30, h * 1.0), (0, h * .97)], (0, 0, 0), M['sack'], seg=20, smooth=80)
    for v in o.data.vertices: a = math.atan2(v.co.y, v.co.x); k = 1 + .07 * math.sin(3 * a + seed) + .05 * math.sin(5 * a + v.co.z * 14 + seed); v.co.x *= k; v.co.y *= k * (1 + .06 * q.uniform(-1, 1))
    t = tube('stie', [(r * .24 * math.cos(a), r * .24 * math.sin(a), h * .885) for a in [k * math.pi / 4 for k in range(8)]], .010, M['rope'], seg=1, cyclic=True); o = join('sack', [o, t], 'static'); o.location = at; o.rotation_euler = (rad(84) if lie else 0, 0, q.uniform(0, 6.28)); return o


def chest(name, at, rot, M, w=.92, d=.54, h=.36, lid=.24, open_rot=-70):
    """An iron-bound sea chest whose lid is its own piece. Faces +y before it's turned."""
    B = [box('cb', (w, d, h), (0, 0, h / 2 + .04), M['dark'], bevel=.012), box('cs', (w + .05, d + .05, .07), (0, 0, .035), M['beam'], bevel=.014)]; n = 12; arcp = [(-d / 2, 0)] + [(-d / 2 * math.cos(math.pi * k / n), lid * math.sin(math.pi * k / n) ** .8) for k in range(1, n)] + [(d / 2, 0)]
    L = [extrude('cl', arcp, w, (0, 0, h + .045), M['dark'], 'move', rot=(90, 0, 90), bevel=.006)]
    for q in (-.40, -.0, .40):
        B.append(box('cbd', (.055, d + .020, h + .01), (q * w, 0, h / 2 + .04), M['iron'], bevel=.004, grain=False)) if q else None; up = [((d / 2 + .009) * -math.cos(math.pi * k / n), (lid + .009) * math.sin(math.pi * k / n) ** .8) for k in range(n + 1)]; dn = [((d / 2 - .02) * -math.cos(math.pi * k / n), (lid - .02) * math.sin(math.pi * k / n) ** .8) for k in range(n, -1, -1)]; L.append(extrude('cld', up + dn, .055, (q * w, 0, h + .046), M['iron'], 'move', rot=(90, 0, 90)))
    for q in (-1, 1): B.append(lathe('chd', [(.055 + .009 * math.cos(t), .009 * math.sin(t)) for t in [k * math.pi / 3 for k in range(7)]], (q * (w / 2 + .008), 0, h * .62), M['iron'], seg=16, rot=(0, 90, 0))); B.append(box('ccn', (.05, .05, h + .004), (q * (w / 2 - .02), d / 2 - .02, h / 2 + .04), M['iron'], bevel=.004, grain=False))
    T = Matrix.Translation(at) @ Matrix.Rotation(rad(rot), 4, 'Z'); b = join(name + 'body', B, 'static'); l = join(name + 'lid', L, 'move'); set_origin(l, (0, -d / 2 + .01, h + .05)); b.matrix_world = T @ b.matrix_world; l.matrix_world = T @ l.matrix_world; l['open_rot'] = (-open_rot if False else open_rot, 0, 0); bpy.context.view_layer.update()
    p = lambda v: tuple(T @ Vector(v)); wall_ = [(0, h * .55 + .04, 'in')]; box('cin', (w - .06, d - .06, .01), (0, 0, 0), M['black'], bevel=0).matrix_world = T @ Matrix.Translation((0, 0, h + .036)); empty(name + '_front', p((0, d / 2 + .004, h * .62 + .04)), (0, 0, rot + 180)); empty(name + '_in', p((0, 0, h + .045)), (0, 0, rot + 180)); return b, l


def ladder(x, y0, y1, z1, M, lean=.5):
    """Steps up to the hatch you came down by."""
    n = 8
    for q in (y0, y1): o = box('ls', (.05, .045, math.hypot(z1, lean) + .02), (x - lean / 2, q, z1 / 2), M['beam'], bevel=.008, grain=False, rot=(0, math.degrees(math.atan2(lean, z1)), 0))
    for i in range(1, n + 1): t = i / (n + .6); box('lt', (.13, y1 - y0, .035), (x - lean + lean * t, (y0 + y1) / 2, z1 * t), M['pale'], bevel=.008)


def gun(name, at, rot, M, kind='static', r=.135, L=1.52, z=.82):
    """A ship's gun on its red carriage, pointing along +x before it's turned. `at` is on the deck under the trunnions. With kind 'dyn' the barrel is its own piece, turning about them."""
    a0 = -.52; prof = [(0, -.10), (.030, -.098), (.048, -.070), (.030, -.040), (.030, -.020), (r * .8, 0), (r * 1.04, .012), (r * 1.10, .03), (r * 1.10, .055), (r, .065), (r * .97, .33), (r * 1.03, .335), (r * 1.03, .365), (r * .92, .375), (r * .84, .78), (r * .90, .785), (r * .90, .81), (r * .80, .82), (r * .66, L - .16), (r * .72, L - .15), (r * .72, L - .13), (r * .68, L - .12), (r * .86, L - .03), (r * .86, L - .01), (r * .74, L), (.056, L), (.052, L - .02), (.052, L - .30), (0, L - .30)]
    B = [lathe('gb', prof, (a0, 0, 0), M['iron'], kind, seg=30, rot=(0, 90, 0)), cyl('gt', .042, .46, (0, 0, -.02), M['iron'], kind, 16, (90, 0, 0)), cyl('gv', .012, .012, (a0 + .13, 0, r + .002), M['brass'], kind, 10)]
    for q in (-1, 1): B.append(lathe('gd', [(.040 + .008 * math.cos(t), .008 * math.sin(t)) for t in [k * math.pi / 3 for k in range(7)]], (.02, q * .05, r * .95), M['iron'], kind, 14, (90, 0, 0)))
    C = []; side_ = [(-.66, .13), (.40, .13), (.40, z - .30), (.22, z - .02), (.05, z - .02), (.04, z - .06), (-.04, z - .06), (-.05, z - .02), (-.14, z - .02), (-.14, z - .14), (-.30, z - .14), (-.30, z - .26), (-.46, z - .26), (-.46, z - .38), (-.66, z - .38)]
    for q in (-1, 1):
        C.append(extrude('gc', side_, .075, (0, q * .20, 0), M['red'], rot=(90, 0, 0), bevel=.006)); C.append(box('gcap', (.13, .085, .044), (0, q * .20, z), M['iron'], bevel=.004))
        for x, w in ((.28, .145), (-.52, .125)): C.append(lathe('gw', [(0, -.04), (w * .30, -.045), (w * .30, -.036), (w - .02, -.036), (w, -.028), (w, .028), (w - .02, .036), (w * .30, .036), (w * .30, .052), (0, .055)], (x, q * .325, w), M['dark'], seg=22, rot=(-q * 90, 0, 0)))
    for x, w in ((.28, .145), (-.52, .125)): C.append(box('gax', (.10, .58, .10), (x, 0, w), M['beam'], bevel=.010, grain=False))
    C += [box('gbed', (.62, .34, .06), (-.26, 0, .33), M['red'], bevel=.008), box('gq', (.30, .16, .12), (-.40, 0, z - r - .115), M['dark'], bevel=.008, rot=(0, -7, 0)), box('gqs', (.40, .34, .06), (-.38, 0, z - r - .20), M['red'], bevel=.008), box('gtr', (.09, .34, .20), (.34, 0, z - .46), M['red'], bevel=.01, grain=False)]
    T = Matrix.Translation(at) @ Matrix.Rotation(rad(rot), 4, 'Z'); c = join(name + 'car', C, 'static'); b = join(name, B, kind); set_origin(b, (0, 0, 0)); c.matrix_world = T @ c.matrix_world; b.matrix_world = T @ Matrix.Translation((0, 0, z)); bpy.context.view_layer.update(); return b


def hammock(p, q, sag, M, w=.62, cloth=None, kind='static'):
    """A canvas hammock slung between two hooks."""
    p, q = Vector(p), Vector(q); d = (q - p); l = d.length; ax = d.normalized(); sd = Vector((-ax.y, ax.x, 0)); n, m = 18, 8; v = []; f = []; a, b = .16, .84
    for i in range(n + 1):
        t = i / n; s = math.sin(math.pi * t); c = p + d * (a + (b - a) * t) - Vector((0, 0, sag * (.35 + .65 * s ** .7))); wd = w * (.30 + .70 * s ** .55)
        for j in range(m + 1): u = j / m * 2 - 1; g = .20 * (1 - u * u) * (.35 + .65 * s); v.append(tuple(c + sd * wd / 2 * u - Vector((0, 0, g)) + Vector((0, 0, .07))))
    f = [(i * (m + 1) + j, i * (m + 1) + j + 1, (i + 1) * (m + 1) + j + 1, (i + 1) * (m + 1) + j) for i in range(n) for j in range(m)]; k = len(v); v2 = [(x, y, z - .012) for x, y, z in v]; f2 = [tuple(k + i for i in g) for g in f]; f = [g[::-1] for g in f]; o = mesh('hammock', v + v2, f + f2, cloth or M['sack'], kind, 70)
    for e, i in ((p, 0), (q, n)):
        for j in range(0, m + 1, 2): u = v[i * (m + 1) + j]; tube('hs', [tuple(e), tuple((e + Vector(u)) / 2 + Vector((0, 0, -.01))), u], .006, M['rope'], seg=1, order=2)
        lathe('hr', [(.028 + .006 * math.cos(t), .006 * math.sin(t)) for t in [k2 * math.pi / 3 for k2 in range(7)]], tuple(e), M['iron'], seg=12, rot=(90, 0, math.degrees(math.atan2(ax.y, ax.x))))
    return o


def boot(at, rot, M, h=.38):
    """One sea boot, standing up."""
    lea = flat('bootleather', (.075, .042, .026), .5); P = [lathe('bl', [(.045, .07), (.052, .12), (.062, h * .6), (.075, h * .9), (.080, h), (.070, h), (.060, h * .88), (.045, .16), (0, .14)], (0, 0, 0), lea, seg=18), sphere('bf', .058, (0, .075, .055), lea, seg=16, scale=(.92, 1.9, .95)), box('bs', (.098, .27, .018), (0, .055, .009), M['black'], bevel=.006), lathe('bc', [(.078, h * .74), (.092, h * .76), (.095, h * .98), (.080, h * 1.0)], (0, 0, 0), M['red'], seg=18)]
    o = join('boot', P, 'static'); o.location = at; o.rotation_euler = (0, 0, rad(rot)); return o


def lattice(name, x, y0, y1, z0, z1, M, nx=3, nz=4, frame=.05, d=.05, mat=None, kind='static', bar=.014):
    """A leaded window in a wall across the ship."""
    m = mat or M['cream']; w, h = y1 - y0, z1 - z0; P = [box('lf', (d, frame, h), (x, y0 + frame / 2, (z0 + z1) / 2), m, kind, bevel=.006, grain=False), box('lf', (d, frame, h), (x, y1 - frame / 2, (z0 + z1) / 2), m, kind, bevel=.006, grain=False), box('lf', (d, w - 2 * frame, frame), (x, (y0 + y1) / 2, z0 + frame / 2), m, kind, bevel=.006), box('lf', (d, w - 2 * frame, frame), (x, (y0 + y1) / 2, z1 - frame / 2), m, kind, bevel=.006)]
    for i in range(1, nx): P.append(box('lb', (bar * 1.2, bar, h - 2 * frame), (x, y0 + frame + (w - 2 * frame) * i / nx, (z0 + z1) / 2), m, kind, bevel=0, grain=False))
    for i in range(1, nz): P.append(box('lb', (bar, w - 2 * frame, bar), (x, (y0 + y1) / 2, z0 + frame + (h - 2 * frame) * i / nz), m, kind, bevel=0))
    return P


def baluster(x, y, z, h, m): lathe('bal', [(0, 0), (.036, 0), (.036, h * .06), (.018, h * .12), (.030, h * .30), (.038, h * .42), (.020, h * .68), (.016, h * .84), (.034, h * .92), (.034, h), (0, h)], (x, y, z), m, seg=12)


def shipwheel(name, at, rot, M, r=.50, kind='dyn'):
    """A ship's wheel facing +y before it's turned: eight spokes with handles, brass hub. One spoke is brass-capped so you can see which is up."""
    wd = M['spar']; P = [lathe('wr', [(r * .72, -.028), (r * .86, -.028), (r * .86, .028), (r * .72, .028), (r * .72, -.028)], (0, 0, 0), wd, kind, 40, (90, 0, 0)), lathe('wrb', [(r * .755, -.032), (r * .825, -.032), (r * .825, .032), (r * .755, .032), (r * .755, -.032)], (0, 0, 0), M['brass'], kind, 40, (90, 0, 0)), lathe('wh', [(0, -.05), (r * .20, -.045), (r * .22, -.03), (r * .22, .03), (r * .20, .045), (r * .10, .052), (0, .052)], (0, 0, 0), wd, kind, 28, (90, 0, 0)), lathe('whb', [(0, -.056), (r * .12, -.054), (r * .13, .054), (0, .058)], (0, 0, 0), M['brass'], kind, 24, (90, 0, 0))]
    for i in range(8):
        a = i * math.pi / 4; prof = [(.020, r * .16), (.014, r * .30), (.022, r * .46), (.014, r * .62), (.018, r * .72), (.020, r * .88), (.012, r * .93), (.021, r * 1.05), (.023, r * 1.14), (.016, r * 1.24), (0, r * 1.26)]; P.append(lathe('ws', prof, (0, 0, 0), M['brass'] if i == 0 else wd, kind, 12, (0, math.degrees(a), 0)))
    o = join(name, P, kind); set_origin(o, (0, 0, 0)); o.location = at; o.rotation_euler = (0, 0, rad(rot)); return o


def coins(at, w, d, h, M, seed=1, n=260):
    """A heap of gold: a lumpy mound with loose coins lying on it."""
    q = random.Random(seed); nx, ny = 14, 12; hh = {}; v = []; f = []
    for i in range(nx + 1):
        for j in range(ny + 1): x, y = i / nx * 2 - 1, j / ny * 2 - 1; z = max(0, (1 - x ** 4) * (1 - y ** 4)) ** .8 * (.72 + .28 * math.cos(x * 3 + seed) * math.cos(y * 2.4)) * h; z = z * q.uniform(.9, 1.06); v.append((x * w / 2, y * d / 2, z)); hh[i, j] = z
    f = [(i * (ny + 1) + j, (i + 1) * (ny + 1) + j, (i + 1) * (ny + 1) + j + 1, i * (ny + 1) + j + 1) for i in range(nx) for j in range(ny)]; P = [mesh('heap', v, f, M['brass'], smooth=50)]
    V = []; F = []; m = 9
    for k in range(n):
        x, y = q.uniform(-.96, .96), q.uniform(-.96, .96); i, j = min(nx - 1, int((x + 1) / 2 * nx)), min(ny - 1, int((y + 1) / 2 * ny)); z = (hh[i, j] + hh[i + 1, j + 1]) / 2 + .003; R = Euler((q.uniform(-.7, .7), q.uniform(-.7, .7), 0)).to_matrix(); b = len(V); c = Vector((x * w / 2, y * d / 2, z)); rr = q.uniform(.014, .019)
        for e in (0, .0035): V += [tuple(c + R @ Vector((rr * math.cos(t * 2 * math.pi / m), rr * math.sin(t * 2 * math.pi / m), e))) for t in range(m)]
        F.append(tuple(b + m + t for t in range(m))); F += [(b + t, b + (t + 1) % m, b + m + (t + 1) % m, b + m + t) for t in range(m)]
    P.append(mesh('loose', V, F, M['brass'], smooth=20)); o = join('coins', P, 'static'); o.location = at; return o
