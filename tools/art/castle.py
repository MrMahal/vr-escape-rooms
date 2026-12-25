"""Shared pieces for the Wizard's Academy: vaults, arches, candles, jars."""
from parts import *
from lib import _finish
def mesh(name, v, f, mat, kind='static', smooth=None, uv='box'):
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); return _finish(obj(name, me), mat, kind, 0, uv, smooth)
def arc(half, spring, rise, n=32, pointed=0.0):
    """Points over an opening from +half to -half. `pointed` 0 is round, 1 is a sharp Gothic arch."""
    P = []
    for i in range(n + 1):
        a = math.pi * i / n; x = half * math.cos(a); s = math.sin(a); t = 1 - abs(x) / half
        P.append((x, spring + rise * ((1 - pointed) * s + pointed * (t ** .62 * .55 + s * .45))))
    return P
def vault(name, x0, x1, half, spring, rise, mat, n=32, pointed=0.0, cy=0):
    """Barrel ceiling running along x, seen from below."""
    P = arc(half, spring, rise, n, pointed); v = [(x, cy + y, z) for x in (x0, x1) for y, z in P]; m = len(P); return mesh(name, v, [(i, m + i, m + i + 1, i + 1) for i in range(m - 1)], mat, smooth=60)
def rib(x, half, spring, rise, w, d, mat, n=22, pointed=0.0, foot=0.0, cy=0, eps=.004):
    """An arch of cut stones under the vault, standing on piers when `foot` is lower than the spring."""
    P = arc(half - eps, spring, rise - eps, n, pointed); Q = arc(half - d, spring, rise - d, n, pointed); v = []; f = []
    P = [(half - eps, foot)] + P + [(-half + eps, foot)]; Q = [(half - d, foot)] + Q + [(-half + d, foot)]
    for (y, z), (y2, z2) in zip(P, Q): v += [(x - w / 2, cy + y2, z2), (x + w / 2, cy + y2, z2), (x + w / 2, cy + y, z), (x - w / 2, cy + y, z)]
    for i in range(len(P) - 1):
        a, b = i * 4, i * 4 + 4; f += [(a, a + 1, b + 1, b), (a + 1, a + 2, b + 2, b + 1), (a + 3, a, b, b + 3)]
    return mesh('rib', v, f, mat)
def endwall(name, x, half, spring, rise, mat, face, holes=(), n=32, pointed=0.0, cy=0):
    """Flat end of a vaulted room, with openings given as outlines of (y, z)."""
    P = arc(half, spring, rise, n, pointed); out = [(-half, 0), (half, 0)] + P; o = extrude(name, out, .02, (x - face * .01, cy, 0), mat, rot=(90, 0, 90), holes=holes); return o
def gothic(w, h, rise, n=16, pointed=.8): return [(-w, 0), (w, 0)] + arc(w, h - rise, rise, n, pointed)
def surround(x, w, h, rise, t, d, mat, face, pointed=.8, cy=0, n=16, z0=0, axis='x'):
    """Stone moulding round a pointed opening."""
    A = arc(w, h - rise, rise, n, pointed); B = arc(w + t, h - rise, rise + t, n, pointed); A = [(w, z0)] + A + [(-w, z0)]; B = [(w + t, z0)] + B + [(-w - t, z0)]; v = []; f = []
    for (y, z), (y2, z2) in zip(A, B):
        for p in ((-.02 * face, y, z), (d * face, y + (0 if y == 0 else .0), z), (d * face * .8, y2, z2), (0, y2, z2)): v.append((x + p[0], cy + p[1], p[2]) if axis == 'x' else (cy + p[1], x + p[0], p[2]))
    for i in range(len(A) - 1):
        a, b = i * 4, i * 4 + 4
        for j in range(3): f.append((a + j, a + j + 1, b + j + 1, b + j))
    o = mesh('surround', v, f, mat); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free()
    c = o.data.polygons[(len(A) // 2) * 3 + 1]; ax = 0 if axis == 'x' else 1
    if c.normal[ax] * face < 0: o.data.flip_normals()
    return o
def candle(name, at, h, wax, r=.022, size=.05):
    lathe('wax', [(0, 0), (r * 1.15, 0), (r * 1.05, h * .15), (r, h - .008), (r * .8, h), (r * .45, h - .006), (0, h - .008)], at, wax, seg=14); cyl('wick', .0016, .012, (at[0], at[1], at[2] + h - .002), flat('wick', (.02, .02, .02), .9), seg=6); empty('flame_' + name, (at[0], at[1], at[2] + h + .008), size=size)
def cluster(name, at, wax, n=4, seed=1, spread=.07, hs=(.06, .19)):
    r = random.Random(seed)
    for i in range(n): a = i * 2.4 + r.random(); q = spread * math.sqrt((i + .3) / n); candle(f'{name}{i}', (at[0] + q * math.cos(a), at[1] + q * math.sin(a), at[2]), r.uniform(*hs), wax, r.uniform(.016, .024))
def bottle(at, h, glassm, corkm, kind=0, liquid=None):
    P = {0: [(0, 0), (.30, 0), (.34, .05), (.34, .45), (.12, .66), (.10, .92), (.13, .94), (.13, 1)], 1: [(0, 0), (.42, .02), (.50, .22), (.42, .44), (.14, .60), (.12, .92), (.16, .95), (.16, 1)], 2: [(0, 0), (.26, 0), (.28, .04), (.28, .80), (.20, .88), (.20, 1)], 3: [(0, 0), (.46, 0), (.40, .20), (.12, .66), (.11, .94), (.15, .96), (.15, 1)]}[kind]
    lathe('btl', [(a * h * .62, b * h) for a, b in P], at, glassm, seg=16); cyl('crk', P[-1][0] * h * .50, h * .10, (at[0], at[1], at[2] + h * 1.02), corkm, seg=10)
def barrel(at, r, h, wood, iron, seed=0):
    lathe('brl', [(0, .02), (r * .84, .02), (r * .84, 0), (r * .88, 0), (r * .97, h * .25), (r, h * .5), (r * .97, h * .75), (r * .88, h), (r * .82, h), (r * .82, h - .025), (0, h - .025)], at, wood, seg=26)
    for t in (.10, .30, .70, .90): q = r * (.88 + .12 * math.sin(math.pi * t)); lathe('hp', [(q - .004, h * t - .016), (q + .006, h * t - .016), (q + .006, h * t + .016), (q - .004, h * t + .016)], at, iron, seg=26)
