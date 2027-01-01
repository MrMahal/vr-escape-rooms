"""The animals of Fernhollow Island, sculpted from a few fat curves, and the painted hides that go on them. Animals face +x, feet on z = 0, and a long-neck is about 10 units from nose to tail."""
from lib import *
import numpy as np, sys
G = f'{os.environ["ASSETS"]}/gen'
# each curve is x, y, z, half width, half height
LONG = dict(body=[(-5.3, 0, .98, .025, .025), (-4.3, 0, .95, .07, .07), (-3.3, 0, 1.20, .14, .15), (-2.35, 0, 1.70, .27, .31), (-1.45, 0, 2.10, .47, .56), (-.6, 0, 2.20, .66, .78), (.3, 0, 2.25, .68, .80), (1.05, 0, 2.48, .50, .62), (1.62, 0, 2.92, .33, .42), (2.10, 0, 3.55, .235, .29), (2.48, 0, 4.30, .185, .22), (2.80, 0, 5.08, .155, .18), (3.08, 0, 5.72, .140, .16), (3.36, 0, 6.03, .165, .18), (3.66, 0, 6.06, .185, .19), (3.96, 0, 5.97, .160, .135), (4.22, 0, 5.90, .135, .105), (4.34, 0, 5.88, .08, .07)],
            legs=[[(.72, .30, 2.25, .36, .42), (.80, .43, 1.40, .235, .25), (.76, .45, .70, .175, .18), (.80, .45, .16, .20, .20), (.82, .45, .02, .215, .215)], [(-.98, .30, 2.10, .40, .50), (-.84, .44, 1.35, .27, .31), (-1.02, .46, .68, .18, .20), (-.96, .46, .16, .205, .205), (-.94, .46, .02, .22, .22)]], eye=(3.66, .168, 6.125, .046), k=.055)
HORN = dict(body=[(-3.1, 0, .78, .03, .03), (-2.5, 0, .84, .12, .12), (-1.85, 0, 1.12, .28, .30), (-1.1, 0, 1.42, .52, .58), (-.2, 0, 1.52, .66, .72), (.6, 0, 1.46, .60, .66), (1.15, 0, 1.40, .42, .48), (1.60, 0, 1.36, .40, .42), (2.05, 0, 1.24, .34, .35), (2.45, 0, 1.06, .20, .24), (2.66, 0, .92, .08, .11)],
            legs=[[(.62, .32, 1.30, .28, .34), (.72, .46, .80, .19, .20), (.68, .48, .36, .145, .15), (.72, .48, .10, .17, .17), (.73, .48, .01, .18, .18)], [(-.95, .30, 1.30, .32, .42), (-.80, .46, .82, .21, .25), (-.98, .48, .38, .15, .16), (-.92, .48, .10, .17, .17), (-.91, .48, .01, .18, .18)]], eye=(2.06, .315, 1.38, .052), k=.05)
PLATE = dict(body=[(-3.5, 0, 1.05, .03, .03), (-2.9, 0, 1.00, .08, .08), (-2.2, 0, 1.12, .17, .19), (-1.5, 0, 1.45, .34, .42), (-.8, 0, 1.70, .52, .66), (0, 0, 1.62, .58, .74), (.75, 0, 1.28, .46, .56), (1.25, 0, 1.00, .30, .34), (1.70, 0, .84, .19, .21), (2.10, 0, .74, .165, .165), (2.45, 0, .66, .12, .115), (2.66, 0, .62, .05, .05)],
             legs=[[(.62, .28, 1.15, .24, .30), (.72, .42, .70, .16, .17), (.66, .43, .32, .12, .125), (.70, .43, .09, .145, .145), (.71, .43, .01, .15, .15)], [(-.85, .28, 1.45, .32, .44), (-.68, .42, .95, .20, .25), (-.90, .43, .42, .13, .14), (-.84, .43, .10, .155, .155), (-.83, .43, .01, .16, .16)]], eye=(2.12, .150, .80, .036), k=.045)
DUCK = dict(body=[(-3.2, 0, 1.10, .03, .04), (-2.6, 0, 1.14, .08, .13), (-1.9, 0, 1.30, .17, .27), (-1.1, 0, 1.50, .36, .46), (-.3, 0, 1.56, .46, .58), (.45, 0, 1.60, .40, .50), (1.0, 0, 1.86, .26, .32), (1.38, 0, 2.22, .19, .22), (1.72, 0, 2.52, .19, .21), (2.06, 0, 2.50, .17, .17), (2.38, 0, 2.38, .145, .10), (2.62, 0, 2.31, .150, .065), (2.74, 0, 2.29, .09, .04)],
            legs=[[(.55, .24, 1.45, .18, .24), (.66, .33, 1.00, .115, .13), (.60, .34, .50, .085, .09), (.66, .34, .10, .10, .10), (.68, .34, .01, .11, .11)], [(-.60, .24, 1.45, .28, .40), (-.30, .36, .96, .20, .26), (-.66, .38, .45, .10, .12), (-.52, .38, .10, .13, .12), (-.48, .38, .01, .15, .13)]], eye=(1.80, .165, 2.60, .042), k=.042)
KINDS = dict(long=LONG, horn=HORN, plate=PLATE, duck=DUCK); ROW = dict(long=0, horn=1, plate=2, duck=3)


def smooth(P, n=8):
    """A rounder version of a few points (Catmull-Rom)."""
    P = [np.array(p, float) for p in P]; Q = [P[0] * 2 - P[1]] + P + [P[-1] * 2 - P[-2]]; out = []
    for i in range(1, len(Q) - 2):
        for t in np.linspace(0, 1, n, endpoint=False): a, b, c, d = Q[i - 1:i + 3]; out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - 3 * c + d - a) * t ** 3))
    return np.array(out + [P[-1]])


def loft(P, seg=24):
    """A closed sausage round a curve: vertices and faces."""
    v, f = [], []; n = len(P)
    for i, p in enumerate(P):
        t = P[min(i + 1, n - 1)][:3] - P[max(i - 1, 0)][:3]; t /= np.linalg.norm(t) + 1e-9; s = np.array((0, 1.0, 0)) if abs(t[1]) < .9 else np.array((1.0, 0, 0)); u = np.cross(t, s); u /= np.linalg.norm(u); s = np.cross(u, t); u = -u if (u[2] < 0 if abs(t[2]) < .8 else u[0] > 0) else u
        for k in range(seg): a = 2 * math.pi * k / seg; v.append(p[:3] + s * math.cos(a) * max(p[3], .004) + u * math.sin(a) * max(p[4], .004))
    for i in range(n - 1):
        for k in range(seg): a, b = i * seg + k, i * seg + (k + 1) % seg; f.append((a, b, b + seg, a + seg))
    f += [tuple(range(seg))[::-1], tuple(range((n - 1) * seg, n * seg))]; return v, f


def sculpt(name, curves, k, rounds=6, budget=None):
    """Melt the sausages into one skin."""
    L = []
    for v, f in curves: me = bpy.data.meshes.new('s'); me.from_pydata([tuple(map(float, p)) for p in v], [], f); me.update(); o = obj('s', me); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); L.append(o)
    select(L, L[0]); bpy.ops.object.join(); o = bpy.context.object; o.name = name
    m = o.modifiers.new('r', 'REMESH'); m.mode = 'VOXEL'; m.voxel_size = k; m = o.modifiers.new('s', 'SMOOTH'); m.factor = .5; m.iterations = rounds
    if budget: m = o.modifiers.new('d', 'DECIMATE'); m.ratio = 1.0
    select([o], o); bpy.ops.object.modifier_apply(modifier='r'); bpy.ops.object.modifier_apply(modifier='s')
    if budget: o.modifiers['d'].ratio = min(1, budget / tris(o)); bpy.ops.object.modifier_apply(modifier='d')
    for p in o.data.polygons: p.use_smooth = True
    return o


def hide(o, body, legs, row, rows=4):
    """Where each bit of skin finds its paint: along the animal one way, from belly to back the other."""
    me = o.data; B = smooth(body, 10); n = len(B); S_ = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(B[:, :3], axis=0), axis=1))]); S_ /= S_[-1]; P = np.array([v.co for v in me.vertices]); C = B[:, :3]; Q = P.copy(); d = np.linalg.norm(P[:, None, [0, 2]] - C[None][:, :, [0, 2]], axis=2) / (B[None, :, 4] + .10); i = d.argmin(1); T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; up = np.cross(T, np.array((0, 1.0, 0))); up[:, :] *= np.sign(np.where(np.abs(up[:, 2:3]) > .2, up[:, 2:3], -up[:, 0:1])); h = ((P - C[i]) * up[i]).sum(1) / B[i, 4]; h = np.clip(h * .5 + .5, 0, 1)
    u = S_[i]; low = P[:, 2] < np.minimum(C[i][:, 2] - B[i, 4] * .55, 99)
    for L in legs: q = np.array(L); x0 = q[0][0]; j = int(np.abs(C[:, 0] - x0).argmin()); m = low & (np.abs(P[:, 0] - x0) < .9) & (P[:, 2] < C[j][2] - B[j, 4] * .2); z1 = C[j][2] - B[j, 4] * .5; u[m] = S_[j] + (P[m, 0] - x0) * .05; h[m] = np.clip(.42 * P[m, 2] / z1, .02, .5)
    uv = me.uv_layers.new(name='UVMap') if not me.uv_layers else me.uv_layers[0]; g = .012
    for l in me.loops: a = l.vertex_index; uv.data[l.index].uv = (.004 + .992 * u[a], 1 - (row + 1) / rows + (g + (1 - 2 * g) * h[a]) / rows)


def cone(name, p, q, r, mat, seg=12, bend=(0, 0, 0)):
    """A horn or a spike from p to q, curving a bit."""
    A, B = np.array(p, float), np.array(q, float); M_ = (A + B) / 2 + np.array(bend); return taper_(name, [A, M_, B], [r, r * .66, r * .06], mat, seg)


def taper_(name, P, R, mat, seg=12):
    C = smooth([(*p, r, r) for p, r in zip(P, R)], 6); v, f = loft(C, seg); me = bpy.data.meshes.new(name); me.from_pydata([tuple(map(float, p)) for p in v], [], f); me.update(); o = obj(name, me); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); me.materials.append(mat); _name(o); [setattr(p, 'use_smooth', True) for p in me.polygons]; o['kind'] = 'dyn'; return o


def _name(o):
    if not o.data.uv_layers: o.data.uv_layers.new(name='UVMap')


def creature(name, kind, M, at=(0, 0, 0), s=1.0, rot=0, budget=3000, K=None, pose=None, extra=True, k=None, shut=False, form='dyn'):
    """One whole animal, s times life size (a long-neck is 10 m). pose(points) may move the curves about first."""
    K = K or KINDS[kind]; body, legs = K['body'], K['legs']; body = pose(body) if pose else body; cur = [loft(smooth(body))]
    for L in legs: cur += [loft(smooth([(x, sy * y, z, a, b) for x, y, z, a, b in L]), 18) for sy in (-1, 1)]
    o = sculpt(name, cur, k or K['k'], budget=budget); hide(o, body, legs, ROW[kind]); o.data.materials.append(M['hides']); L = [o]; ex, ey, ez, er = K['eye']
    if extra:
        for sy in (-1, 1):
            e = sphere('e', er, (ex, sy * (ey - er * .42), ez), M['hides'] if shut else M['jet'], 'dyn', 14)
            if shut: [setattr(l, 'uv', (.9, 1 - (ROW[kind] + .25) / 4)) for l in e.data.uv_layers[0].data]
            L.append(e)
            if not shut: L.append(sphere('e', er * .30, (ex + er * .45, sy * (ey + er * .46), ez + er * .48), M['gleam'], 'dyn', 8))
        for g in legs:
            x, y, z, r, _ = g[-1]
            for sy in (-1, 1): L += [sphere('t', r * .30, (x + r * .86 * math.cos(a), sy * y + r * .86 * math.sin(a), r * .16), M['nail'], 'dyn', 8, (1, 1, .8)) for a in (-.65, 0, .65)]
        if kind == 'horn':
            # a frill like a fan behind the head, three horns and a beak
            n = 26; v = []; f = []
            for i in range(n + 1):
                a = math.radians(-128 + 256 * i / n); w = .92 + .035 * (i % 2)
                for r, dx in ((.30, 0), (.62, -.16), (w, -.34)): v += [(1.58 + dx, r * math.sin(a), 1.44 + r * .98 * math.cos(a)), (1.49 + dx, r * math.sin(a), 1.44 + r * .98 * math.cos(a))]
            for i in range(n):
                q = i * 6; f += [(q, q + 6, q + 8, q + 2), (q + 2, q + 8, q + 10, q + 4), (q + 1, q + 3, q + 9, q + 7), (q + 3, q + 5, q + 11, q + 9), (q + 4, q + 10, q + 11, q + 5)]
            f += [(0, 2, 3, 1), (2, 4, 5, 3), (n * 6, n * 6 + 1, n * 6 + 3, n * 6 + 2), (n * 6 + 2, n * 6 + 3, n * 6 + 5, n * 6 + 4)]; me = bpy.data.meshes.new('fr'); me.from_pydata(v, [], f); me.update(); fr = obj('fr', me); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); me.materials.append(M['hides']); uv = me.uv_layers.new(name='UVMap')
            for l in me.loops: p = me.vertices[l.vertex_index].co; r = math.hypot(p.y, (p.z - 1.44) / .98); uv.data[l.index].uv = (.62 + .09 * (r - .3), 1 - 2 / 4 + (.50 + .46 * min(1, (r - .30) / .64)) / 4)
            [setattr(p, 'use_smooth', True) for p in me.polygons]; fr['kind'] = 'dyn'; L.append(fr)
            L += [cone('h', (1.98, sy * .20, 1.50), (2.62, sy * .30, 2.10), .085, M['nail'], bend=(.10, .02 * sy, -.06)) for sy in (-1, 1)] + [cone('h', (2.44, 0, 1.18), (2.62, 0, 1.46), .070, M['nail']), cone('h', (2.50, 0, 1.02), (2.76, 0, .74), .095, M['nail'], bend=(.07, 0, .04))]
        if kind == 'plate':
            top = smooth(body, 10)
            for i, (x, h) in enumerate(((1.30, .24), (.98, .34), (.62, .48), (.22, .62), (-.20, .72), (-.64, .76), (-1.08, .66), (-1.50, .50), (-1.90, .36), (-2.26, .25))):
                j = int(np.abs(top[:, 0] - x).argmin()); z = top[j, 2] + top[j, 4] * .86; sy = .12 if i % 2 else -.12; w = h * .36; sl = math.degrees(math.atan2(top[j + 2, 2] - top[j - 2, 2], top[j + 2, 0] - top[j - 2, 0])); q = extrude('pl', [(0, -.08), (w, .22 * h), (w * .92, .52 * h), (0, h), (-w * .92, .52 * h), (-w, .22 * h)], .050, (x, sy * min(1, top[j, 3] * 3), z), M['plates'], 'dyn', rot=(-sy * 70, -sl, 0), bevel=.016); L.append(q)
            L += [cone('sp', (x, sy * .05, 1.02), (x - .20, sy * .44, 1.40), .050, M['nail']) for x in (-3.18, -2.86) for sy in (-1, 1)]
        if kind == 'duck': L.append(taper_('cr', [(1.95, 0, 2.60), (1.60, 0, 2.86), (1.22, 0, 2.98), (.98, 0, 2.94)], [.10, .105, .085, .05], M['hides']));
        if kind == 'duck':
            for l in L[-1].data.uv_layers[0].data: l.uv = (.62, 1 - 4 / 4 + .92 / 4)
    o = join(name, L, form, (0, 0, 0)); o.scale = (s, s, s); o.rotation_euler = (0, 0, math.radians(rot)); o.location = at; select([o], o); bpy.ops.object.transform_apply(location=False, rotation=True, scale=True); return o


MUM = dict(body=[(-2.05, 0, -9.0, .86, .92), (-1.95, 0, -6.4, .72, .76), (-1.80, 0, -4.2, .58, .62), (-1.50, 0, -2.3, .47, .51), (-1.04, 0, -1.05, .40, .44), (-.52, 0, -.28, .37, .41), (-.06, 0, .10, .40, .42), (.36, 0, .17, .435, .42), (.76, 0, .05, .400, .33), (1.08, 0, -.07, .345, .26), (1.34, 0, -.13, .285, .205), (1.50, 0, -.16, .17, .13)], legs=[])
BABY = dict(body=[(-.150, 0, .030, .004, .004), (-.115, 0, .030, .010, .010), (-.075, 0, .046, .020, .022), (-.030, 0, .066, .034, .037), (.018, 0, .074, .035, .038), (.050, 0, .096, .025, .028), (.068, 0, .130, .019, .021), (.080, 0, .165, .019, .020), (.096, 0, .190, .031, .030), (.122, 0, .194, .036, .032), (.150, 0, .184, .029, .022), (.170, 0, .179, .019, .013)], legs=[[(.022, .018, .060, .018, .020), (.026, .027, .034, .013, .013), (.027, .028, .008, .013, .012), (.028, .028, .001, .014, .013)], [(-.040, .018, .056, .020, .024), (-.034, .028, .034, .015, .016), (-.038, .029, .008, .014, .012), (-.037, .029, .001, .015, .013)]])


def face(name, K, M, s, eye, mouth, nose, k, budget, row=0, smile=.5, lid=True):
    """A head with a proper face: big eyes, a mouth that turns up, two nostrils. Gives the animal and its eyelids (which turn about the line through both eyes)."""
    body = K['body']; cur = [loft(smooth(body), 30)]
    for L in K['legs']: cur += [loft(smooth([(x, q * y, z, a, b) for x, y, z, a, b in L]), 14) for q in (-1, 1)]
    o = sculpt(name, cur, k, budget=budget); hide(o, body, K['legs'], row); o.data.materials.append(M['hides']); P = [o]; ex, ey, ez, er = eye; snap = lambda p: (lambda r: (r[1], r[2]))(o.closest_point_on_mesh(Vector(p))); W = []
    for q in (-1, 1):
        c, n = snap((ex, q * ey, ez)); c = c - n * er * .42; W.append(c); P += [sphere('e', er, tuple(c), M['jet'], 'dyn', 22), sphere('e', er * .26, tuple(c + n * er * .76 + Vector((er * .30, 0, er * .36))), M['gleam'], 'dyn', 10), sphere('e', er * .12, tuple(c + n * er * .89 + Vector((-er * .22, 0, -er * .26))), M['gleam'], 'dyn', 8)]
        c, n = snap((nose[0], q * nose[1], nose[2])); P.append(sphere('n', nose[3], tuple(c - n * nose[3] * .55), M['nostril'], 'dyn', 12, (1.25, 1, .8)))
    x0, y0, z0, x1, z1, r = mouth; Q = []
    for i in range(25): t = -1 + i / 12; u = abs(t); p = (x1 - (x1 - x0) * u ** 2.2, y0 * math.sin(t * math.pi / 2), z1 + (z0 - z1) * u ** 2 + smile * r * 6 * max(0, u - .72) * 2); c, n = snap(p); Q.append((*(c + n * r * .05), r * (1 - .6 * u ** 4), r * (1 - .6 * u ** 4)))
    v, f = loft(np.array(Q), 8); me = bpy.data.meshes.new('m'); me.from_pydata([tuple(map(float, p)) for p in v], [], f); me.update(); m = obj('m', me); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); me.materials.append(M['nostril']); m['kind'] = 'dyn'; _name(m); [setattr(p, 'use_smooth', True) for p in me.polygons]; P.append(m); o = join(name, P, 'dyn', (0, 0, 0)); o.scale = (s, s, s); select([o], o); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if not lid: return o, None
    L = []      # the lids: half a ball over each eye, sitting just clear of it, folded up under the brow until she blinks
    for c in W: q = lathe('lid', [(er * 1.09 * math.sin(t), er * 1.09 * math.cos(t)) for t in [math.pi / 2 * i / 7 for i in range(8)]], tuple(c), M['hides'], 'dyn', 22, smooth=180); [setattr(l, 'uv', (.90 + .004 * (i % 3), 1 - (row + 1) / 4 + .66 / 4)) for i, l in enumerate(q.data.uv_layers[0].data)]; L.append(q)
    c = (W[0] + W[1]) / 2; l = join(name + 'lid', L, 'dyn', tuple(c)); l.data.transform(Matrix.Scale(s, 4)); l.location = c * s; return o, l


def paint():
    """Four hides, one under the other: nose at the right, tail at the left, belly at the bottom."""
    from PIL import Image, ImageFilter
    W, H = 2048, 256; R = np.random.default_rng(5); out = []
    def cloud(cx, cy, seed):
        r = np.random.default_rng(seed); g = r.random((cy + 3, cx + 3)).astype('f4'); return np.asarray(Image.fromarray(g).resize((W, H), Image.BICUBIC))
    sets = dict(long=((86, 112, 128), (176, 196, 190), (52, 76, 96), (214, 196, 150)), horn=((186, 112, 70), (232, 190, 140), (122, 62, 40), (240, 206, 150)), plate=((112, 136, 74), (206, 204, 140), (66, 92, 52), (226, 176, 84)), duck=((70, 132, 116), (206, 216, 172), (34, 88, 86), (236, 150, 76)))
    for i, k in enumerate(('long', 'horn', 'plate', 'duck')):
        mid, pale, dark, mark = [np.array(c, 'f4') for c in sets[k]]; y = np.linspace(1, 0, H)[:, None].repeat(W, 1); x = np.linspace(0, 1, W)[None].repeat(H, 0); n = .6 * cloud(40, 6, i * 7 + 1) + .4 * cloud(120, 16, i * 7 + 2); t = np.clip((y - .22 + (n - .5) * .16) / .30, 0, 1)[..., None]; a = pale * (1 - t) + mid * t; t = np.clip((y - .68 + (n - .5) * .3) / .28, 0, 1)[..., None]; a = a * (1 - t * .8) + dark * t * .8; sp = cloud(150 if k != 'long' else 110, 15, i * 7 + 3); sp2 = cloud(300, 30, i * 7 + 4)
        if k == 'plate' or k == 'duck': b = .5 + .5 * np.sin(x * (150 if k == 'duck' else 110) + 3 * n + y * 2); m = np.clip((b - .62) * 6, 0, 1) * np.clip((y - .45) * 4, 0, 1)
        else: m = np.clip((sp - .66) * 9, 0, 1) * np.clip((y - .40) * 4, 0, 1)
        a = a * (1 - .62 * m[..., None]) + mark * .62 * m[..., None]; g = cloud(700, 90, i * 7 + 5); g2 = cloud(260, 34, i * 7 + 6); a *= (.86 + .20 * g + .10 * g2)[..., None]; a *= (1 - .10 * (sp2 > .72))[..., None]; out.append(a)
    Image.fromarray(np.concatenate(out).clip(0, 255).astype('u1')).save(f'{G}/dino_hides.jpg', quality=94)


def skins(): return dict(hides=picture('dihides', f'{G}/dino_hides.jpg', .72), jet=flat('dijet', (.012, .010, .012), .10), gleam=flat('digleam', (1, 1, 1), .2), nail=flat('dinail', (.80, .72, .56), .45), nostril=flat('dinostril', (.085, .055, .050), .6), plates=flat('diplates', (.72, .30, .10), .55))


if __name__ == '__main__':
    paint()
