"""Set pieces for the Midnight Museum: gilt frames, plinths, rope posts, painted walls and columns."""
from palace import *; from palace import _finish
import musart, art2d; musart.make()
AX = lambda axis, pos, face, d, a, z: (pos + face * d, a, z) if axis == 'x' else (a, pos + face * d, z)
SZ = lambda axis, d, w, h: (d, w, h) if axis == 'x' else (w, d, h)
ROT = lambda axis, face: (0, 0, {('y', -1): 0, ('y', 1): 180, ('x', 1): 90, ('x', -1): -90}[(axis, face)])


def frame(axis, pos, a, z, w, h, gold, face, art=None, back=None, t=.085, d=.05, name=None):
    """A gilt picture frame on a wall. `art` is a painting; without it an empty called `name` marks the picture plane."""
    for q in (-1, 1):
        box('fr', SZ(axis, d, t, h + 2 * t), AX(axis, pos, face, d / 2, a + q * (w / 2 + t / 2), z), gold, bevel=.014, grain=False); box('fr', SZ(axis, d, w, t), AX(axis, pos, face, d / 2, a, z + q * (h / 2 + t / 2)), gold, bevel=.014)
        box('fi', SZ(axis, .018, .026, h), AX(axis, pos, face, .027, a + q * (w / 2 - .013), z), gold, bevel=.004, grain=False); box('fi', SZ(axis, .018, w - .052, .026), AX(axis, pos, face, .027, a, z + q * (h / 2 - .013)), gold, bevel=.004)
        for r in (-1, 1): sphere('fk', t * .50, AX(axis, pos, face, d * .86, a + q * (w / 2 + t / 2), z + r * (h / 2 + t / 2)), gold, seg=12, scale=(.6, 1, 1) if axis == 'x' else (1, .6, 1))
    if art: plane('art', w, h, AX(axis, pos, face, .014, a, z), art, rot=ROT(axis, face))
    else: box('fb', SZ(axis, .010, w, h), AX(axis, pos, face, .006, a, z), back, bevel=0)
    if name: empty(name, AX(axis, pos, face, .0135, a, z), ROT(axis, face))


def piclight(axis, pos, a, z, face, gold, power=5, w=.36, col=(1, .78, .50), glow=None):
    """A little brass lamp leaning out over a picture."""
    o = cyl('pl', .007, .22, AX(axis, pos, face, .10, a, z + .05), gold, seg=8, rot=(66 * -face if axis == 'y' else 0, 66 * face if axis == 'x' else 0, 0)); cyl('pl2', .022, w, AX(axis, pos, face, .20, a, z + .09), gold, seg=14, rot=(90, 0, 0) if axis == 'x' else (0, 90, 0))
    lamp('AREA', AX(axis, pos, face, .24, a, z + .06), col, power, w * .9, (-24, 0, 0) if (axis, face) == ('y', -1) and 0 else ((24 * -face, 0, 0) if axis == 'y' else (0, 24 * face, 0)), .06)


def plinth(x, y, h, w, mat, trim=None):
    box('pn', (w, w, .10), (x, y, .05), mat, bevel=.012); box('pn', (w * .84, w * .84, h - .19), (x, y, .10 + (h - .19) / 2), mat, bevel=.006, grain=False); box('pn', (w * .96, w * .96, .09), (x, y, h - .045), mat, bevel=.012)
    if trim: box('pt', (w * .865, w * .865, .014), (x, y, h - .10), trim, bevel=.003); box('pt', (w * .865, w * .865, .014), (x, y, .112), trim, bevel=.003)


def label(axis, x, y, z, w, h, gold, face): return box('lb', SZ(axis, .008, w, h), AX(axis, x if axis == 'x' else y, face, .004, y if axis == 'x' else x, z), gold, bevel=.002)


def tube(name, P, r, mat, seg=10, kind='static'):
    """A round cord through the points."""
    v = []; f = []; P = [Vector(p) for p in P]
    for i, p in enumerate(P):
        t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); a = t.cross(Vector((0, 0, 1))).normalized() if abs(t.z) < .95 else Vector((1, 0, 0)); b = a.cross(t)
        v += [tuple(p + r * (math.cos(k * 2 * math.pi / seg) * a + math.sin(k * 2 * math.pi / seg) * b)) for k in range(seg)]
    for i in range(len(P) - 1):
        for k in range(seg): q = (k + 1) % seg; f.append((i * seg + k, i * seg + q, i * seg + seg + q, i * seg + seg + k))
    o = mesh(name, v, f, mat, kind, smooth=80); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o


def post(x, y, gold): lathe('ps', [(0, 0), (.13, 0), (.13, .012), (.11, .030), (.030, .045), (.020, .07), (.020, .86), (.034, .88), (.034, .91), (.020, .925), (.036, .955), (.030, .985), (0, .995)], (x, y, 0), gold, seg=22)
def rope(a, b, red, gold, z=.86, sag=.16):
    n = 14; tube('rp', [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, z - sag * 4 * t * (1 - t)) for t in [.03 + .94 * i / n for i in range(n + 1)]], .017, red)
    for t in (.03, .97): sphere('rk', .023, (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, z - sag * 4 * t * (1 - t)), gold, seg=12)


def mural(axis, pos, a0, a1, z0, z1, mat, face, period, off=0.0):
    """A long painted strip on a wall. `period` is how many metres one picture covers."""
    w = a1 - a0; return plane('mural', w, z1 - z0, AX(axis, pos, face, .008, (a0 + a1) / 2, (z0 + z1) / 2), mat, rot=ROT(axis, face), uv=(off, 0, off + w / period, 1))


def shaft(x, y, z0, z1, r0, r1, mat, tile, seg=36, bulge=.0):
    """A round column wrapped in painted signs with one clean join at the back."""
    n = max(1, round(2 * math.pi * r0 / tile * 3)) / 3; m = 6; v = []; f = []; uv = []
    for j in range(m + 1):
        t = j / m; r = r0 + (r1 - r0) * t + bulge * math.sin(math.pi * t)
        for i in range(seg + 1): a = 2 * math.pi * i / seg; v.append((x + r * math.cos(a), y + r * math.sin(a), z0 + (z1 - z0) * t)); uv.append((n * i / seg, (z1 - z0) * t / tile))
    for j in range(m):
        for i in range(seg): k = j * (seg + 1) + i; f.append((k, k + 1, k + seg + 2, k + seg + 1))
    me = bpy.data.meshes.new('shaft'); me.from_pydata(v, [], f); l = me.uv_layers.new(name='UV0')
    for i, q in enumerate(me.loops): l.data[i].uv = uv[q.vertex_index]
    return _finish(obj('shaft', me), mat, 'static', 0, None, 80)
def ring(r, d, z, at, mat, h=.03, seg=40): return lathe('ring', [(r - d, z), (r, z), (r, z + h), (r - d, z + h)], at, mat, seg=seg)
