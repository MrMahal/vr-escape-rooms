"""Set pieces for the Pharaoh's Pyramid: painted walls, reed columns, flared cornices, winged suns, stone kings, water and papyrus."""
from mus import *; from mus import _finish
import phart; phart.make(); G = f'{ASSETS}/gen'; W3 = 3.0


def mats():
    M = dict(wall=tex('sandstone_blocks_08', 2.4, tint=(.70, .56, .385), key='phawall', nor=.9), plain=tex('old_sandstone_02', 1.7, tint=(.71, .575, .40), key='phaplain', nor=.7), floor=tex('slab_tiles', 2.1, tint=(.52, .415, .285), key='phafloor', nor=.8), dark=tex('old_sandstone_02', 1.7, tint=(.36, .275, .185), key='phadark', nor=.7), wood=tex('fine_grained_wood', .9, tint=(.40, .215, .105), key='phawood', nor=.5),
        gold=flat('gold', (.95, .66, .22), .24, 1.0), lapis=flat('lapis', (.022, .070, .27), .35), teal=flat('tealpaint', (.03, .30, .28), .55), red=flat('redpaint', (.44, .075, .035), .7), cream=flat('creampaint', (.80, .70, .50), .75), green=flat('greenpaint', (.07, .24, .10), .7), basalt=flat('basalt', (.030, .032, .037), .30), bronze=flat('bronze', (.34, .20, .08), .38, 1.0), coal=flat('coal', (.02, .018, .016), .95), water=flat('nilewater', (.010, .085, .095), .05), reed=flat('reedgreen', (.075, .20, .055), .8), reed2=flat('reedlight', (.17, .32, .09), .8), pink=flat('lotuspink', (.80, .36, .40), .6), blue=flat('lotusblue', (.26, .42, .72), .6), alab=flat('alabaster', (.86, .78, .64), .35), glow=flat('lampglow', (1, .80, .5), .4, 0, (1, .66, .32), 3.0))
    for k, n, t in (('nile', 'nile.png', 0), ('stars', 'lapis.png', 2.2), ('reeds', 'reed.png', 0), ('mat', 'mat.png', 1.15), ('wheel', 'wheel.png', 0)): M[k] = picture('pha' + k, f'{G}/pha_{n}', .82); M[k]['tile'] = t
    M['signs'] = picture('tombsigns', f'{G}/mus_signs.png', .85); M['signs']['tile'] = 1.05; return M


def cornice(axis, pos, a0, a1, z, M, face, s=1.0, gaps=()):
    """The flared Egyptian cornice, painted in stripes, with a round bead under it. z is its underside."""
    prof = [(.030, .055), (.034, .12), (.055, .19), (.095, .245), (.150, .285)]; prof = [(d * s, h * s) for d, h in prof]; w = .118 * s; cols = (M['red'], M['cream'], M['lapis'], M['cream'], M['green'], M['cream'])
    segs = [(a0, a1)]
    for g0, g1 in gaps: segs = [t for s0, s1 in segs for t in ((s0, min(s1, g0)), (max(s0, g1), s1)) if t[1] - t[0] > .02]
    for s0, s1 in segs:
        n = max(1, round((s1 - s0) / w)); u = (s1 - s0) / n; V = [[] for _ in range(6)]; F = [[] for _ in range(6)]
        for i in range(n):
            k = i % 6; v, f = V[k], F[k]; b = len(v)
            for d, h in prof: v += [AX(axis, pos, face, d, s0 + i * u, z + h), AX(axis, pos, face, d, s0 + (i + 1) * u, z + h)]
            for j in range(len(prof) - 1): q = (b + 2 * j, b + 2 * j + 1, b + 2 * j + 3, b + 2 * j + 2); f.append(q if (axis == 'x') == (face > 0) else q[::-1])
        [mesh('cvt', v, f, m, smooth=60) for v, f, m in zip(V, F, cols) if v]; c, L = (s0 + s1) / 2, s1 - s0
        box('cvb', SZ(axis, .165 * s, L, .075 * s), AX(axis, pos, face, .0825 * s, c, z + .3225 * s), M['plain'], bevel=.006); cyl('cvr', .032 * s, L, AX(axis, pos, face, .022 * s, c, z + .024 * s), M['gold'], seg=12, rot=(90, 0, 0) if axis == 'x' else (0, 90, 0))


def column(x, y, z0, z1, r, M, cap=.46):
    """A round column painted like bound papyrus, opening into a flower at the top."""
    lathe('cb', [(0, 0), (r * 1.32, 0), (r * 1.32, .10), (r * 1.18, .14), (0, .14)], (x, y, z0), M['plain'], seg=36); h0, h1 = z0 + .14, z1 - .16 - cap; seg = 36; m = 7; v = []; f = []; uv = []; n = max(1, round(2 * math.pi * r / (h1 - h0) * 2 * 3)) / 3
    for j in range(m + 1):
        t = j / m; q = r * (.90 + .14 * math.sin(math.pi * min(1, t * 1.5 + .12)) - .16 * t)
        for i in range(seg + 1): a = 2 * math.pi * i / seg; v.append((x + q * math.cos(a), y + q * math.sin(a), h0 + (h1 - h0) * t)); uv.append((n * i / seg, t))
    for j in range(m):
        for i in range(seg): k = j * (seg + 1) + i; f.append((k, k + 1, k + seg + 2, k + seg + 1))
    b = len(v); P = [(.80, 0), (.84, .16), (.95, .36), (1.18, .58), (1.52, .80), (1.74, .94), (1.76, 1.0)]
    for d, h in P:
        for i in range(seg + 1): a = 2 * math.pi * i / seg; v.append((x + r * d * math.cos(a), y + r * d * math.sin(a), h1 + cap * h)); uv.append((n * 1.0 * i / seg, .004 + .150 * h))
    for j in range(len(P) - 1):
        for i in range(seg): k = b + j * (seg + 1) + i; f.append((k, k + 1, k + seg + 2, k + seg + 1))
    me = bpy.data.meshes.new('shaft'); me.from_pydata(v, [], f); l = me.uv_layers.new(name='UV0')
    for i, q in enumerate(me.loops): l.data[i].uv = uv[q.vertex_index]
    _finish(obj('shaft', me), M['reeds'], 'static', 0, None, 70); ring(r * .84, .05, h1 - .012, (x, y, 0), M['gold'], h=.028); lathe('capr', [(r * 1.70, -.028), (r * 1.79, -.018), (r * 1.79, .010), (0, .012)], (x, y, h1 + cap), M['gold'], seg=36); box('cab', (r * 1.7, r * 1.7, .158), (x, y, z1 - .076), M['signs'], bevel=0, grain=False)


def wings(axis, pos, a, z, span, M, face, kind='static', disc=None):
    """The winged sun: a gold disc with three rows of feathers either side. Returns its parts."""
    s = span / 2; r = disc or s * .20; P = []; T = lambda d, u, h: AX(axis, pos, face, d, a + u, z + h); rx = lambda t: (t, 0, 0) if axis == 'x' else (0, -t, 0)
    P.append(sphere('ws', r, T(.012, 0, 0), M['gold'], kind, seg=30, scale=(.30, 1, 1) if axis == 'x' else (1, .30, 1))); P.append(lathe('wr', [(r * 1.12, 0), (r * 1.26, 0), (r * 1.26, .012), (r * 1.12, .012)], T(.002, 0, 0), M['red'], kind, seg=36, rot=(0, 90 * face, 0) if axis == 'x' else (-90 * face, 0, 0)))
    for q in (-1, 1):
        for row, (n, L, dz, m) in enumerate(((15, .40, .02, M['lapis']), (12, .27, .055, M['teal']), (9, .16, .085, M['gold']))):
            for k in range(n):
                t = (k + .5) / n; u = q * (r * 1.05 + (s - r * 1.05) * t * (1 - .10 * row)); h = s * (.10 * math.sin(math.pi * t * .9) + dz); ln = s * L * (1 - .35 * t) * (.75 + .25 * math.sin(math.pi * t)); w = (s - r) / n * .90
                P.append(box('wf', SZ(axis, .010, w, ln), T(.006 + .005 * row, u, h - ln / 2), m, kind, bevel=.002, rot=rx((-q if face > 0 else q) * (-6 - 20 * t) * (1 if axis == 'x' else -1)), grain=False))
        for k in range(8):
            t = (k + .5) / 8; P.append(box('wt', SZ(axis, .021, (s - r) / 8 * 1.06, s * .045), T(.012, q * (r * .95 + (s - r * .95) * t), s * (.115 + .10 * math.sin(math.pi * t * .9))), M['red'], kind, bevel=.004, grain=False))
    return P


def gate(x, face, w, h, M, wing=1):
    """A doorway in an x wall: carved jambs, a lintel with the winged sun, a cornice over it."""
    for q in (-1, 1): box('gj', (.16, .295, h), (x + face * .08, q * (w + .1525), h / 2), M['signs'], bevel=0, grain=False); box('gje', (.165, .022, h), (x + face * .0825, q * (w + .011), h / 2), M['gold'], bevel=.003, grain=False)
    box('gl', (.20, 2 * w + .64, .36), (x + face * .10, 0, h + .18), M['plain'], bevel=.008); cornice('x', x + face * .05, -w - .34, w + .34, h + .36, M, face)
    if wing: wings('x', x + face * .20, 0, h + .19, 2 * w + .52, M, face, disc=.115)


def room(x0, x1, H, M, east=None, west=None, dado=.86):
    """Floor, star ceiling with painted beams, and four walls with the river running round them. east and west are (half width, height) of the doorways."""
    slab(x0, x1, -W3, W3, 0, M['floor']); slab(x0, x1, -W3, W3, H, M['stars'], up=False)
    wall('y', W3, x0, x1, 0, H, M['wall'], face=-1); wall('y', -W3, x0, x1, 0, H, M['wall'], face=1)
    for x, f, d in ((x1, -1, east), (x0, 1, west)): wall('x', x, -W3, W3, 0, H, M['wall'], [(-d[0], d[0], 0, d[1])] if d else (), face=f)
    for ax, p, a0, a1, f, d in (('y', W3, x0, x1, -1, None), ('y', -W3, x0, x1, 1, None), ('x', x1, -W3, W3, -1, east), ('x', x0, -W3, W3, 1, west)):
        g = [(-d[0] - .30, d[0] + .30)] if d else (); run(ax, p, a0, a1, .09, .18, .05, M['plain'], f, .012, g); cornice(ax, p, a0, a1, H - .36, M, f)


def river(x0, x1, z0, z1, M, east=None, west=None, off=0.0):
    """The painted river between two gold lines, all round a room."""
    per = (z1 - z0) * 8
    for ax, p, a0, a1, f, d, o in (('y', W3, x0, x1, -1, None, 0), ('y', -W3, x0, x1, 1, None, .37), ('x', x1, -W3, W3, -1, east, .12), ('x', x0, -W3, W3, 1, west, .62)):
        for i, (s0, s1) in enumerate([(a0, a1)] if not d else [(a0, -d[0] - .32), (d[0] + .32, a1)]):
            mural(ax, p, s0, s1, z0, z1, M['nile'], f, per, off + o + i * .5)
            for z in (z0 - .022, z1 + .022): run(ax, p, s0, s1, z, .044, .026, M['gold'], f, .006)


def dado(axis, pos, a0, a1, z0, z1, M, face):
    """Two rows of big diamonds along the foot of a wall (small ones would shimmer in a headset)."""
    w = a1 - a0; u = (z1 - z0) * 3; return plane('mural', w, z1 - z0, AX(axis, pos, face, .008, (a0 + a1) / 2, (z0 + z1) / 2), M['mat'], rot=ROT(axis, face), uv=(0, 0, w / u, 1 / 3))


def block(x0, x1, y0, y1, z, M, top=None, body=None, over=.05, t=.09):
    """A solid stone table with a flared top."""
    c = ((x0 + x1) / 2, (y0 + y1) / 2); w, d = x1 - x0, y1 - y0; box('bk', (w - 2 * over, d - 2 * over, z - t - .10), (*c, .10 + (z - t - .10) / 2), body or M['mat'], bevel=0, grain=False); box('bkf', (w - over, d - over, .10), (*c, .05), M['plain'], bevel=.010); box('bkt', (w, d, t), (*c, z - t / 2), top or M['plain'], bevel=.014); box('bkg', (w - over * 1.4, d - over * 1.4, .022), (*c, z - t - .011), M['gold'], bevel=.004)


def firebowl(i, x, y, M, h=1.0, power=26, r=.21):
    lathe('fb', [(0, 0), (.17, 0), (.17, .03), (.06, .07), (.028, .14), (.028, h - .10), (.05, h - .06), (.028, h - .02), (.05, h + .01), (r * .76, h + .07), (r, h + .15), (r * .93, h + .15), (r * .67, h + .09), (0, h + .07)], (x, y, 0), M['bronze'], seg=28); lathe('fc', [(0, h + .135), (r * .48, h + .130), (r * .88, h + .115)], (x, y, 0), M['coal'], seg=22)
    for k in range(3): a = k * 2.1 + i; empty(f'flame_b{i}{k}', (x + r * .26 * math.cos(a), y + r * .26 * math.sin(a), h + .145), size=.15 - .02 * k)
    lamp('POINT', (x, y, h + .60), (1, .60, .26), power, .10)


def reeds(x, y, z, n, h, M, seed=1, spread=.14):
    """A clump of papyrus: thin stems, each with a green mop on top."""
    r = random.Random(seed); P = [[], []]
    for i in range(n):
        a, d = r.uniform(0, 6.28), spread * math.sqrt(r.random()); L = h * r.uniform(.66, 1.0); lx, ly = r.uniform(-.13, .13), r.uniform(-.13, .13); bx, by = x + d * math.cos(a), y + d * math.sin(a); k = i % 2; mt = M['reed'] if k else M['reed2']; top = Vector((bx + lx * L, by + ly * L, z + L)); foot = Vector((bx, by, z)); dv = (top - foot); q = dv.to_track_quat('Z', 'Y').to_euler(); P[k].append(cyl('rs', .0075, dv.length, tuple((top + foot) / 2), mt, seg=6, rot=[math.degrees(e) for e in q], r2=.0045)); v = []; f = []
        for j in range(22):
            t = r.uniform(0, 6.28); e = r.uniform(-.15, 1.15); ln = h * r.uniform(.10, .15); dr = Vector((math.cos(t) * math.cos(e), math.sin(t) * math.cos(e), math.sin(e))); sd = dr.cross(Vector((0, 0, 1))).normalized() * .0042; m = top + dr * ln * .6 + Vector((0, 0, .008)); tip = top + dr * ln - Vector((0, 0, ln * .16 * math.cos(e))); b = len(v); v += [tuple(top - sd), tuple(top + sd), tuple(m + sd), tuple(tip), tuple(m - sd)]; f += [(b, b + 1, b + 2, b + 3, b + 4), (b + 4, b + 3, b + 2, b + 1, b)]
        P[k].append(mesh('rm', v, f, mt))
    for k in (0, 1):
        if P[k]: join('reed', P[k])


def bloom(x, y, z, s, M, mat, pad=1, seed=0):
    """A lotus flower on the water, with a leaf beside it."""
    P = []
    for n, tilt, L, o in ((8, 62, 1.0, 0), (7, 36, .92, .3), (5, 14, .80, .1)):
        for k in range(n): a = o + k * 2 * math.pi / n; t = rad(tilt); d = Vector((math.sin(t) * math.cos(a), math.sin(t) * math.sin(a), math.cos(t))); q = d.to_track_quat('Z', 'Y').to_euler(); P.append(sphere('pt', s * .5 * L, (x + d.x * s * .46 * L, y + d.y * s * .46 * L, z + .008 + d.z * s * .46 * L), mat, seg=8, scale=(.34, .15, 1))); P[-1].rotation_euler = q
    join('lotus', P); sphere('ptc', s * .13, (x, y, z + s * .24), M['gold'], seg=10, scale=(1, 1, .7))
    if pad: a = seed * 2.4; cyl('pad', s * .85, .006, (x + s * 1.25 * math.cos(a), y + s * 1.25 * math.sin(a), z + .004), M['green'], seg=22); cyl('pad', s * .6, .006, (x + s * 1.35 * math.cos(a + 2), y + s * 1.35 * math.sin(a + 2), z + .004), M['reed'], seg=20)


def king(x, y, rot, s, M, mat=None):
    """A seated stone king, hands on knees, 2 m tall at s = 1. Faces south (-y) at rot 0."""
    m = mat or M['plain']; g = M['gold']; T = Matrix.Translation((x, y, 0)) @ Matrix.Rotation(rad(rot), 4, 'Z') @ Matrix.Scale(s, 4); P = []; Q = []; B = lambda sz, at, r=(0, 0, 0), b=.03: P.append(box('kg', sz, at, m, bevel=b, rot=r, grain=False)); E = lambda r, at, sc: P.append(sphere('kg', r, at, m, seg=20, scale=sc))
    B((.86, 1.14, .14), (0, .02, .07), b=.02); B((.74, .62, .56), (0, .20, .42), b=.015); B((.74, .14, .52), (0, .46, .90), b=.03)
    for q in (-1, 1): B((.19, .20, .62), (q * .15, -.30, .43), (-3, 0, 0), .06); B((.18, .40, .10), (q * .15, -.38, .18), b=.04); B((.21, .58, .20), (q * .15, -.08, .76), b=.07); B((.13, .40, .11), (q * .245, -.09, .905), b=.045); B((.12, .16, .055), (q * .225, -.30, .895), b=.022); B((.135, .15, .52), (q * .325, .13, 1.12), (0, q * 5, 0), .055); E(.115, (q * .30, .14, 1.36), (1.05, .95, .85))
    B((.44, .27, .24), (0, .15, .92), b=.07); B((.54, .28, .40), (0, .15, 1.21), b=.09); B((.16, .16, .14), (0, .12, 1.45), b=.05); E(.155, (0, .08, 1.62), (.88, .98, 1.12)); B((.045, .05, .09), (0, -.072, 1.625), (8, 0, 0), .018); B((.095, .020, .022), (0, -.062, 1.545), b=.008); [E(.024, (q * .055, -.052, 1.650), (1.5, .6, .62)) for q in (-1, 1)]; B((.050, .055, .17), (0, -.055, 1.43), (6, 0, 0), .014)
    hood = [(-.15, 1.76), (-.08, 1.815), (.08, 1.815), (.15, 1.76), (.205, 1.63), (.265, 1.44), (.235, 1.40), (-.235, 1.40), (-.265, 1.44), (-.205, 1.63)]; o = extrude('kh', [(a, b) for a, b in hood], .17, (0, .165, 0), m, rot=(90, 0, 0), bevel=.03); P.append(o)
    for q in (-1, 1): P.append(extrude('kl', [(q * .10, 1.50), (q * .215, 1.50), (q * .19, 1.17), (q * .09, 1.17)][::q], .05, (0, -.015, 0), m, rot=(90, 0, 0), bevel=.012))
    Q.append(box('kb', (.31, .045, .040), (0, -.055, 1.735), g, bevel=.012, grain=False)); Q.append(box('ks', (.034, .06, .11), (0, -.085, 1.765), g, bevel=.012, grain=False)); Q.append(lathe('kc', [(.17, 0), (.285, -.055), (.285, -.075), (.17, -.02)], (0, .10, 1.42), g, seg=32)); Q[-1].scale = (1, .74, 1)
    for L in (P, Q): o = join('king', L); o.matrix_world = T @ o.matrix_world

