"""Shared pieces for the Maharaja's Palace: cusped arches, lotus columns, pierced screens, inlaid marble."""
from castle import *; import palart
from lib import _finish
G = f'{ASSETS}/gen'; palart.make()
def cusp(w, spring, rise, lobes=7, dip=.075, n=9, pointed=.55, foot=0.0):
    """Outline of a Mughal arch, from the bottom right round to the bottom left. Scallops point inwards."""
    base = arc(w, spring, rise, lobes * n, pointed); P = []
    for i, (y, z) in enumerate(base): t = i / (lobes * n); k = dip * (1 - abs(math.sin(math.pi * lobes * t)) ** .8) if 0 < i < lobes * n else 0; L = math.hypot(y, z - spring + .25 * rise) or 1; P.append((y - y / L * k, z - (z - spring + .25 * rise) / L * k))
    return [(w, foot)] + P + [(-w, foot)]
def cuspcut(w, spring, rise, lobes=7, foot=0.0, **k): return cusp(w, spring, rise, lobes, foot=foot, **k)[::-1]
def pol2(P, cx): return [(cx + x, z) for x, z in P]
def rot_for(axis): return (90, 0, 90) if axis == 'x' else (90, 0, 0)
def panel(name, axis, pos, outline, depth, mat, face, holes=(), kind='static', bevel=0):
    """A flat piece standing in the wall plane axis=pos, drawn in (along, up), its front `depth` proud of the wall on the `face` side."""
    at = (pos + face * depth / 2, 0, 0) if axis == 'x' else (0, pos + face * depth / 2, 0); return extrude(name, outline, depth, at, mat, kind, rot=rot_for(axis), holes=holes, bevel=bevel)
def archframe(axis, pos, c, w, spring, rise, border, d, mat, face, lobes=7, foot=0.0, top=.16, gold=None):
    """Rectangular marble frame with a cusped opening cut in it."""
    H = spring + rise + top; o = panel('af', axis, pos, [(c - w - border, foot), (c + w + border, foot), (c + w + border, H), (c - w - border, H)], d, mat, face, holes=[pol2(cuspcut(w, spring, rise, lobes, foot=foot + (.0 if foot == 0 else 0)), c)] if foot else ())
    return H
def archway(axis, pos, c, w, spring, rise, border, d, mat, face, lobes=7, foot=0.0, top=.16):
    """As archframe, but the outline runs round the opening so it can reach the floor."""
    H = spring + rise + top; A = pol2(cusp(w, spring, rise, lobes, foot=foot), c); out = [(c - w - border, foot), (c - w, foot)] + A[::-1][1:-1] + [(c + w, foot), (c + w + border, foot), (c + w + border, H), (c - w - border, H)]
    # drawn as two halves so the outline never touches itself
    m = len(A) // 2; R = [(c + w + border, foot), (c + w + border, H), (c, H), A[m]] + A[:m][::-1]; L = [(c - w - border, H), (c - w - border, foot)] + A[m + 1:][::-1] + [A[m], (c, H)]
    for P in (R, L): panel('aw', axis, pos, P, d, mat, face)
    return H
def reveal(axis, pos, c, w, spring, rise, depth, mat, face, lobes=7, foot=0.0):
    """The inside faces of a deep opening running back from the wall."""
    A = pol2(cusp(w, spring, rise, lobes, foot=foot), c); v = []
    for a, z in A:
        for q in (0, 1): p = pos - face * depth * q; v.append((p, a, z) if axis == 'x' else (a, p, z))
    f = [(i * 2, i * 2 + 1, i * 2 + 3, i * 2 + 2) for i in range(len(A) - 1)]; o = mesh('rev', v, f, mat); p = o.data.polygons[0]; along = p.normal[1] if axis == 'x' else p.normal[0]
    if along > 0: o.data.flip_normals()
    return o
def column(x, y, h, mat, gold, r=.10, z0=0.0, seg=16):
    """Slender lotus column: petal foot, fluted shaft, bracket capital."""
    P = [(0, 0), (r * 1.75, 0), (r * 1.75, .06), (r * 1.45, .09), (r * 1.60, .15), (r * 1.10, .24), (r * .92, .30), (r, .36), (r * .84, h - .40), (r * .98, h - .36), (r * .88, h - .30), (r * 1.30, h - .16), (r * 1.70, h - .08), (r * 1.70, h), (0, h)]
    lathe('col', P, (x, y, z0), mat, seg=seg, smooth=30)
    for z in (.325, h - .345): lathe('cr', [(r * .93, z - .012), (r * 1.10, z - .010), (r * 1.10, z + .010), (r * .93, z + .012)], (x, y, z0), gold, seg=seg)
def jali(name, axis, pos, a0, a1, z0, z1, mat, face, cell=.10, d=.03, rim=.05, kind='static'):
    """Pierced marble screen."""
    nx = max(1, round((a1 - a0 - 2 * rim) / cell)); nz = max(1, round((z1 - z0 - 2 * rim) / cell)); sx = (a1 - a0 - 2 * rim) / nx; sz = (z1 - z0 - 2 * rim) / nz; H = []
    for i in range(nx):
        for j in range(nz):
            cx, cz = a0 + rim + (i + .5) * sx, z0 + rim + (j + .5) * sz; q = min(sx, sz) * .43
            H.append([(cx + q * math.cos(k * math.pi / 3 + math.pi / 6), cz + q * math.sin(k * math.pi / 3 + math.pi / 6)) for k in range(6)][::-1])
    return panel(name, axis, pos, [(a0, z0), (a1, z0), (a1, z1), (a0, z1)], d, mat, face, holes=H, kind=kind)
def band(axis, pos, a0, a1, z, h, d, mat, face, gaps=()): return run(axis, pos, a0, a1, z + h / 2, h, d, mat, face, gaps=gaps)
def petals(axis, pos, a0, a1, z, s, mat, face, down=True):
    """A row of raised lotus petals."""
    n = max(1, round((a1 - a0) / s)); w = (a1 - a0) / n; k = -1 if down else 1
    for i in range(n):
        c = a0 + (i + .5) * w; O = [(c - w * .46, z), (c + w * .46, z), (c + w * .46, z + k * w * .55), (c + w * .28, z + k * w * .95), (c, z + k * w * 1.25), (c - w * .28, z + k * w * .95), (c - w * .46, z + k * w * .55)]; panel('pt', axis, pos, O if k > 0 else O[::-1], .022, mat, face)
def cloth(axis, at, w, h, mat, face, folds=9, amp=.035, kind='static'):
    """A hanging curtain with soft folds, top edge at `at`."""
    n = folds * 8; v = []; f = []
    for j in range(7):
        t = j / 6
        for i in range(n + 1): u = i / n; a = (u - .5) * w; b = amp * (.55 + .45 * t) * math.sin(u * folds * 2 * math.pi) + amp; v.append((at[0] + face * b, at[1] + a, at[2] - h * t) if axis == 'x' else (at[0] + a, at[1] + face * b, at[2] - h * t))
    for j in range(6):
        for i in range(n): k = j * (n + 1) + i; q = (k, k + 1, k + n + 2, k + n + 1); f.append(q[::-1] if (face > 0) == (axis == 'x') else q)  # the lit side must face the room, or light behind the curtain is painted on its front
    return mesh('cloth', v, f, mat, kind, smooth=70)
def potplant(x, y, rot, pot, rim, soil, s=.74):
    """One money tree in a round pot. The model is a row of four, two metres apart: take the tallest and leave the rest, or they stand in the walls and the doorways."""
    lathe('pot', [(0, 0), (.15, 0), (.17, .02), (.19, .10), (.205, .28), (0, .28)], (x, y, 0), pot, seg=32); lathe('potr', [(.200, .26), (.225, .27), (.225, .32), (.185, .32), (.180, .29)], (x, y, 0), rim, seg=32); cyl('soil', .183, .01, (x, y, .292), soil, seg=28)
    a = math.radians(rot); model('pachira_aquatica_01', (x - 4 * s * math.cos(a), y - 4 * s * math.sin(a), .29), rot, s, budget=7000, drop=('bark_a', 'bark_b', 'bark_c', 'leaves_a', 'leaves_b', 'leaves_c'))
def hang(at, L, gold, glow, s=1.0, name='x'):
    """A pierced brass lamp on a chain, hung from `at`."""
    x, y, z = at; cyl('ch', .006, L, (x, y, z - L / 2), gold, seg=6); zz = z - L
    lathe('lp', [(0, .0), (.05 * s, -.02 * s), (.11 * s, -.10 * s), (.12 * s, -.13 * s)], (x, y, zz), gold, seg=20); lathe('lp', [(.12 * s, -.33 * s), (.10 * s, -.37 * s), (.03 * s, -.43 * s), (0, -.48 * s)], (x, y, zz), gold, seg=20); lathe('lpg', [(.105 * s, -.13 * s), (.125 * s, -.23 * s), (.105 * s, -.33 * s)], (x, y, zz), glow, seg=20)
    for k in range(8): a = k * math.pi / 4; cyl('lr', .006 * s, .21 * s, (x + .124 * s * math.cos(a), y + .124 * s * math.sin(a), zz - .23 * s), gold, seg=6)
def backdrop(name, r, z0, z1, a0, a1, at, mat, n=48, u=(0, 1)):
    """Curved painted scenery, seen from inside. Angles in degrees, anticlockwise from +x; the picture runs left to right as you look at it."""
    me = bpy.data.meshes.new(name); v = []; f = []
    for i in range(n + 1): t = i / n; a = rad(a1 + (a0 - a1) * t); v += [(at[0] + r * math.cos(a), at[1] + r * math.sin(a), z0), (at[0] + r * math.cos(a), at[1] + r * math.sin(a), z1)]
    f = [(i * 2, i * 2 + 2, i * 2 + 3, i * 2 + 1) for i in range(n)]; me.from_pydata(v, [], f); lay = me.uv_layers.new(name='UV0')
    for i, l in enumerate(me.loops): k = l.vertex_index; lay.data[i].uv = (u[0] + (u[1] - u[0]) * (k // 2) / n, k % 2)
    o = obj(name, me); _finish(o, mat, 'dyn', 0, None, 80); o['unlit'] = 1; o['nobake'] = 1; p = o.data.polygons[0]; c = Vector(p.center) - Vector(at)
    if p.normal.x * c.x + p.normal.y * c.y > 0: raise SystemExit('backdrop faces away')
    return o
