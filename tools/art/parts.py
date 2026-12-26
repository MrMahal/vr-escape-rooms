"""Reusable set pieces: walls with openings, panelling, bookcases, doors."""
from lib import *
import art2d


def wall(axis, pos, a0, a1, z0, z1, mat, holes=(), thick=0.02, kind='static', name='wall', face=1):
    """Flat wall on plane axis=pos spanning a0..a1, with rectangular holes (a0,a1,z0,z1).
    Built from quads facing `face` along the axis."""
    xs = sorted({a0, a1, *[h[0] for h in holes], *[h[1] for h in holes]}); zs = sorted({z0, z1, *[h[2] for h in holes], *[h[3] for h in holes]})
    xs = [x for x in xs if a0 <= x <= a1]; zs = [z for z in zs if z0 <= z <= z1]
    v = []; f = []
    for x, x2 in zip(xs, xs[1:]):
        for z, z2 in zip(zs, zs[1:]):
            cx, cz = (x + x2) / 2, (z + z2) / 2
            if any(h[0] < cx < h[1] and h[2] < cz < h[3] for h in holes):
                continue
            i = len(v); q = [(x, z), (x2, z), (x2, z2), (x, z2)]
            v += [((pos, a, b) if axis == 'x' else (a, pos, b)) for a, b in q]
            f.append((i, i + 1, i + 2, i + 3) if (face > 0) == (axis == 'x') else (i + 3, i + 2, i + 1, i))
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); o = obj(name, me)
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bm.to_mesh(me); bm.free()
    from lib import _finish
    return _finish(o, mat, kind, 0, 'box')


def slab(x0, x1, y0, y1, z, mat, up=True, name='slab', holes=()):
    me = bpy.data.meshes.new(name)
    q = [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)]
    me.from_pydata(q, [], [(0, 1, 2, 3) if up else (3, 2, 1, 0)]); o = obj(name, me)
    from lib import _finish
    return _finish(o, mat, 'static', 0, 'box')


def run(axis, pos, a0, a1, z, h, d, mat, face, bevel=.006, gaps=()):
    """A length of moulding against a wall. face is the direction it projects."""
    segs = [(a0, a1)]
    for g0, g1 in gaps:
        segs = [s for (s0, s1) in segs for s in ((s0, min(s1, g0)), (max(s0, g1), s1)) if s[1] - s[0] > .01]
    for s0, s1 in segs:
        c = (s0 + s1) / 2; l = s1 - s0
        if axis == 'x': box('mould', (d, l, h), (pos + face * d / 2, c, z), mat, bevel=bevel)
        else: box('mould', (l, d, h), (c, pos + face * d / 2, z), mat, bevel=bevel)


def panelling(axis, pos, a0, a1, face, wood, top=1.05, gaps=(), step=.62):
    """Raised and fielded wainscot with skirting and dado rail."""
    run(axis, pos, a0, a1, .09, .18, .035, wood, face, .01, gaps)
    run(axis, pos, a0, a1, top, .05, .05, wood, face, .012, gaps)
    run(axis, pos, a0, a1, top - .07, .09, .024, wood, face, .004, gaps)
    run(axis, pos, a0, a1, (top + .18) / 2 - .03, top - .2, .008, wood, face, 0, gaps)
    segs = [(a0, a1)]
    for g0, g1 in gaps:
        segs = [s for (s0, s1) in segs for s in ((s0, min(s1, g0)), (max(s0, g1), s1)) if s[1] - s[0] > .12]
    for s0, s1 in segs:
        n = max(1, round((s1 - s0) / step)); w = (s1 - s0) / n; zc = (.18 + top - .115) / 2; ph = top - .115 - .18
        for i in range(n + 1):
            a = min(max(s0 + i * w, s0 + .035), s1 - .035)
            sz = (.024, .07, ph) if axis == 'x' else (.07, .024, ph)
            box('stile', sz, (pos + face * .012, a, zc) if axis == 'x' else (a, pos + face * .012, zc), wood, bevel=.004, grain=False)
        for i in range(n):
            a = s0 + (i + .5) * w; pw = w - .17; hh = ph - .1
            sz = (.026, pw, hh) if axis == 'x' else (pw, .026, hh)
            box('field', sz, (pos + face * .013, a, zc) if axis == 'x' else (a, pos + face * .013, zc), wood, bevel=.016, grain=False)


def book_mesh(w, h, d, cell, cloth, taper=.006):
    """One book standing up. Spine faces +X local, width along Y. UVs index the spine atlas."""
    cols, rows, W, H = 16, 4, 1024, 1024
    u0 = (cell % cols) * 64 / W; u1 = u0 + 64 / W; v1 = 1 - (cell // cols) * 240 / H; v0 = v1 - 240 / H
    cu = (cloth * 64 + 32) / W; cv = 1 - (960 + 32) / H; pu0, pu1 = 520 / W, 1016 / W
    v = []; f = []; uv = []; n = 4
    prof = [(d / 2 + taper * math.sin(math.pi * i / n), -w / 2 + w * i / n) for i in range(n + 1)]
    for x, y in prof: v += [(x, y, 0), (x, y, h)]
    for i in range(n):
        f.append((2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1)); a, b = u0 + (u1 - u0) * i / n, u0 + (u1 - u0) * (i + 1) / n
        uv.append(((a, v0), (b, v0), (b, v1), (a, v1)))
    k = len(v); v += [(-d / 2, -w / 2, 0), (-d / 2, -w / 2, h), (-d / 2, w / 2, 0), (-d / 2, w / 2, h)]
    c = ((cu, cv),) * 4
    f.append((k, 0, 1, k + 1)); uv.append(c); f.append((2 * n, k + 2, k + 3, 2 * n + 1)); uv.append(c)
    f.append((k + 1, 1, 2 * n + 1, k + 3)); uv.append(((pu0, .01), (pu1, .01), (pu1, .05), (pu0, .05)))
    f.append((k, k + 2, 2 * n, 0)); uv.append(c)
    f.append((k + 2, k, k + 1, k + 3)); uv.append(((pu0, .01), (pu1, .01), (pu1, .05), (pu0, .05)))
    return v, f, uv


def books_obj(name, items, mat, kind='static'):
    """items: list of (x, y, z, rotz_deg, lean_deg, w, h, d, cell, cloth)"""
    V = []; Fc = []; UV = []
    for x, y, z, rz, lean, w, h, d, cell, cloth in items:
        v, f, uv = book_mesh(w, h, d, cell, cloth); k = len(V)
        M = Matrix.Translation((x, y, z)) @ Matrix.Rotation(rad(rz), 4, 'Z') @ Matrix.Rotation(rad(lean), 4, 'X')
        V += [tuple(M @ Vector(p)) for p in v]; Fc += [tuple(i + k for i in q) for q in f]; UV += [c for q in uv for c in q]
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], Fc); l = me.uv_layers.new(name='UV0')
    for i, c in enumerate(UV): l.data[i].uv = c
    o = obj(name, me)
    from lib import _finish
    return _finish(o, mat, kind, 0, None)


def bookcase(name, x, y, width, wood, bookmat, face_rot=0, height=2.75, depth=.34, reserve=(), kind='static', seed=1, shelves=6):
    """Bookcase whose back sits on x, facing +X. `reserve` = [(shelf, y0, y1)] left empty."""
    r = random.Random(seed); P = []
    def b(*a, **k): P.append(box('bc', *a, wood, kind=kind, **k))
    t = .035; z0 = .16; z1 = height - .16
    b((depth, t, height - .1), (x + depth / 2, y - width / 2 + t / 2, (height - .1) / 2), grain=False); b((depth, t, height - .1), (x + depth / 2, y + width / 2 - t / 2, (height - .1) / 2), grain=False)
    b((.02, width - .012, height - .1), (x + .01, y, (height - .1) / 2), grain=False, bevel=0)
    b((depth + .03, width + .008, z0), (x + depth / 2 + .015, y, z0 / 2), bevel=.01)
    b((depth + .035, width + .008, .10), (x + depth / 2 + .017, y, height - .11), bevel=.01); b((depth + .075, width + .012, .06), (x + depth / 2 + .037, y, height - .03), bevel=.018)
    for s in (-1, 1): b((.02, .055, height - .33), (x + depth + .008, y + s * (width / 2 - .028), height / 2), grain=False, bevel=.006)
    gap = (z1 - z0) / shelves; items = []
    for i in range(shelves):
        z = z0 + i * gap
        if i: b((depth - .02, width - 2 * t, .026), (x + depth / 2, y, z - .013), bevel=.004)
        a = y - width / 2 + t + .006; end = y + width / 2 - t - .006
        while a < end - .02:
            hit = next((q for q in reserve if q[0] == i and a < q[2] and a + .05 > q[1]), None)
            if hit:
                a = hit[2] + .002; continue
            if r.random() < .035: a += r.uniform(.04, .12); continue
            w = r.uniform(.022, .052); h = min(gap - .05, r.uniform(.20, .31)); d = r.uniform(.17, .23)
            if a + w > end: break
            lean = 0 if r.random() > .05 else -7
            items.append((x + depth - .045 - d / 2 - r.uniform(0, .02), a + w / 2, z + .001, 0, lean, w, h, d, r.randrange(63), r.randrange(1, 8))); a += w + r.uniform(.0005, .002) + (.03 if lean else 0)
    P.append(books_obj('bk', items, bookmat, kind))
    return join(name, P, kind), z0, gap


def panel_door(name, w, h, at, wood, brass, kind='move', hinge=-1, rot=0):
    P = [box('d', (w, .045, h), (0, 0, h / 2), wood, kind, grain=False)]
    for zc, ph in ((h * .72, h * .42), (h * .26, h * .34)):
        for sx in (-1, 1):
            for sy in (-1, 1):
                P.append(box('p', (w * .36, .02, ph), (sx * w * .23, sy * .02, zc), wood, kind, bevel=.016, grain=False))
    for sy in (-1, 1): P.append(sphere('k', .032, (-hinge * w * .42, sy * .07, 1.0), brass, kind, 16)); P.append(cyl('k2', .012, .05, (-hinge * w * .42, sy * .04, 1.0), brass, kind, 12, (90, 0, 0)))
    o = join(name, P, kind); set_origin(o, (hinge * w / 2, 0, 0)); o.location = at; o.rotation_euler = (0, 0, rad(rot)); return o
