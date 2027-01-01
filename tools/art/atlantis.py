"""Set pieces for the Lost City of Atlantis: marble halls with mosaic in them, shells, corals, sea windows, and lamps like jellyfish."""
from airship import *; from airship import _finish
from mathutils import Matrix
import atlart; atlart.make()
from PIL import Image as _I
from viking import backcloth
SPRING, RISE, WH = 2.72, 1.35, 3.0        # the hall: where its curved ceiling starts, how far that rises, and half its width
def ring(r, d, z, at, mat, h=.03, seg=40, rot=(0, 0, 0), kind='static'): return lathe('ring', [(r - d, z), (r, z), (r, z + h), (r - d, z + h), (r - d, z)], at, mat, kind, seg, rot, 50)
def torus(R, r, at, mat, rot=(0, 0, 0), seg=40, n=10, kind='static'): return lathe('tor', [(R + r * math.cos(t), r * math.sin(t)) for t in [2 * math.pi * k / n for k in range(n + 1)]], at, mat, kind, seg, rot, 80)
FACE = lambda axis, face: {('y', -1): 0, ('x', 1): 90, ('y', 1): 180, ('x', -1): -90}[(axis, face)]


def mats():
    M = dict(marble=tex('genmarble', 1.9, tint=(.80, .785, .74), key='atlmarble', nor=.3), sea=tex('genmarble', 1.3, tint=(.235, .440, .450), key='atlsea', nor=.3), deep=tex('genmarble', 1.6, tint=(.085, .190, .250), key='atldeep', nor=.3), stone=tex('large_sandstone_blocks_01', 2.6, tint=(.53, .62, .60), key='atlstone', nor=.8), rock=tex('rock_wall_10', 1.3, tint=(.33, .43, .42), key='atlrock', nor=1.0), sand=tex('dense_sand', 1.6, tint=(.80, .745, .585), key='atlsand', nor=.7), dusk=tex('dense_sand', 2.2, tint=(.20, .29, .37), key='atldusk', nor=.8), rope=tex('rough_linen', .12, tint=(.62, .48, .28), key='atlrope'), wood=tex('fine_grained_wood', 1.3, tint=(.30, .19, .12), key='atlwood', nor=.5),
        gold=flat('atlgold', (.95, .66, .24), .24, 1.0), bronze=flat('atlbronze', (.46, .255, .105), .38, 1.0), verd=flat('atlverd', (.105, .300, .255), .55, .55), black=flat('atlblack', (.012, .022, .030), .6), navy=flat('atlnavy', (.020, .070, .135), .30), pearl=flat('atlpearl', (.90, .84, .80), .16, .10), shell=flat('atlshell', (.90, .60, .50), .30), coral=flat('atlcoral', (.82, .165, .095), .55), pink=flat('atlpink', (.86, .33, .38), .55), plum=flat('atlplum', (.36, .125, .42), .6), ochre=flat('atlochre', (.86, .50, .10), .6), cream=flat('atlcream', (.84, .74, .56), .6), teal=flat('atlteal', (.050, .42, .42), .5), kelp=flat('atlkelp', (.125, .245, .060), .55), olive=flat('atlolive', (.27, .29, .060), .55),
        glow=flat('atlglow', (.72, .96, 1), .4, 0, (.42, .90, 1), 3.2), warm=flat('atlwarm', (1, .86, .62), .5, 0, (1, .74, .42), 4.2), jelly=flat('atljelly', (.66, .90, .96), .12, 0, (.30, .78, .95), 1.1))
    for k, r_ in (('vault', .50), ('band', .42), ('canopy', .45), ('mural', .45), ('jar', .55), ('brain', .8), ('rib', .24), ('floor_hall', .22), ('floor_reef', .24), ('floor_dome', .22)): M[k] = picture('atl' + k, f'{G}/atl_{k}.jpg', r_)
    M['brass'] = M['gold']; return M


def sheet(name, v, f, uv, mat, smooth=None):
    """A mesh with its own picture coordinates, one for each corner point."""
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); l = me.uv_layers.new(name='UV0')
    for i, q in enumerate(me.loops): l.data[i].uv = uv[q.vertex_index]
    return _finish(obj(name, me), mat, 'static', 0, None, smooth)


def grid(nx, ny, flip=False): return [((a := j * (nx + 1) + i), a + 1, a + nx + 2, a + nx + 1)[::-1 if flip else 1] for j in range(ny) for i in range(nx)]


def arch(w, top, n=22, z0=0.0, k=1.0):
    """Outline of a round-headed opening, half width w, going up one side, over and down the other."""
    s = top - w * k; return [(w, z0)] + [(w * math.cos(math.pi * i / n), s + w * k * math.sin(math.pi * i / n)) for i in range(n + 1)] + [(-w, z0)]


def archwall(x, face, W, H, mat, w, top, d=.02, z0=0.0, uvz=None):
    """An end wall with a round-headed doorway through it. Its front is exactly at x."""
    A = arch(w, top, z0=z0); o = [(-W, z0), *[(p[0], p[1]) for p in A[::-1]], (W, z0), (W, H), (-W, H)]; return extrude('aw', o, d, (x - face * d / 2, 0, 0), mat, rot=(90, 0, 90), smooth=30)


def tunnel(x0, x1, w, top, mat, n=22):
    """The inside of a round-headed passage."""
    A = arch(w, top, n); v = [(x, p[0], p[1]) for x in (x0, x1) for p in A]; m = len(A); return _finish(mesh('tun', v, [(i, i + 1, m + i + 1, m + i) for i in range(m - 1)], mat), mat, 'static', 0, 'box', 40)


def archtrim(x, face, w, top, mat, t=.15, d=.05, z0=0.0):
    """A moulded frame round an arch, standing proud of the wall."""
    O = arch(w + t, top + t, z0=z0); I = arch(w, top, z0=z0); return extrude('at', O + I[::-1], d, (x + face * d / 2, 0, 0), mat, rot=(90, 0, 90), bevel=.006)


def fan(name, at, R, mat, rot=(0, 0, 0), half=66, n=9, bulge=.10, kind='static', r0=.06, edge=None, m=10, k=6, lift=.0):
    """A scallop shell, opening upward in its own xz plane and bulging towards -y. The hinge is at the origin."""
    v, f = [], []; N = n * k
    for j in range(m + 1):
        t = j / m; r = r0 + (R - r0) * t
        for i in range(N + 1):
            a = rad(-half + 2 * half * i / N); u = (i % k) / k; rib = math.sin(math.pi * u); s = abs(a) / rad(half); q = r * (1 - .10 * s ** 4) * (1 + .030 * rib * t * t); d = bulge * math.sin(math.pi * min(1, t * .88 + .10)) * (1 - s ** 3.0) + .075 * R * rib * t ** .7 + lift * t * t; v.append((q * math.sin(a), -d, q * math.cos(a)))
    o = _finish(mesh(name, v, grid(N, m), mat), mat, kind, 0, 'box', 50); P = [o, lathe('fk', [(0, -.5), (.75, -.42), (1, 0), (.75, .42), (0, .5)], (0, -.035 * R, .01), edge or mat, kind, 18, (0, 90, 0))]; P[1].scale = (.105 * R, .105 * R, .46 * R)
    o = join(name, P, kind, (0, 0, 0)); o.location = at; o.rotation_euler = [rad(q) for q in rot]; bpy.context.view_layer.update(); return o


def column(x, y, H, M, r=.145, mat='marble', shell=True, face=None):
    """A fluted column with a wave-curl capital."""
    n = 14; O = [(rr * math.cos(a), rr * math.sin(a)) for a, rr in [(2 * math.pi * i / (n * 6), r - .017 * abs(math.sin(math.pi * i / 6)) ** .6) for i in range(n * 6)]]; z0, z1 = .20, H - .30; extrude('cs', O, z1 - z0, (x, y, (z0 + z1) / 2), M[mat], smooth=42)
    box('cb', (r * 2.9, r * 2.9, .09), (x, y, .045), M[mat], bevel=.008, grain=False); lathe('cb', [(0, .09), (r * 1.34, .09), (r * 1.40, .115), (r * 1.34, .142), (r * 1.12, .150), (r * 1.10, .168), (r * 1.22, .180), (r * 1.20, .202), (0, .202)], (x, y, 0), M[mat], seg=32)
    lathe('cc', [(0, 0), (r * 1.02, 0), (r * 1.10, .012), (r * 1.02, .026), (r * 1.02, .050), (r * 1.20, .110), (r * 1.52, .200), (r * 1.50, .215), (0, .215)], (x, y, z1 - .001), M[mat], seg=32); ring(r * 1.10, .05, .026, (x, y, z1), M['gold'], .020, 32); box('ca', (r * 3.1, r * 3.1, .088), (x, y, H - .0445), M[mat], bevel=.010, grain=False)
    for a in (0, 90, 180, 270):
        if face is None or a in face: fan('cf', (x + math.sin(rad(a)) * r * 1.16, y - math.cos(rad(a)) * r * 1.16, z1 + .060), .135, M['gold'], (16, 0, a), 60, 7, .020, m=4, k=4)


def border(axis, pos, a0, a1, z, h, M, face, d=.012, gaps=(), ph=0.0):
    """A strip of mosaic with leaping dolphins, between two gold beads."""
    for s0, s1 in runs(a0, a1, gaps):
        L = s1 - s0; c = (s0 + s1) / 2; k = L / (h * 8); box('bdb', SZ(axis, d, L, h), AX(axis, pos, face, d / 2, c, z), M['navy'], bevel=0, grain=False); plane('bd', L - .002, h - .002, AX(axis, pos, face, d + .0016, c, z), M['band'], rot=(0, 0, FACE(axis, face)), uv=(ph, 0, ph + k, 1))
        for q in (-1, 1): box('be', SZ(axis, d + .016, L, .026), AX(axis, pos, face, (d + .016) / 2, c, z + q * (h / 2 + .006)), M['gold'], bevel=.006, grain=False)


def dado(axis, pos, a0, a1, M, face, gaps=(), h=.80, step=.9, mat='sea', cut=()):
    """Panels of sea-green marble along the bottom of a wall, with a white skirting and rail. The rail stops for anything in `cut`, such as a board that hangs down past it."""
    for s0, s1 in runs(a0, a1, [*gaps, *cut]): box('dr', SZ(axis, .052, s1 - s0, .060), AX(axis, pos, face, .026, (s0 + s1) / 2, h), M['marble'], bevel=.012, grain=False)
    for s0, s1 in runs(a0, a1, gaps):
        L = s1 - s0; c = (s0 + s1) / 2; box('ds', SZ(axis, .050, L, .15), AX(axis, pos, face, .025, c, .075), M['marble'], bevel=.008, grain=False); n = max(1, round(L / step)); w = L / n
        for i in range(n): box('dp', SZ(axis, .022, w - .10, h - .29), AX(axis, pos, face, .011, s0 + (i + .5) * w, (h + .12) / 2), M[mat], bevel=.009, grain=False)


def vault(x0, x1, M, W=WH, z0=SPRING, rise=RISE, n=40, m=6):
    """A barrel ceiling covered with one huge mosaic."""
    A = [(W * math.cos(math.pi * j / n), z0 + rise * math.sin(math.pi * j / n)) for j in range(n + 1)]; L = [0]
    for p, q in zip(A, A[1:]): L.append(L[-1] + math.hypot(q[0] - p[0], q[1] - p[1]))
    v = [(x0 + (x1 - x0) * i / m, *A[j]) for j in range(n + 1) for i in range(m + 1)]; return sheet('vlt', v, grid(m, n), [(i / m, L[j] / L[-1]) for j in range(n + 1) for i in range(m + 1)], M['vault'], 60)


def lunette(x, face, M, W=WH, z0=SPRING, rise=RISE, n=40, mat='marble'):
    """The half-moon above an end wall."""
    v = [(x, W * math.cos(math.pi * j / n), z0 + rise * math.sin(math.pi * j / n)) for j in range(n + 1)]; return _finish(mesh('lun', v, [tuple(range(n + 1))[::face]], M[mat]), M[mat], 'static', 0, 'box')

class Lump:
    """Gathers lots of little tubes and balls into one mesh. One object each would take for ever."""
    def __init__(s): s.v, s.f = [], []
    def limb(s, P, r, seg=6, r1=None, cap=True):
        P = [Vector(p) for p in P]; n = len(P); r1 = r if r1 is None else r1; k0 = len(s.v); up = None
        for i, p in enumerate(P):
            d = (P[min(n - 1, i + 1)] - P[max(0, i - 1)]).normalized(); a = up - d * up.dot(d) if up else (Vector((0, 0, 1)) if abs(d.z) < .9 else Vector((1, 0, 0))).cross(d); up = a.normalized(); b = d.cross(up); q = r + (r1 - r) * i / (n - 1); s.v += [tuple(p + up * (q * math.cos(2 * math.pi * k / seg)) + b * (q * math.sin(2 * math.pi * k / seg))) for k in range(seg)]
        s.f += [(k0 + i * seg + k, k0 + i * seg + (k + 1) % seg, k0 + (i + 1) * seg + (k + 1) % seg, k0 + (i + 1) * seg + k) for i in range(n - 1) for k in range(seg)]
        if cap: s.v.append(tuple(P[-1] + (P[-1] - P[-2]).normalized() * r1 * .7)); e = len(s.v) - 1; b0 = k0 + (n - 1) * seg; s.f += [(b0 + k, b0 + (k + 1) % seg, e) for k in range(seg)]
    def ball(s, c, r, n=6, m=4, sq=1.0):
        k0 = len(s.v); s.v += [(c[0], c[1], c[2] - r * sq)] + [(c[0] + r * math.sin(math.pi * j / m) * math.cos(2 * math.pi * i / n), c[1] + r * math.sin(math.pi * j / m) * math.sin(2 * math.pi * i / n), c[2] - r * sq * math.cos(math.pi * j / m)) for j in range(1, m) for i in range(n)] + [(c[0], c[1], c[2] + r * sq)]; R = lambda j, i: k0 + 1 + (j - 1) * n + i % n; e = len(s.v) - 1
        s.f += [(k0, R(1, i + 1), R(1, i)) for i in range(n)] + [(R(j, i), R(j, i + 1), R(j + 1, i + 1), R(j + 1, i)) for j in range(1, m - 1) for i in range(n)] + [(R(m - 1, i), R(m - 1, i + 1), e) for i in range(n)]
    def done(s, name, mat, kind='static', smooth=50): return _finish(mesh(name, s.v, s.f, mat), mat, kind, 0, 'box', smooth)


def seawindow(axis, pos, a, z, r, M, face, d=.30, bolts=10, plate=True):
    """A round bronze window. The wall needs a square hole 2(r+.10) across here; this fills the corners in."""
    R = r + .10; Q = (axis == 'x'); rot = (90, 0, 90) if Q else (90, 0, 0); c = lambda e, da=0, dz=0: AX(axis, pos, face, e, a + da, z + dz); lay = (0, 90, 0) if Q else (90, 0, 0)
    if plate: extrude('wp', [(-R, -R), (R, -R), (R, R), (-R, R)], .02, c(-.010), M['marble'], rot=rot, holes=[circle(r + .03, 48)], smooth=30)
    lathe('wt', [(r + .03, -d / 2), (r + .03, d / 2)], c(-d / 2), M['bronze'], seg=48, rot=lay)
    s = -face if Q else face; lathe('wr', [(r, 0), (r, .030), (r + .018, .046), (r + .085, .046), (r + .115, .020), (r + .115, 0)], c(0), M['bronze'], seg=48, rot=(0, 90 * face, 0) if Q else (-90 * face, 0, 0), smooth=50)
    for i in range(bolts): t = 2 * math.pi * (i + .5) / bolts; sphere('wb', .019, c(.046, (r + .052) * math.cos(t), (r + .052) * math.sin(t)), M['gold'], seg=10)
    for t in ((0, 90) if r > .45 else (0,)): box('wm', SZ(axis, .030, 2 * r + .04, .026) if t == 0 else SZ(axis, .030, .026, 2 * r + .04), c(-.06 - .001 * (t > 0)), M['bronze'], bevel=.006, grain=False)
    torus(r * .42, .013, c(-.060), M['bronze'], lay, 30, 8)


def jelly(x, y, top, z, M, s=1.0, power=18, col=(.62, .92, 1), warm=True):
    """A hanging lamp like a jellyfish: a glass bell with a warm light in it, and trailing arms."""
    r = .17 * s; cyl('jc', .006, top - z - r * .9, (x, y, (top + z + r * .9) / 2), M['gold'], seg=8); lathe('jr', [(0, .030), (.045, .026), (.055, 0), (0, 0)], (x, y, top - .030), M['gold'], seg=18); B = [(r * 1.00 * math.sin(t) * (1 + .05 * math.sin(t) ** 6), r * .92 * math.cos(t)) for t in [math.pi * .56 * i / 10 for i in range(11)]]; lathe('jb', B + [(p[0] * .93, p[1] - .010) for p in B[::-1]], (x, y, z), M['jelly'], seg=32, smooth=80); torus(r * 1.02, .011 * s, (x, y, z - r * .18), M['gold'], seg=36, n=8); sphere('jg', r * .42, (x, y, z + r * .10), M['warm'], seg=18); lathe('jk', [(0, r * 1.05), (r * .22, r * .98), (r * .30, r * .86), (0, r * .86)], (x, y, z), M['gold'], seg=18); R = random.Random(int(x * 31 + y * 7 + 99)); A_ = [Lump(), Lump()]
    for i in range(9): a = 2 * math.pi * i / 9; L = R.uniform(.24, .40) * s; q = r * .86; A_[i % 3 == 0].limb([(x + (q + .020 * math.sin(k * 1.9 + i) * k * .5) * math.cos(a + .10 * math.sin(k + i)), y + (q + .020 * math.sin(k * 1.9 + i) * k * .5) * math.sin(a + .10 * math.sin(k + i)), z - r * .18 - L * k / 5) for k in range(6)], .0060 * s, 6, .0030 * s)
    A_[0].done('ja', M['pearl']); A_[1].done('ja', M['coral']); lamp('POINT', (x, y, z - r - .12), (1, .86, .66) if warm else col, power, .12)


def jar(x, y, h, M, rot=0, lean=None):
    """A big-bellied sea jar with an octopus painted on it."""
    P = [(.0, 0), (.20, 0), (.215, .03), (.30, .22), (.385, .46), (.395, .60), (.335, .78), (.215, .895), (.185, .925), (.205, .965), (.240, .985), (.235, 1.0), (.195, .995), (.170, .93), (.0, .90)]; n = 40; v, uv = [], []
    for k, (r, z) in enumerate(P):
        for i in range(n + 1): a = 2 * math.pi * i / n + rad(rot); v.append((x + r * h * math.cos(a), y + r * h * math.sin(a), z * h)); uv.append((i / n, min(1, max(0, (z - .03) / .87)) if k < 9 else .01))
    sheet('jar', v, grid(n, len(P) - 1), uv, M['jar'], 60)
    for s in (-1, 1): a = rad(rot + 90 * s); c, k = math.cos(a), math.sin(a); tube('jh', [(x + h * q * c, y + h * q * k, h * z) for q, z in ((.325, .80), (.40, .90), (.36, .985), (.245, .955), (.20, .925))], h * .026, M['ochre'], seg=2)


# ---- things that grow
def branch(x, y, z, h, M, mat='coral', seed=1, spread=.55, n=4, depth=3, r=None, lean=(0, 0), flatten=None, knob=True):
    """A branching coral. With `flatten` (an angle) it grows in one plane, like a sea fan."""
    R = random.Random(seed); O = Lump(); fl = None if flatten is None else (math.cos(rad(flatten)), math.sin(rad(flatten)))
    def grow(p, d, L, r, k):
        side = [R.uniform(-.22, .22) * L for _ in range(2)]; q = [p[i] + d[i] * L for i in range(3)]; m = [(p[i] + q[i]) / 2 + (side[i] * .4 if i < 2 and fl is None else 0) for i in range(3)]; O.limb([p, m, q], r * 1.12, 6, r * .88, cap=k == 0); (O.ball(q, r * 1.22) if knob and k == 0 else None)
        if k:
            c = R.choice((2, 2, 3)) if k > 1 else 2
            for i in range(c):
                t = (i - (c - 1) / 2) * spread * R.uniform(.8, 1.3) + R.uniform(-.12, .12)
                if fl: b = math.atan2(d[2], d[0] * fl[0] + d[1] * fl[1]) - t; e = (math.cos(b) * fl[0], math.cos(b) * fl[1], math.sin(b))
                else: w = R.uniform(0, 6.28) if i == 0 else w + 6.28 / c; s = spread * R.uniform(.55, 1.0); e = [d[0] + s * math.cos(w), d[1] + s * math.sin(w), d[2] * 1.0 + .10]; l = math.sqrt(sum(v * v for v in e)); e = [v / l for v in e]
                grow(q, e, L * R.uniform(.66, .86), r * .76, k - 1)
    w = 0; r = r or h * .060
    for i in range(n): a = 2 * math.pi * i / n + R.uniform(-.3, .3); s = spread * .7 if n > 1 else .05; d = (s * math.cos(a) + lean[0], s * math.sin(a) + lean[1], 1) if not fl else ((i - (n - 1) / 2) * .55 * fl[0], (i - (n - 1) / 2) * .55 * fl[1], 1); l = math.sqrt(sum(v * v for v in d)); grow([x, y, z - r], [v / l for v in d], h * .38, r, depth - 1)
    return O.done('coral', M[mat])


def braincoral(x, y, z, r, M, sq=.72, seed=0):
    n, m = 30, 10; v, uv = [], []; R = random.Random(seed); ph = R.uniform(0, 6)
    for j in range(m + 1):
        t = math.pi / 2 * j / m * 1.15 - .24
        for i in range(n + 1): a = 2 * math.pi * i / n; q = r * (1 + .06 * math.sin(3 * a + ph) + .04 * math.sin(5 * a + 2 * ph)); v.append((x + q * math.cos(a) * math.cos(t), y + q * math.sin(a) * math.cos(t), z + r * sq * math.sin(t))); uv.append((i / n * max(1, round(r * 5)), t / 1.6 * max(1, round(r * 5)) * .30))
    return sheet('brn', v, grid(n, m), uv, M['brain'], 60)


def tubes(x, y, z, M, mat='plum', n=7, h=.5, r=.045, seed=1):
    """Tall hollow sponges standing in a bunch."""
    R = random.Random(seed)
    for i in range(n): a = R.uniform(0, 6.28); q = r * 2.4 * math.sqrt(i / n) * 1.5; L = h * R.uniform(.45, 1); k = r * R.uniform(.75, 1.15); o = lathe('tb', [(k * .62, 0), (k * .80, L * .3), (k, L * .8), (k * 1.10, L * .97), (k * 1.02, L), (k * .74, L * .985), (k * .66, L * .80), (0, L * .72)], (x + q * math.cos(a), y + q * math.sin(a), z), M[mat], seg=16, rot=(R.uniform(-9, 9) - 30 * q * math.sin(a), R.uniform(-9, 9) + 30 * q * math.cos(a), 0), smooth=60)


def anemone(x, y, z, r, M, mat='pink', tip='cream', n=34, seed=1, h=.16):
    R = random.Random(seed); O, E_ = Lump(), Lump(); lathe('an', [(r * .75, 0), (r * .85, h * .3), (r * .70, h * .5), (0, h * .55)], (x, y, z), M[mat], seg=18)
    for i in range(n): a = i * 2.399; q = r * .78 * math.sqrt((i + .5) / n); L = h * R.uniform(.8, 1.2); k = .6 + 1.3 * q / r; w = R.uniform(-.3, .3); P = [(x + q * math.cos(a) * s + w * .02 * t, y + q * math.sin(a) * s + w * .02 * t, z + h * .5 + L * t) for s, t in ((1, 0), (1 + .25 * k * .5, .5), (1 + .45 * k, .95))]; O.limb(P, .0095 * r / .12, 5); E_.ball(P[-1], .0135 * r / .12)
    E_.done('anp', M[tip]); return O.done('anem', M[mat])


def kelp(x, y, z, h, M, mat='kelp', seed=1, w=.10, lean=.10):
    """A long ribbon of weed with leaves on both sides."""
    R = random.Random(seed); n = max(8, int(h * 7)); ph = R.uniform(0, 6.28); az = R.uniform(0, 6.28); c, s = math.cos(az), math.sin(az); P = [(x + lean * h * (i / n) ** 2 * c + .05 * h * math.sin(i * .8 + ph) * (i / n) * s, y + lean * h * (i / n) ** 2 * s + .05 * h * math.sin(i * .8 + ph) * (i / n) * c, z + h * i / n) for i in range(n + 1)]; O = Lump(); O.limb(P, .012, 5, .005); v, f = [], []
    for i in range(1, n + 1):
        for q in (0, 1):
            a = i * 2.2 + q * math.pi + ph; L = w * R.uniform(1.5, 2.5) * (1 - .35 * i / n); dx, dy = math.cos(a), math.sin(a); k = len(v); b = P[i]; up = L * .55
            for t, ww in ((0, .12), (.45, 1), (1, .05)): W_ = w * .26 * ww; e = .012 * math.sin(t * 9 + i); v += [(b[0] + dx * L * t - dy * W_, b[1] + dy * L * t + dx * W_, b[2] + up * t - .16 * L * t * t + e), (b[0] + dx * L * t + dy * W_, b[1] + dy * L * t - dx * W_, b[2] + up * t - .16 * L * t * t - e)]
            f += [(k + 2 * t, k + 2 * t + 1, k + 2 * t + 3, k + 2 * t + 2) for t in range(2)]; f += [(k + 2 * t + 2, k + 2 * t + 3, k + 2 * t + 1, k + 2 * t) for t in range(2)]
    k = len(O.v); O.v += v; O.f += [tuple(i + k for i in q) for q in f]; return O.done('kelp', M[mat])


def starfish(x, y, z, r, M, mat='coral', rot=0, tilt=(0, 0)):
    v = [(0, 0, r * .26)]; n = 10
    for i in range(n): a = 2 * math.pi * i / n; q = r if i % 2 == 0 else r * .40; v += [(q * math.cos(a), q * math.sin(a), .004), (q * .52 * math.cos(a), q * .52 * math.sin(a), r * (.20 if i % 2 == 0 else .10))]
    f = [(0, 2 + 2 * i, 2 + 2 * ((i + 1) % n)) for i in range(n)] + [(2 + 2 * i, 1 + 2 * i, 1 + 2 * ((i + 1) % n), 2 + 2 * ((i + 1) % n)) for i in range(n)]; o = _finish(mesh('sf', v, f, M[mat]), M[mat], 'static', 0, 'box', 60); o.location = (x, y, z); o.rotation_euler = (rad(tilt[0]), rad(tilt[1]), rad(rot)); return o


def clump(x, y, z, M, seed=1, s=1.0, kind=None):
    """A handful of different corals growing together."""
    R = random.Random(seed); K = ['coral', 'pink', 'ochre', 'plum', 'cream', 'teal']; R.shuffle(K); braincoral(x, y, z - .04, .24 * s, M, seed=seed); branch(x + .26 * s, y + .12 * s, z, .52 * s, M, K[0], seed, depth=3, n=3); tubes(x - .28 * s, y + .10 * s, z - .02, M, K[1], 6, .44 * s, .042 * s, seed); anemone(x + .06 * s, y - .30 * s, z, .11 * s, M, K[2], K[3], 24, seed)
    branch(x - .12 * s, y + .34 * s, z, .62 * s, M, K[4], seed + 7, .46, 3, 4, .020 * s, flatten=R.uniform(-30, 30), knob=False)


def boulder(x, y, z, s, M, rot=0, seed=1, mat='rock', sq=.62, n=26):
    """A lump of rock, lumpy on purpose, flat underneath."""
    from mathutils import noise as nz; v = []; m = n // 2
    for j in range(m + 1):
        t = math.pi * (j / m - .5)
        for i in range(n): a = 2 * math.pi * i / n; d = Vector((math.cos(a) * math.cos(t), math.sin(a) * math.cos(t), math.sin(t))); q = s * (1 + .34 * nz.noise(d * 1.5 + Vector((seed * 3.1, 0, 0))) + .15 * nz.noise(d * 3.6 + Vector((0, seed * 2.3, 0))) + .05 * nz.noise(d * 9)); v.append((x + q * d.x, y + q * d.y, z + max(-.06, q * d.z * sq)))
    return _finish(mesh('bld', v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m) for i in range(n)], M[mat]), M[mat], 'static', 0, 'box', 50)


def seabed(x0, x1, y0, y1, z, M, mat='sand', amp=.10, n=None, seed=3.0, calm=None):
    """Rippled sand."""
    from mathutils import noise as nz; nx, ny = n or (max(8, int((x1 - x0) * 5)), max(8, int((y1 - y0) * 5))); v = []
    for j in range(ny + 1):
        for i in range(nx + 1): x, y = x0 + (x1 - x0) * i / nx, y0 + (y1 - y0) * j / ny; h = amp * nz.noise(Vector((x * .55, y * .55, seed))) + amp * .22 * math.sin(x * 7 + 3 * nz.noise(Vector((x, y, seed)))) ; v.append((x, y, z + h * (calm(x, y) if calm else 1)))
    return _finish(mesh('bed', v, grid(nx, ny), M[mat]), M[mat], 'static', 0, 'box', 70)


def panorama(name, pic, cx, cy, r, a0, a1, z0, z1, n=40, u0=None, u1=None):
    """A piece of painted sea standing round (cx, cy). Angles in degrees round from +x."""
    u0 = a1 / 360 if u0 is None else u0; u1 = a0 / 360 if u1 is None else u1; v, uv = [], []
    for z, w in ((z0, 0), (z1, 1)):
        for i in range(n + 1): t = i / n; a = rad(a1 + (a0 - a1) * t); v.append((cx + r * math.cos(a), cy + r * math.sin(a), z)); uv.append((u0 + (u1 - u0) * t, w))
    return backcloth(name, v, grid(n, 1), uv, picture('atl' + pic, f'{G}/atl_{pic}.jpg', 1))


def hoop(x, W, z0, z1, rise, M, w=.075, d=.085, n=26, mat='verd'):
    """A bronze rib of a glass tunnel: up one side, over in a flat curve, down the other."""
    C = lambda W_, r_: [(W_, z0), (W_, z1)] + [(W_ * math.cos(math.pi * i / n), z1 + r_ * math.sin(math.pi * i / n)) for i in range(1, n)] + [(-W_, z1), (-W_, z0)]
    return extrude('hp', C(W, rise) + C(W - d, rise - d)[::-1], w, (x, 0, 0), M[mat], rot=(90, 0, 90), bevel=.008)


def marbletable(x, y, w, d, top, M, rot=0, legs=.74):
    """A white marble table on two curved legs with a gold shell on each."""
    c, s = math.cos(rad(rot)), math.sin(rad(rot)); k = (top - .08) / .68; box('tt', (w, d, .060), (x, y, top - .030), M['marble'], bevel=.016, rot=(0, 0, rot), grain=False); box('tg', (w - .06, d - .06, .022), (x, y, top - .070), M['gold'], bevel=.006, rot=(0, 0, rot), grain=False); h = d / .88
    S_ = [(p * h, q * k) for p, q in ((-.40, 0), (.40, 0), (.40, .07), (.30, .10), (.20, .22), (.19, .42), (.27, .56), (.38, .62), (.38, .68), (-.38, .68), (-.38, .62), (-.27, .56), (-.19, .42), (-.20, .22), (-.30, .10), (-.40, .07))]
    for q in (-1, 1): X, Y = x + q * w * legs / 2 * c, y + q * w * legs / 2 * s; extrude('tl', S_, .11, (X, Y, .0005), M['marble'], rot=(90, 0, 90 + rot), bevel=.010); [fan('ts', (X + e * .060 * c, Y + e * .060 * s, .27 * k), .16, M['gold'], (0, 0, 90 * e + rot), 62, 7, .02, m=4, k=4) for e in (-1, 1)]


def clam(x, y, z, r, M, rot=0, gape=48, mat='cream', pearl=.20):
    """A giant clam, open, with a pearl in it. Each half is a real shell with a thickness, pearly on the inside."""
    c, s = math.sin(rad(rot)), -math.cos(rad(rot)); at = lambda h: (x - c * r * .55, y - s * r * .55, z + h * r)
    for up in (0, 1):
        o = fan('cl', at(.20 + lift / r if up else .16), r, M[mat], (82 - gape * up, 0, rot), 78, 7, .26 * r / .42, k=7, m=9)
        if up: o.data.transform(Matrix.Scale(-1, 4, (0, 1, 0))); o.data.flip_normals()
        o.data.materials.clear(); o.data.materials.append(M[mat]); o.data.materials.append(M['pearl']); [setattr(q, 'material_index', 0) for q in o.data.polygons]
        bpy.ops.object.select_all(action='DESELECT'); bpy.context.view_layer.objects.active = o; o.select_set(True); m = o.modifiers.new('s', 'SOLIDIFY'); m.thickness = .030 * r; m.offset = -1; m.material_offset = 1; m.use_even_offset = False; bpy.ops.object.modifier_apply(modifier='s')
        if not up: bpy.context.view_layer.update(); lift = z - .003 - min((o.matrix_world @ v.co).z for v in o.data.vertices); o.location.z += lift  # its belly rests on the floor
    sphere('ch', r * .13, (x - c * r * .55, y - s * r * .55, z + .19 * r + lift), M[mat], seg=20, scale=(1, 1, .8))
    if pearl: sphere('cp', r * pearl, (x + c * r * .05, y + s * r * .05, z + r * (.085 + pearl)), M['pearl'], seg=24)


# ---- scenery outside the glass: no baked light. Each corner carries its own colour, with the blue of the water getting thicker further off
TINT = dict(atlsand=(.86, .78, .58), atldusk=(.10, .17, .25), atlrock=(.20, .27, .25), atlstone=(.44, .54, .52), atlmarble=(.80, .78, .72), atlbrain=(.80, .50, .24), atlsea=(.20, .40, .41))
LIN = lambda c: tuple((v / 255) ** 2.2 for v in c)
def mark(): return set(bpy.data.objects)
def garden(name, since, away, fog=((30, 104, 134), (72, 172, 192)), thick=.085, sun=(.28, -.18, .94), day=(.92, 1.0, .96), sky=.46, ripple=1.0, zfog=(-1, 7), base=.62, halves=False):
    """Turn everything made since `mark()` into one piece of painted scenery. `away(x, y)` is how far a point is from the nearest glass. The fourth colour is how much the rippling light shows there."""
    objs = [o for o in bpy.data.objects if o not in since and o.type == 'MESH']; bpy.context.view_layer.update(); S_ = Vector(sun).normalized(); f0, f1 = np.array(LIN(fog[0])), np.array(LIN(fog[1])); day = np.array(day); G_ = {}
    for o in objs:
        me = o.data; m = me.materials[0]; br = m.name.startswith('atlbrain'); c = TINT.get(m.name.split('.')[0]) or tuple(next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Base Color'].default_value)[:3]; mw = o.matrix_world; P = np.array([mw @ v.co for v in me.vertices]); N = np.array([mw.to_3x3() @ v.normal for v in me.vertices]); L = np.linalg.norm(N, axis=1); thin = L < .5; N[thin] = (0, 0, .6); L[thin] = 1; N /= L[:, None]; z0, z1 = P[:, 2].min(), P[:, 2].max(); big = max(o.dimensions) > 8
        ao = 1 if big else base + (1 - base) * np.clip((P[:, 2] - z0) / max(.15, min(.6, z1 - z0)), 0, 1); lit = (sky * (.55 + .45 * N[:, 2]) + .80 * np.clip(N @ np.array(S_), 0, None)) * ao; lit[thin] = .75 * (ao if big else ao[thin]); col = np.array(c)[None] * lit[:, None] * day; d = np.array([away(p[0], p[1]) for p in P]); k = 1 - np.exp(-np.clip(d, 0, None) * thick); t = np.clip((P[:, 2] - zfog[0]) / (zfog[1] - zfog[0]), 0, 1)[:, None]; F = f0 * (1 - t) + f1 * t; grain = .80; col = col / grain * (1 - k[:, None]) + F / grain * k[:, None]; A_ = np.clip(ripple * np.clip(N[:, 2] * 1.3 - .1, 0, 1) * np.exp(-d * .16), 0, 1); rgba = np.concatenate([np.clip(col, 0, 1), A_[:, None]], 1).astype('f4')
        at = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', rgba.ravel()); me.color_attributes.active_color = at; me.materials.clear(); me.materials.append(picture('atlgrainb' if br else 'atlgrain', f"{G}/atl_{'braingrain' if br else 'detail'}.jpg", 1)); G_.setdefault(('b' if br else '') + (('n' if P[:, 1].mean() > 0 else 's') if halves else ''), []).append(o)
    for k, L in G_.items():
        o = join(name + k, L, 'dyn'); set_origin(o, (0, 0, 0)); o['unlit'] = 1; o['nobake'] = 1; o['tinted'] = 1; o.visible_shadow = o.visible_diffuse = o.visible_glossy = False; print(name + k, 'tris', tris(o))


def facade(x, s, M, W=4.3, H=4.55, hole=2.58, z1=2.34, rise=1.12):
    """The outside of one of the city's buildings, seen from the glass corridor that runs into it."""
    n = 24; I = [(-hole, -.6), (-hole, z1)] + [(hole * math.cos(math.pi * i / n), z1 + rise * math.sin(math.pi * i / n)) for i in range(n - 1, 0, -1)] + [(hole, z1), (hole, -.6)]; extrude('fc', [(-W, -.6), *I, (W, -.6), (W, H), (-W, H)], .02, (x - s * .01, 0, 0), M['stone'], rot=(90, 0, 90), smooth=30); R = W - .5
    box('fe', (.46, 2 * W + .36, .24), (x + s * .05, 0, H + .02), M['marble'], bevel=.03, grain=False); box('fe', (.34, 2 * W + .16, .12), (x + s * .04, 0, H - .15), M['gold'], bevel=.02, grain=False); v = [(x + s * .02, 0, H + .1)] + [(x + s * .02, R * math.cos(math.pi * i / 40), H + .1 + R * .78 * math.sin(math.pi * i / 40)) for i in range(41)]; _finish(mesh('fp', v, [(0, i + 1, i + 2)[::s] for i in range(40)], M['sea']), M['sea'], 'static', 0, 'box')
    O = lambda r: [(r * math.cos(math.pi * i / 40), H + .1 + r * .78 * math.sin(math.pi * i / 40)) for i in range(41)]; extrude('fr', O(R + .16) + O(R - .16)[::-1], .30, (x + s * .06, 0, 0), M['marble'], rot=(90, 0, 90), bevel=.02); fan('fs', (x + s * .03, 0, H + .22), R * .68, M['cream'], (0, 0, 90 * s), 78, 13, .16, edge=M['gold'], m=10, k=5)
    for q in (-1, 1): y = q * (W - .42); box('fq', (.20, .52, H - .2), (x + s * .10, y, (H - .6) / 2), M['marble'], bevel=.02, grain=False); [box('fq', (.28, .66, h), (x + s * .12, y, z), M['marble'], bevel=.02, grain=False) for z, h in ((.05, .5), (H - .28, .16))]; fan('fq', (x + s * .213, y, H - .86), .24, M['gold'], (0, 0, 90 * s), 66, 9, .03, m=5, k=4)


# ---- the sleeping city
def tower(x, y, z0, top, r, M, kind, c1, c2, seed=0, lit=None, eye=(-15.35, 0)):
    """One of the city's buildings, standing on z0. Its windows are put into the list `lit`, for the game to switch on at the end."""
    R = random.Random(seed); H = top - z0; az = math.atan2(eye[1] - y, eye[0] - x); C = lambda n, prof, m, rot=0: lathe('tw', prof, (x, y, z0), M[m], seg=n, rot=(0, 0, rot), smooth=45 if n > 8 else 20)
    def windows(q, zs, n, w, h, flatside=None):
        for zz in zs:
            for i in range(n):
                a = az + (i - (n - 1) / 2) * (2.2 / max(n, 2.2)) if flatside is None else None; px, py, na = (x + q * math.cos(a), y + q * math.sin(a), a) if flatside is None else (x + q * math.cos(flatside) - (i - (n - 1) / 2) * w * 2.6 * math.sin(flatside), y + q * math.sin(flatside) + (i - (n - 1) / 2) * w * 2.6 * math.cos(flatside), flatside); lit.append((px, py, z0 + zz, na, w, h))
    if kind == 0:          # a round tower under a dome
        n = max(1, round(H / (r * 3.2))); P = [(r * 1.10, 0), (r * 1.10, r * .3), (r, r * .36)]
        for i in range(n): zt = H * (i + 1) / n; rr = r * (1 - .10 * i); P += [(rr, H * i / n + r * .36), (rr * .985, zt - r * .26), (rr * 1.13, zt - r * .18), (rr * 1.13, zt)]
        C(20, P + [(0, H)], c1); k = r * (1 - .10 * (n - 1)); C(20, [(k * 1.02, H), (k * 1.04, H + k * .14)] + [(k * .98 * math.cos(t), H + k * .14 + k * 1.05 * math.sin(t)) for t in [math.pi / 2 * i / 7 for i in range(8)]], c2); C(8, [(k * .07, H + k * 1.15), (k * .05, H + k * 1.6), (0, H + k * 1.95)], 'gold'); windows(r * 1.012, [H * (i + .38) / n + r * .1 for i in range(n)] + [H * (i + .38) / n + r * 1.15 for i in range(n)] if H / n > r * 2.4 else [H * (i + .42) / n for i in range(n)], 3, r * .26, r * .62)
    elif kind == 1:        # square steps, like a wedding cake
        n = 3; zz = 0
        for i in range(n):
            q = r * (1.25 - .30 * i); h = H * (.46, .32, .22)[i]; face = round((az) / (math.pi / 2)) * math.pi / 2; box('tw', (2 * q, 2 * q, h), (x, y, z0 + zz + h / 2), M[c1], bevel=0, grain=False); box('tw', (2 * q + .24 * r, 2 * q + .24 * r, .12 * r), (x, y, z0 + zz + h), M['marble'], bevel=0, grain=False); m = max(2, int(q / (r * .30)))
            [windows(q + .03, [zz + h * v for v in ((.25, .62) if h > r * 1.6 else (.35,))], m, r * .17, min(h * .26, r * .46), f) for f in {face, round((az + .7) / (math.pi / 2)) * math.pi / 2, round((az - .7) / (math.pi / 2)) * math.pi / 2}]; zz += h
        C(18, [(r * .50, H)] + [(r * .50 * math.cos(t), H + r * .62 * math.sin(t)) for t in [math.pi / 2 * i / 6 for i in range(7)]], c2)
    elif kind == 2:        # a slender spire
        C(12, [(r * 1.15, 0), (r * 1.15, r * .4), (r, r * .5), (r * .86, H * .70), (r * 1.12, H * .715), (r * 1.12, H * .735), (r * .80, H * .75), (0, H * 1.10)], c1); C(12, [(r * .815, H * .751), (r * .02, H * 1.115), (0, H * 1.12)], c2); windows(r * .99, [H * v for v in (.16, .34, .52)], 2, r * .24, r * .62)
    else:                  # a temple with a row of columns
        w, d = r * 2.1, r * 1.5; rot = math.degrees(az) + 90; c, s = math.cos(rad(rot)), math.sin(rad(rot)); L = lambda p, q, zz: (x + p * c - q * s, y + p * s + q * c, z0 + zz); box('tw', (2 * w, 2 * d, H * .16), L(0, 0, H * .08), M['marble'], bevel=0, rot=(0, 0, rot), grain=False); box('tw', (2 * w * .80, 2 * d * .76, H * .56), L(0, 0, H * .44), M[c1], bevel=0, rot=(0, 0, rot), grain=False); box('tw', (2 * w * .98, 2 * d * .98, H * .10), L(0, 0, H * .77), M['marble'], bevel=0, rot=(0, 0, rot), grain=False)
        for i in range(6): p = L((i - 2.5) * w * .36, -d * .88, H * .16); lathe('tw', [(r * .13, 0), (r * .11, H * .56)], p, M['marble'], seg=10, smooth=60)
        v = [L(p, q, zz) for q in (-d * .98, d * .98) for p, zz in ((-w * .98, H * .82), (w * .98, H * .82), (0, H * 1.10))]; mesh('tw', v, [(0, 1, 2), (5, 4, 3), (0, 2, 5, 3), (2, 1, 4, 5), (1, 0, 3, 4)], M[c2]); [lit.append((*L((i - 2) * w * .36, -d * .765, H * .22), rad(rot - 90), r * .22, H * .36)) for i in range(5)]


def panes(name, W_, mat):
    """Lit windows: round-topped panes just in front of the walls."""
    v, f = [], []
    for x, y, z, a, w, h in W_:
        c, s = math.cos(a), math.sin(a); k = len(v); P = [(-w / 2, 0), (w / 2, 0), (w / 2, h * .7), (w * .30, h * .92), (0, h), (-w * .30, h * .92), (-w / 2, h * .7)]; v += [(x + .05 * c - p * s, y + .05 * s + p * c, z + q) for p, q in P]; f.append(tuple(range(k, k + 7)))
    return backcloth(name, v, f, [(0, 0)] * len(v), mat)
