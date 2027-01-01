"""Everything Dinosaur Island's three rooms share: painted boards and fern paper, tall windows, bones of all sizes, bamboo, lamps and nests."""
import sys
from dinos import *
from parts import *
from santa import place, taper
from viking import backcloth
from mus import tube
from jungle import piece, plants, vine
W3 = 3.0
def E3(v): return Vector(v)


def mats():
    M = dict(wood=tex('fine_grained_wood', 1.4, tint=(.40, .225, .115), key='diwood', nor=.5), plank=tex('weathered_planks', 1.5, tint=(.62, .46, .30), key='diplank', nor=.7), floor=tex('dark_wooden_planks', 2.0, tint=(.50, .33, .195), key='difloor', nor=.6), boards=tex('dark_planks', 1.7, tint=(.58, .44, .30), key='diboards', nor=.6), bamboo=tex('bamboo_wall_02', 1.5, tint=(.74, .66, .47), key='dibamboo', nor=.8), reed=tex('bamboo_wall_02', 1.1, tint=(.19, .33, .24), key='direed', nor=.8), trunk=tex('palm_bark' if os.path.exists(f'{ASSETS}/tex/palm_bark_diff.jpg') else 'bark_willow', 1.6, tint=(.60, .45, .31), key='ditrunk', nor=1.0), rock=tex('mossy_rock', 1.3, tint=(.60, .55, .47), key='dirock', nor=1.0), slate=tex('castle_wall_slates', 1.9, tint=(.30, .25, .22), key='dislate', nor=.7), stone=tex('stone_pathway_02', 1.7, tint=(.58, .55, .48), key='distone', nor=.9), sack=tex('hessian_230', .5, tint=(.72, .60, .42), key='disack'), rope=tex('hessian_230', .16, tint=(.74, .60, .38), key='dirope', nor=1.0), thatch=tex('hay_bale_01' if os.path.exists(f'{ASSETS}/tex/hay_bale_01_diff.jpg') else 'bamboo_wall_02', .9, tint=(.72, .56, .32), key='dithatch', nor=1.0), mud=tex('brown_mud_leaves_01', 1.1, tint=(.46, .34, .24), key='dimud', nor=.9),
        green=flat('digreen', (.045, .145, .110), .42), leaf=flat('dileaf', (.10, .30, .09), .5), cream=flat('dicream', (.86, .78, .60), .5), brass=flat('dibrass', (.90, .64, .26), .28, 1.0), iron=flat('diiron', (.075, .070, .066), .48, .85), black=flat('diblack', (.018, .016, .015), .45), red=flat('dired', (.55, .095, .040), .45), teal=flat('diteal', (.035, .26, .25), .40), yellow=flat('diyellow', (.90, .56, .055), .42), cane=flat('dicane', (.74, .56, .27), .45), node=flat('dinode', (.48, .32, .13), .5), straw=flat('distraw', (.84, .62, .24), .8), bark=flat('dibark', (.16, .095, .055), .85), glow=flat('diglow', (1, .84, .56), .5, 0, (1, .68, .34), 4.4), warm=flat('diwarm', (1, .46, .16), .5, 0, (1, .34, .09), 3.4), white=flat('diwhite', (.90, .88, .82), .4), steel=flat('disteel', (.66, .67, .68), .3, 1.0))
    for k, n, r, t in (('fern', 'fern', .82, .90), ('bone', 'bone', .62, .55), ('cliff', 'cliff', .85, 0), ('egg', 'egg', .45, 0), ('map', 'map', .6, 0), ('posters', 'posters', .7, 0), ('notices', 'notices', .35, 0), ('sign', 'sign', .4, 0), ('rug', 'rug', .95, 0)): M[k] = picture('di' + k, f'{G}/dino_{n}.jpg', r); M[k]['tile'] = t
    M.update(skins()); M['deep'] = M['green']; M['gold'] = M['brass']; M['paper'] = M['fern']; return M


# ---------------------------------------------------------------- walls and windows
def boarded(axis, pos, a0, a1, H, M, face, gaps=(), dado=1.02, low=None):
    """Green tongue-and-groove to waist height, fern paper over it, and proper timber top and bottom. gaps are (a0, a1, z0, z1)."""
    wall(axis, pos, a0, a1, 0, dado, M['green'], gaps, face=face); wall(axis, pos, a0, a1, dado, H, M['fern'], gaps, face=face); flr = [g[:2] for g in gaps if g[2] < .1]; mid = [g[:2] for g in gaps if g[2] < dado < g[3]]
    run(axis, pos, a0, a1, .075, .15, .030, M['wood'], face, .008, flr); run(axis, pos, a0, a1, dado, .065, .045, M['wood'], face, .010, mid); run(axis, pos, a0, a1, H - .07, .14, .070, M['wood'], face, .014)
    segs = [(a0, a1)]
    for g0, g1 in mid: segs = [s for s0, s1 in segs for s in ((s0, min(s1, g0)), (max(s0, g1), s1)) if s[1] - s[0] > .05]
    for s0, s1 in segs:
        n = max(1, round((s1 - s0) / .145)); w = (s1 - s0) / n
        for i in range(n): box('tg', SZ(axis, .012, w - .010, dado - .18), AX(axis, pos, face, .006, s0 + (i + .5) * w, .15 + (dado - .18) / 2), M['green'], bevel=.004, grain=False)


def AX(axis, pos, face, d, a, z): return (pos + face * d, a, z) if axis == 'x' else (a, pos + face * d, z)
def SZ(axis, d, w, h): return (d, w, h) if axis == 'x' else (w, d, h)


def post(x, y, H, M, w=.16, z0=0, k='wood'): box('po', (w, w, H - z0), (x, y, (H + z0) / 2), M[k], bevel=.016); box('pb', (w + .05, w + .05, .16), (x, y, z0 + .08), M[k], bevel=.012); box('pc', (w + .05, w + .05, .12), (x, y, H - .06), M[k], bevel=.012)


def tallwindow(x0, x1, z0, z1, pos, M, face=1, cols=2, rows=4, d=.24):
    """A deep timber window you can see right through. face is the way the room is."""
    w, h = x1 - x0, z1 - z0; cx, cz = (x0 + x1) / 2, (z0 + z1) / 2; o = pos - face * d
    for x, s in ((x0, 1), (x1, -1)): wall('x', x, min(pos, o), max(pos, o), z0, z1, M['wood'], face=s)
    slab(x0, x1, min(pos, o), max(pos, o), z0, M['wood']); slab(x0, x1, min(pos, o), max(pos, o), z1, M['wood'], up=False)
    for x in (x0 + .03, x1 - .03): box('wf', (.06, .07, h), (x, o + face * .035, cz), M['wood'], bevel=.006)
    for z in (z0 + .03, z1 - .03): box('wf', (w - .12, .07, .06), (cx, o + face * .035, z), M['wood'], bevel=.006)
    for i in range(1, cols): box('wm', (.040, .05, h - .12), (x0 + w * i / cols, o + face * .035, cz), M['wood'], bevel=.005)
    for i in range(1, rows): box('wm', (w - .12, .040, .030), (cx, o + face * .035, z0 + h * i / rows), M['wood'], bevel=.005)
    for s in (-1, 1): box('wa', (.11, .05, h + .11), (cx + s * (w / 2 + .050), pos + face * .025, cz), M['wood'], bevel=.010)
    box('wa', (w + .36, .07, .205), (cx, pos + face * .035, z1 + .0975), M['wood'], bevel=.012); box('ws', (w + .30, .16, .055), (cx, pos + face * .075, z0 - .0275), M['wood'], bevel=.012)


def outside(name, pic, cx, cy, mid, M, half=80, e0=-40, e1=62, r=9.0, z=1.6, n=44, m=22, key=None, squash=1.0):
    """The world past a window: a bit of a ball with the jungle on its inside. mid is the way the window looks, in degrees from east."""
    mat = picture(key or 'dijungle', pic, 1); v, uv, f = [], [], []
    for j in range(m + 1):
        e = rad(e0 + (e1 - e0) * j / m)
        for i in range(n + 1): a = rad(mid + half - 2 * half * i / n); v.append((cx + r * math.cos(e) * math.cos(a), cy + r * math.cos(e) * math.sin(a), z + r * math.sin(e) * squash)); uv.append((i / n, j / m))
    for j in range(m):
        for i in range(n): q = j * (n + 1) + i; f.append((q, q + 1, q + n + 2, q + n + 1))
    return backcloth(name, v, f, uv, mat)


# ---------------------------------------------------------------- bones
class Bones:
    """Lots of little bones gathered into one mesh, so that a whole skeleton is one thing to draw."""
    def __init__(s): s.v, s.f = [], []
    def add(s, P, seg=7): v, f = loft(np.array(P, float), seg); k = len(s.v); s.v += [tuple(map(float, p)) for p in v]; s.f += [tuple(i + k for i in q) for q in f]
    def long(s, p, q, r, seg=8, knob=1.5):
        p, q = np.array(p, float), np.array(q, float); s.add([(*(p + (q - p) * t), r * k, r * k) for t, k in ((-.01, .5), (.02, knob * .95), (.08, knob), (.17, 1.0), (.32, .74), (.5, .68), (.68, .74), (.83, 1.0), (.92, knob), (.98, knob * .95), (1.01, .5))], seg)
    def rod(s, P, R, seg=6, n=6):
        """A bent bone. The frame is carried along the curve, so the skin never twists inside out part of the way round."""
        C = smooth(P, n)[:, :3]; k = np.linspace(0, len(R) - 1, len(C)); r = np.interp(k, range(len(R)), R); T_ = np.gradient(C, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]; u = np.cross(T_[0], (1.0, 0, 0) if abs(T_[0][0]) < .8 else (0, 1.0, 0)); b = len(s.v); N = len(C)
        for c, d, q in zip(C, T_, r):
            u = u - d * np.dot(u, d); u /= np.linalg.norm(u); w = np.cross(d, u)
            s.v += [tuple(map(float, c + q * (u * math.cos(a) + w * math.sin(a)))) for a in np.linspace(0, 2 * math.pi, seg, endpoint=False)]
        s.f += [(b + i * seg + k, b + i * seg + (k + 1) % seg, b + (i + 1) * seg + (k + 1) % seg, b + (i + 1) * seg + k) for i in range(N - 1) for k in range(seg)] + [tuple(b + k for k in range(seg))[::-1], tuple(b + (N - 1) * seg + k for k in range(seg))]
    def done(s, name, mat, kind='static'):
        me = bpy.data.meshes.new(name); me.from_pydata(s.v, [], s.f); me.update(); o = obj(name, me); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); from lib import _finish; return _finish(o, mat, kind, 0, 'box', 60)


def swimmer(M, P, wires=(), H=4.0):
    """The skeleton in the hall: a long-necked thing that went to sea, hung from the beams. P is its backbone from the tail to the head."""
    B = Bones(); C = smooth(P, 14)[:, :3]; L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]); T_ = L[-1]; at = lambda s: np.array([np.interp(s, L, C[:, k]) for k in range(3)]); tan = lambda s: (lambda d: d / np.linalg.norm(d))(at(min(s + .03, T_)) - at(max(s - .03, 0)))
    size = lambda t: np.interp(t, (0, .10, .24, .34, .46, .58, .80, 1), (.014, .026, .046, .062, .062, .044, .032, .028)); s = .02; i = 0; up = np.array((0, 0, 1.0))
    while s < T_ - .03:
        t = s / T_; r = float(size(t)); c, d = at(s), tan(s); side = np.cross(up, d); side /= np.linalg.norm(side); u = np.cross(d, side); h = r * 1.5; B.add([(*(c - d * h * .5), r * .92, r * .92), (*(c - d * h * .36), r, r), (*c, r * .72, r * .72), (*(c + d * h * .36), r, r), (*(c + d * h * .5), r * .92, r * .92)], 9)
        k = r * (3.4 if .22 < t < .60 else 2.2); B.add([(*(c + u * r * .6), r * .42, r * .20), (*(c + u * (r + k * .5) - d * r * .25), r * .34, r * .15), (*(c + u * (r + k) - d * r * .5), r * .44, r * .16)], 5)
        for q in (-1, 1): B.add([(*(c + side * q * r * .7), r * .30, r * .24), (*(c + side * q * r * 1.9 + u * r * .1), r * .22, r * .18)], 5)
        if .30 < t < .585 and i % 1 == 0:
            g = math.sin(math.pi * (t - .285) / .315) ** .55; rw, rd_ = .50 * g, .62 * g
            for q in (-1, 1): B.rod([c + side * q * (r * .8 + rw * math.sin(a)) - u * (rd_ * .5 * (1 - math.cos(a)) + .02 * a) - d * .10 * a for a in np.linspace(.10, 2.55, 7)], [r * .36, r * .42, r * .36, r * .28, r * .16], 6, 3)
        s += h * 1.34; i += 1
    for st, span, back in ((.525, 1.02, .30), (.345, .86, .34)):         # four paddles
        c, d = at(st * T_), tan(st * T_); side = np.cross(up, d); side /= np.linalg.norm(side)
        for q in (-1, 1):
            o = c + side * q * .30 - up * .34; B.add([(*(c + side * q * .10 - up * .50), .16, .030), (*o, .11, .035), (*(o + side * q * .10), .05, .04)], 10); e = o + side * q * span * .40 - d * back * .22 - up * .10; B.long(o + side * q * .06, e, .042, 9, 1.35)
            for j in range(5):
                f = (j - 2) * .052; p = e + d * -f * .9; w = (side * q * .97 - d * (back * .62 + .05 * j) - up * .12); w /= np.linalg.norm(w); n = (5, 7, 8, 7, 5)[j]; l = span * .58 / 8; p = p + w * .035
                for m in range(n): z = p + w * l * m; rr = .024 * (1 - .075 * m); B.add([(*(z + w * l * .06), rr, rr * .6), (*(z + w * l * .5), rr * .68, rr * .42), (*(z + w * l * .90), rr, rr * .6)], 6)
    o = B.done('swimmer', M['bone'])
    # the head, with round dark eyes and a good many small teeth
    e, d = at(T_), tan(T_); d = np.array((d[0], d[1], d[2] * .4)); d /= np.linalg.norm(d); a = math.degrees(math.atan2(d[1], d[0])); K = [(-.05, 0, .01, .045, .045), (.04, 0, .03, .085, .075), (.14, 0, .035, .098, .080), (.25, 0, .012, .072, .055), (.36, 0, -.008, .045, .036), (.43, 0, -.015, .018, .018)]; J = [(.02, 0, -.055, .070, .022), (.14, 0, -.072, .078, .022), (.28, 0, -.062, .052, .018), (.41, 0, -.045, .020, .012)]; sk = sculpt('sk', [loft(smooth(K, 5), 18), loft(smooth(J, 5), 14)], .012, 3, 2600); from lib import _finish; _finish(sk, M['bone'], 'static', 0, 'box', 60); Q = [sk]
    for q in (-1, 1):
        Q += [sphere('so', .026, (.125, q * .088, .055), M['black'], seg=14, scale=(1.1, .5, 1)), sphere('so', .010, (.345, q * .034, .014), M['black'], seg=8, scale=(1.3, .5, 1))]
        for i in range(9): x = .17 + .027 * i; y = q * float(np.interp(x, (.14, .25, .36, .43), (.082, .062, .038, .012))); Q.append(cyl('to', .0055, .026, (x, y, -.040 + .012 * (x - .17)), M['cream'], seg=6, rot=(180, 0, 0), r2=.002))
    place('skull', Q, *map(float, e), a, 1.15)
    for st in wires:
        c = at(st * T_); c[2] += .05
        for q in (-.10, .10): a_, b_ = Vector(c), Vector((c[0], c[1] + q, H)); o = cyl('wi', .0035, (b_ - a_).length, tuple((a_ + b_) / 2), M['steel'], seg=5); o.rotation_euler = (b_ - a_).to_track_quat('Z', 'Y').to_euler()


def ammonite(x, y, z, r, M, rot=(0, 0, 0), mat='bone', turns=3.1, seg=12, ribs=True):
    """A curled-up shell as big as you like, lying flat unless it's turned."""
    n = int(40 * turns); v, f = [], []
    for i in range(n + 1):
        a = 2 * math.pi * turns * i / n; k = math.exp(.19 * (a - 2 * math.pi * turns)); c = r * .70 * k; w = r * .315 * k * (1 + (.10 if ribs and i % 2 else 0))
        for j in range(seg): b = 2 * math.pi * j / seg; q = c + w * math.cos(b); v.append((q * math.cos(a), q * math.sin(a), w * .80 * math.sin(b)))
    for i in range(n):
        for j in range(seg): p, q = i * seg + j, i * seg + (j + 1) % seg; f.append((p, p + seg, q + seg, q))
    f += [tuple(range(seg)), tuple(range(n * seg, (n + 1) * seg))[::-1]]; me = bpy.data.meshes.new('ammo'); me.from_pydata(v, [], f); me.update(); o = obj('ammo', me); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); from lib import _finish; _finish(o, M[mat], 'static', 0, 'box', 60); o.location = (x, y, z); o.rotation_euler = [rad(q) for q in rot]; bpy.context.view_layer.update(); return o


def ribdoor(x, s, half, top, M):
    """Half of the way through to the hatchery: a slab of rock with ribs growing out of it, which slides away into the wall. s is which side."""
    T = .12; L = [box('rs', (T, half + .012, top + .05), (x, s * (half + .012) / 2 + s * .0006, (top + .05) / 2 - .004), M['slate'], 'move', bevel=.010, grain=False)]; B = Bones(); n = 8; fx = x + T / 2
    for i in range(n):
        z = .26 + (top - .42) * (i + (.25 if s > 0 else -.25)) / (n - 1); k = math.sin(math.pi * (.16 + .70 * i / (n - 1))); tip = -s * (.10 * k + .02); B.rod([(fx - .05, s * (half + .004), z + .16), (fx - .018, s * half * .80, z + .13), (fx - .002, s * half * .46, z + .03), (fx - .006, s * half * .16, z - .07), (fx - .010, tip, z - .13)], [.046, .052, .050, .040, .020], 10, 6)
    L.append(B.done('rb', M['bone'], 'move')); return join('ribs' + ('N' if s > 0 else 'S'), L, 'move', (x, 0, 0))


def through(x, xm, half, top, M, side, floor):
    """The lining of a way through, from a room's wall at x to the middle at xm."""
    for s in (-1, 1): wall('y', s * half, min(x, xm), max(x, xm), 0, top, M['wood'], face=-s)
    slab(min(x, xm), max(x, xm), -half, half, 0, M[floor]); slab(min(x, xm), max(x, xm), -half, half, top, M['wood'], up=False)


def doorcase(x, half, top, M, side, w=.16, mat='wood'):
    for s in (-1, 1): box('dc', (.055, w, top), (x + side * .0275, s * (half + w / 2), top / 2), M[mat], bevel=.012)
    box('dc', (.065, 2 * half + 2 * w + .08, .18), (x + side * .0325, 0, top + .09), M[mat], bevel=.014)


# ---------------------------------------------------------------- furniture and bits
def hook(y, z, x, M, face=-1): cyl('hk', .016, .02, (x + face * .035, y, z), M['brass'], seg=14, rot=(0, 90, 0)); tube('hk', [(x + face * .035, y, z), (x + face * .09, y, z - .005), (x + face * .11, y, z + .035)], .007, M['brass'], seg=8); sphere('hk', .011, (x + face * .11, y, z + .038), M['brass'], seg=10)


def mac(y, z, x, M, face=-1, col='yellow', s=1.0, seed=0):
    """A raincoat on its hook."""
    R = random.Random(seed); n = 22; v, f = [], []; prof = [(0, .055, .035), (-.04, .11, .055), (-.10, .175, .070), (-.24, .185, .078), (-.5, .200, .085), (-.78, .225, .095), (-.90, .232, .098)]
    for j, (dz, a, b) in enumerate(prof):
        for i in range(n): t = 2 * math.pi * i / n; k = 1 + (.07 * math.sin(5 * t + seed) + .05 * math.sin(9 * t + 1)) * min(1, j / 3); v.append((b * k * math.cos(t), a * k * math.sin(t), dz))
    for j in range(len(prof) - 1):
        for i in range(n): p, q = j * n + i, j * n + (i + 1) % n; f.append((p, q, q + n, p + n))
    f += [tuple(range(n))[::-1], tuple(range((len(prof) - 1) * n, len(prof) * n))]; me = bpy.data.meshes.new('mac'); me.from_pydata(v, [], f); me.update(); o = obj('mac', me); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); from lib import _finish; _finish(o, M[col], 'static', 0, 'box', 70); L = [o]
    for q in (-1, 1): L.append(taper('ar', [(0, q * .145, -.10), (face * -.015, q * .235, -.34), (face * -.02, q * .245, -.60)], [(.058, .05), (.056, .048), (.060, .052)], M[col], seg=14))
    L.append(taper('ho', [(face * -.050, 0, .02), (face * -.055, 0, -.06), (face * -.02, 0, -.13)], [(.085, .03), (.10, .045), (.06, .03)], M[col], seg=16)); L += [sphere('bt', .010, (-face * -.082 if 0 else face * .080 * (1 + .02 * i), .012, -.22 - .16 * i), M['black'], seg=8, scale=(.5, 1, 1)) for i in range(4)]; k = place('mac', L, x + face * .125, y, z, 0, s); return k


def boots(x, y, M, rot=0, col='green'):
    for q in (-1, 1): place('boot', [lathe('bo', [(0, 0), (.048, 0), (.050, .05), (.047, .20), (.056, .30), (.050, .302), (.042, .20), (0, .19)], (0, 0, 0), M[col], seg=18), sphere('bt', .052, (.055, 0, .038), M[col], seg=16, scale=(1.5, .92, .74)), box('bs', (.20, .095, .020), (.045, 0, .010), M['black'], bevel=.008, grain=False)], x + q * .065 * math.sin(rad(rot)), y + q * .065 * math.cos(rad(rot)), 0, rot + q * 4)


def crate(x, y, w, d, h, M, rot=0, z=0, straw=False, lid=True):
    L = [box('cr', (w - .03, d - .03, h - .02), (0, 0, h / 2), M['plank'], bevel=.004)]; t = .020
    for a in (-1, 1):
        for b in (-1, 1): L.append(box('cp', (.055, .055, h), (a * (w / 2 - .020), b * (d / 2 - .020), h / 2), M['wood'], bevel=.005))
        for zz in (.045, h - .045): L += [box('cb', (w - .11, t, .070), (0, a * (d / 2 - .007), zz), M['wood'], bevel=.004), box('cb', (t, d - .11, .070), (a * (w / 2 - .007), 0, zz), M['wood'], bevel=.004)]
    if straw: L += nest(0, 0, h - .012, min(w, d) * .46, M, 60, join_=False)
    return place('crate', L, x, y, z, rot)


def nest(x, y, z, r, M, n=150, seed=3, join_=True, h=.10, hole=.52):
    """A ring of straw."""
    R = random.Random(seed); L = [lathe('ns', [(0, .006), (r * hole, .010), (r * .72, h * .74), (r * .88, h * .66), (r * 1.0, .0), (0, 0)], (x, y, z), M['straw'], seg=30, smooth=80)]; B = Bones()
    for i in range(n): a = R.uniform(0, 6.283); q = r * R.uniform(hole * .9, 1.02); hh = h * math.sin(math.pi * min(1, max(0, (q / r - hole * .8) / (1.06 - hole * .8)))) * .95 + .006; l = r * R.uniform(.22, .42); b = a + math.pi / 2 + R.uniform(-.5, .5); c = np.array((x + q * math.cos(a), y + q * math.sin(a), z + hh)); d = np.array((math.cos(b), math.sin(b), R.uniform(-.14, .14))) * l / 2; m = c + np.array((0, 0, r * .03)); B.add([(*(c - d), .0032, .0032), (*m, .0042, .0042), (*(c + d), .0032, .0032)], 4)
    L.append(B.done('ss', M['straw'])); return join('nest', L) if join_ else L


def eggshape(r, n=18): return [(r * math.sin(t) * (1 - .13 * math.cos(t)), -r * 1.30 * math.cos(t) + r * .0) for t in [math.pi * i / n for i in range(n + 1)]]
def egg(name, x, y, z, r, M, rot=(0, 0, 0), kind='static', seg=26, mat='egg'):
    """One egg, big end down, lying how you like. z is its middle."""
    P = eggshape(r); o = lathe(name, [(max(0, a), b) for a, b in P], (0, 0, 0), M[mat], kind, seg, smooth=180); uv = o.data.uv_layers[0]
    for p in o.data.polygons:
        us = []
        for li in p.loop_indices: c = o.data.vertices[o.data.loops[li].vertex_index].co; us.append([math.atan2(c.y, c.x) / (2 * math.pi) % 1, .5 + math.asin(max(-1, min(1, c.z / (r * 1.3)))) / math.pi, math.hypot(c.x, c.y)])
        if max(u[0] for u in us) - min(u[0] for u in us) > .5: [u.__setitem__(0, u[0] + 1) for u in us if u[0] < .5]
        ok = [u[0] for u in us if u[2] > 1e-5]; mid = sum(ok) / len(ok)
        for li, u in zip(p.loop_indices, us): uv.data[li].uv = ((u[0] if u[2] > 1e-5 else mid), u[1])
    o.rotation_euler = [rad(q) for q in rot]; o.location = (x, y, z); bpy.context.view_layer.update(); return o


def lantern(x, y, z, M, drop=.5, s=1.0, power=18, r=.14, hang=True):
    """A storm lamp on a chain."""
    L = [lathe('ln', [(0, 0), (.085, 0), (.092, .012), (.070, .030), (.060, .045), (0, .045)], (0, 0, -.19), M['brass'], seg=26), lathe('lg', [(0, 0), (.040, .005), (.056, .050), (.050, .100), (.034, .145), (0, .150)], (0, 0, -.145), M['glow'], seg=22), lathe('lt', [(0, .065), (.030, .060), (.040, .034), (.080, .012), (.084, 0), (0, 0)], (0, 0, .005), M['brass'], seg=26)]
    for i in range(4): a = math.pi / 4 + i * math.pi / 2; L.append(cyl('lr', .0045, .165, (.074 * math.cos(a), .074 * math.sin(a), -.075), M['brass'], seg=6))
    place('lantern', L, x, y, z, 0, s)
    if hang: cyl('lc', .006, drop, (x, y, z + .06 * s + drop / 2), M['iron'], seg=6)
    if power: lamp('POINT', (x, y, z - .30 * s), (1, .74, .44), power, r)


def bulb(x, y, z, M, drop, power, r=.20, mat='green'):
    """An enamel shade on a flex."""
    lathe('sh', [(.020, .15), (.035, .13), (.050, .10), (.15, .045), (.205, .0), (.198, .0), (.14, .036), (.040, .088), (.020, .10)], (x, y, z), M[mat], seg=36); lathe('sb', [(0, 0), (.024, .008), (.036, .034), (.030, .062), (.016, .085), (0, .086)], (x, y, z + .010), M['glow'], seg=18); cyl('sf', .006, drop, (x, y, z + .15 + drop / 2), M['black'], seg=6); cyl('sr', .045, .025, (x, y, z + .15 + drop - .0125), M['brass'], seg=20, bevel=.004); lamp('POINT', (x, y, z - .10), (1, .78, .50), power, r)


def cabinet(x, y0, y1, M, face=1, H=2.10, d=.36, seed=1, shelves=4, axis='x'):
    """A glass-fronted case of curiosities against a wall."""
    R = random.Random(seed); w = y1 - y0; cy = (y0 + y1) / 2; P = lambda dd, a, z: AX(axis, x, face, dd, a, z); Z = lambda dd, a, h: SZ(axis, dd, a, h)
    box('ca', Z(d, w, .62), P(d / 2, cy, .31), M['wood'], bevel=.010); box('ca', Z(d + .03, w + .04, .035), P(d / 2 + .012, cy, .637), M['wood'], bevel=.008); box('cb', Z(.014, w - .03, H - .72), P(.010, cy, .655 + (H - .72) / 2), M['cream'], bevel=0, grain=False)
    for a in (y0 + .018, y1 - .018): box('cs', Z(d, .036, H - .70), P(d / 2, a, .655 + (H - .70) / 2), M['wood'], bevel=.006)
    box('ct', Z(d + .05, w + .06, .08), P(d / 2 + .018, cy, H), M['wood'], bevel=.014); [box('dr', Z(.014, w / 2 - .04, .20), P(d + .006, cy + q * w / 4, .18 + .24 * j), M['wood'], bevel=.006) for q in (-1, 1) for j in (0, 1)]; [sphere('dk', .014, P(d + .024, cy + q * w / 4, .18 + .24 * j), M['brass'], seg=10) for q in (-1, 1) for j in (0, 1)]; zs = [.655 + (H - .74) * i / shelves for i in range(shelves)]
    for i, z in enumerate(zs):
        if i: box('cf', Z(d - .05, w - .07, .020), P(d / 2 - .01, cy, z - .010), M['wood'], bevel=.003)
        n = max(2, int(w / .20))
        for j in range(n):
            a = y0 + .05 + (w - .10) * (j + .5) / n + R.uniform(-.01, .01); k = (i * 3 + j * 2 + seed) % 7; p = P(d * .46, a, z); tilt = {1: 90, -1: -90}[face] if axis == 'x' else (180 if face > 0 else 0)
            if k in (0, 3): ammonite(*P(d * .40, a, z + .072), R.uniform(.060, .072), M, (78, 0, tilt + 90) if axis == 'x' else (78, 0, 0 if face < 0 else 180), R.choice(('bone', 'red', 'bone')), 2.6, 8); box('cw', Z(.06, .05, .016), P(d * .40, a, z + .008), M['black'], bevel=.003, grain=False)
            elif k == 1: egg('eg', p[0], p[1], z + .063, .052, M, (R.uniform(-8, 8), 0, R.uniform(0, 360))); lathe('ec', [(.020, 0), (.040, 0), (.034, .020), (.028, .020), (.018, .004)], (p[0], p[1], z + .0005), M['brass'], seg=18)
            elif k == 2: B = Bones(); [B.long(P(d * .45 + .05 * q, a - .07, z + .016 + .028 * abs(q)), P(d * .45 + .03 * q, a + .07, z + .016 + .028 * abs(q)), .0100, 6) for q in (-1, 0, 1)]; B.done('lb', M['bone'])
            elif k == 4: piece('namaqualand_boulder_02', '', (p[0], p[1], z), R.uniform(0, 360), .055, 300) if 0 else sphere('ro', .05, (p[0], p[1], z + .034), M['rock'], seg=12, scale=(1.1, .9, .72))
            elif k == 5: lathe('jr', [(0, 0), (.046, 0), (.050, .01), (.050, .13), (.034, .15), (.034, .165), (0, .165)], (p[0], p[1], z + .0005), M['glassy'] if 'glassy' in M else M['teal'], seg=20); cyl('jk', .030, .022, (p[0], p[1], z + .176), M['node'], seg=16, bevel=.003)
            else: [box('bk', Z(.15, .026, .19 + .02 * ((q + j) % 3)), P(d * .42, a - .055 + .029 * q, z + .095 + .01 * ((q + j) % 3)), M[('green', 'red', 'teal', 'yellow')[(q + j + i) % 4]], bevel=.004, grain=False) for q in range(4)]
    box('gb', Z(.022, .028, H - .74), P(d - .010, cy, .66 + (H - .74) / 2), M['wood'], bevel=.004)


def framedpic(axis, pos, a, z, w, h, M, k, face, uv=(0, 0, 1, 1), edge='wood', t=.045):
    rot = {('x', 1): 90, ('x', -1): -90, ('y', 1): 180, ('y', -1): 0}[(axis, face)]; box('fr', SZ(axis, .030, w + 2 * t, h + 2 * t), AX(axis, pos, face, .0155, a, z), M[edge], bevel=.008, grain=False); plane('fp', w, h, AX(axis, pos, face, .0320, a, z), M[k], rot=(0, 0, rot), uv=uv)


def notice(axis, pos, a, z, i, M, face, w=.62): x, y = i % 2, 2 - i // 2; framedpic(axis, pos, a, z, w, w * .4, M, 'notices', face, (x / 2 + .002, y / 3 + .003, (x + 1) / 2 - .002, (y + 1) / 3 - .003), 'brass', .012)
def poster(axis, pos, a, z, i, M, face, h=.96): framedpic(axis, pos, a, z, h * .7455, h, M, 'posters', face, (i / 3 + .001, 0, (i + 1) / 3 - .001, 1))


def cane(x, y, z0, z1, r, M, name='cane', kind='static', seg=14, step=.34, ph=0.0):
    """A length of bamboo, with its joints."""
    P = [(0, z0), (r, z0)]; z = z0 + step * (.3 + .6 * (ph % 1))
    while z < z1 - .05: P += [(r, z - .012), (r * 1.10, z - .004), (r * 1.10, z + .004), (r, z + .012)]; z += step
    return lathe(name, P + [(r, z1), (0, z1)], (x, y, 0), M['cane'], kind, seg, smooth=50)


def log(name, a, b, r, mat, seg=14, kind='static'):
    a, b = Vector(a), Vector(b); o = cyl(name, r, (b - a).length, (0, 0, 0), mat, kind, seg); o.rotation_euler = (b - a).to_track_quat('Z', 'Y').to_euler(); o.location = (a + b) / 2; bpy.context.view_layer.update(); return o


def lash(x, y, z, r, M, axis='z', n=4, w=.022):
    """A few turns of rope round a post."""
    for i in range(n): o = lathe('la', [(r + .004 + .010 * math.cos(t), .010 * math.sin(t)) for t in [2 * math.pi * k / 8 for k in range(9)]][::-1], (0, 0, 0), M['rope'], seg=18, smooth=80); o.rotation_euler = {'z': (0, 0, 0), 'x': (0, rad(90), 0), 'y': (rad(90), 0, 0)}[axis]; d = (i - (n - 1) / 2) * w; o.location = (x + (d if axis == 'x' else 0), y + (d if axis == 'y' else 0), z + (d if axis == 'z' else 0))


# ---------------------------------------------------------------- the hatchery
def canewall(axis, pos, a0, a1, H, M, face, gaps=(), r=.034, top=None):
    """A wall of split bamboo, with stout poles along the top and bottom and rope where they cross."""
    wall(axis, pos, a0, a1, 0, 1.02, M['reed'], gaps, face=face); wall(axis, pos, a0, a1, 1.02, H, M['bamboo'], gaps, face=face)
    for z, rr in ((.05, .050), (1.02, .040), (H - .06, .055)):
        segs = [(a0, a1)]
        for g0, g1, h0, h1 in gaps:
            if h0 < z < h1: segs = [s for s0, s1 in segs for s in ((s0, min(s1, g0)), (max(s0, g1), s1)) if s[1] - s[0] > .05]
        for s0, s1 in segs: o = log('cw', AX(axis, pos, face, rr * .72, s0 + .002, z), AX(axis, pos, face, rr * .72, s1 - .002, z), rr, M['cane'], 14)
    n = max(2, round((a1 - a0) / 1.15))
    for i in range(n + 1):
        a = a0 + .05 + (a1 - a0 - .10) * i / n
        if any(g0 - .06 < a < g1 + .06 for g0, g1, _, _ in gaps): continue
        x, y, _ = AX(axis, pos, face, .046, a, 0); cane(x, y, 0, H - .002, .042, M, 'cv', ph=i * .37)


def tank(x0, x1, z0, z1, pos, face, M, d=.72, seed=1, who=()):
    """A planted glass tank let into the wall, warm and lit, with somebody asleep in it. who is (kind, x, size, turn)."""
    R = random.Random(seed); b = pos - face * d; lo, hi = min(pos, b), max(pos, b); cx, w = (x0 + x1) / 2, x1 - x0
    wall('y', b, x0, x1, z0, z1, M['slate'], face=face); [wall('x', x, lo, hi, z0, z1, M['slate'], face=s) for x, s in ((x0, 1), (x1, -1))]; slab(x0, x1, lo, hi, z0, M['mud']); slab(x0, x1, lo, hi, z1, M['wood'], up=False)
    for s in (-1, 1): box('tk', (.08, .06, z1 - z0 + .16), (cx + s * (w / 2 + .030), pos + face * .030, (z0 + z1) / 2), M['brass'], bevel=.010, grain=False)
    for z in (z0 - .035, z1 + .035): box('tk', (w + .14, .065, .08), (cx, pos + face * .0325, z), M['brass'], bevel=.010, grain=False)
    L = [lathe('hl', [(.03, .10), (.05, .09), (.13, .02), (.135, 0), (.125, 0), (.045, .075), (.03, .08)], (x, (lo + hi) / 2 - face * .06, z1 - .135), M['brass'], seg=30) for x in (cx - w * .25, cx + w * .25)]; [cyl('hb', .060, .012, (x, (lo + hi) / 2 - face * .06, z1 - .120), M['warm'], seg=20) for x in (cx - w * .25, cx + w * .25)]; [lamp('POINT', (x, (lo + hi) / 2 + face * .04, z1 - .24), (1, .62, .32), 9, .10) for x in (cx - w * .25, cx + w * .25)]
    plants([(('fern', 'cala', 'fern', 'anth')[i % 4], x0 + .14 + (w - .28) * i / 5, b + face * R.uniform(.12, .20), R.uniform(.52, .85), z0) for i in range(6)], seed); [sphere('ms', r, (x0 + R.uniform(.15, w - .15), b + face * R.uniform(.20, .5), z0 - r * .35), M['rock'], seg=12, scale=(1.3, 1, .7)) for r in (.09, .12, .07)]
    for k, x, s, turn in who: nest(x, pos - face * .30, z0 + .002, .30, M, 130, seed + int(x * 7), h=.085, hole=.60); o = creature('zz', k, M, (x, pos - face * .30, z0 - .78 * s), s, turn, 2200, form='static', shut=True)


def bench(x0, x1, y0, y1, h, M, front, top='wood'):
    """A bamboo workbench with a shelf under it."""
    for x in (x0 + .06, (x0 + x1) / 2, x1 - .06) if x1 - x0 > 1.5 else (x0 + .06, x1 - .06):
        for y in (y0 + .06, y1 - .06): cane(x, y, 0, h - .04, .034, M, ph=x * 3 + y)
    for z, k in ((h - .022, .044), (.30, .030)): box('bt', (x1 - x0, y1 - y0, k), ((x0 + x1) / 2, (y0 + y1) / 2, z), M[top], bevel=.008)
    for y in (y0 + .012, y1 - .012): log('br', (x0 + .01, y, h - .075), (x1 - .01, y, h - .075), .026, M['cane'])


def bambooGate(x, half, top, M, n=14):
    """The way out to the lodge, a pole at a time. Each one drops into the floor."""
    w = 2 * half / n; out = []
    for i in range(n): y = -half + w * (i + .5); o = cane(x, y, 0, top + .03, w * .54, M, f'pole{i}', 'move', 12, .36, i * .41); set_origin(o, (x, y, 0)); out.append(o)
    return out


def sackful(x, y, rot, M, s=1.0, k='leaf'):
    O = [lathe('sa', [(0, 0), (.17, 0), (.205, .05), (.215, .20), (.200, .36), (.175, .44), (.190, .47), (.200, .50), (.185, .525), (.155, .52), (.150, .47), (0, .47)], (0, 0, 0), M['sack'], seg=24, smooth=70)]; R = random.Random(int(x * 9)); B = Bones(); [B.add([(*p, .002, .002), (*(p + d * .5), .022, .006), (*(p + d), .002, .002)], 5) for p, d in ((np.array((r * math.cos(a), r * math.sin(a), .48)), np.array((.10 * math.cos(b), .10 * math.sin(b), R.uniform(.03, .10)))) for r, a, b in ((R.uniform(0, .12), R.uniform(0, 6.3), R.uniform(0, 6.3)) for _ in range(70)))]; O.append(B.done('lv', M[k])); return place('sackful', O, x, y, 0, rot, s)


def bucket(x, y, z, M, c='steel', s=1.0): place('bu', [lathe('bu', [(0, 0), (.105, 0), (.130, .24), (.138, .243), (.138, .255), (.122, .255), (.118, .22), (0, .22)], (0, 0, 0), M[c], seg=28), tube('bh', [(.134, 0, .25), (.10, .0, .36), (0, 0, .41), (-.10, 0, .36), (-.134, 0, .25)], .005, M['iron'], seg=6)], x, y, z, 30, s)
def bottle(x, y, z, M, s=1.0, k='cream'): place('bo', [lathe('bo', [(0, 0), (.040, 0), (.044, .01), (.044, .15), (.030, .18), (0, .18)], (0, 0, 0), M[k], seg=20), lathe('bc', [(.033, .172), (.036, .176), (.036, .20), (.022, .205), (.014, .22), (.018, .24), (.012, .255), (0, .258)], (0, 0, 0), M['red'], seg=18)], x, y, z, 0, s)


# ---------------------------------------------------------------- the lodge
def thatchroof(x0, x1, half, z0, ridge, M, out=.55):
    """Straw over bamboo, open underneath."""
    sl = math.hypot(half + out, ridge - z0); an = math.atan2(ridge - z0, half + out)
    for s in (-1, 1):
        v, f, uv = [], [], []; n, m = 30, 10; R = random.Random(4 + s)
        for side in (0, 1):
            for j in range(m + 1):
                for i in range(n + 1): t = j / m; d = .17 * side * (1 - .25 * t); y = s * (half + out) * (1 - t); z = z0 + (ridge - z0) * t; w = (R.uniform(-.05, .05) if j == 0 else R.uniform(-.014, .014)) * side; v.append((x0 + (x1 - x0) * i / n, y + s * math.sin(an) * d, z + math.cos(an) * d + w)); uv.append(((x1 - x0) * i / n / .9, t * sl / .9))
        k = (n + 1) * (m + 1)
        for side in (0, 1):
            for j in range(m):
                for i in range(n): q = side * k + j * (n + 1) + i; c = (q, q + 1, q + n + 2, q + n + 1); f.append(c if (side == 1) == (s < 0) else c[::-1])
        for i in range(n): f.append((i, i + 1, k + i + 1, k + i) if s > 0 else (i + 1, i, k + i, k + i + 1))
        for i in (0, n):
            for j in range(m): a, b = j * (n + 1) + i, (j + 1) * (n + 1) + i; f.append((a, b, k + b, k + a) if (i == 0) == (s > 0) else (b, a, k + a, k + b))
        me = bpy.data.meshes.new('th'); me.from_pydata(v, [], f); o = obj('thatch', me); from lib import _finish; _finish(o, M['thatch'], 'static', 0, None); l = me.uv_layers[0] if me.uv_layers else me.uv_layers.new(name='UVMap'); [setattr(l.data[q.index], 'uv', uv[q.vertex_index]) for q in me.loops]; B = Bones()
        for i in range(190): x = R.uniform(x0 + .02, x1 - .02); y = s * (half + out); a = R.uniform(-.3, .3); B.add([(x, y - s * .05, z0 + .06, .006, .006), (x + .05 * a, y + s * .05, z0 - .01, .008, .008), (x + .14 * a, y + s * R.uniform(.05, .10), z0 - R.uniform(.08, .20), .003, .003)], 4)
        B.done('fringe', M['straw'])
        for i in range(9): x = x0 + .18 + (x1 - x0 - .36) * i / 8; log('rf', (x, s * (half + out - .06), z0 - .045), (x, s * .015, ridge - .070), .038, M['cane'], 12)
        for j in range(4): t = (j + .5) / 4; log('pl', (x0 + .03, s * (half + out) * (1 - t), z0 + (ridge - z0) * t - .020), (x1 - .03, s * (half + out) * (1 - t), z0 + (ridge - z0) * t - .020), .020, M['cane'], 8)
    log('rg', (x0 - .05, 0, ridge - .09), (x1 + .05, 0, ridge - .09), .070, M['cane'], 16); log('rt', (x0 - .02, 0, ridge + .15), (x1 + .02, 0, ridge + .15), .13, M['thatch'], 12)


def rails(P, M, h=1.05, step=1.25):
    """Poles and rope round the edge of the deck, through the corners P."""
    for p, q in zip(P, P[1:]):
        p, q = Vector((*p, 0)), Vector((*q, 0)); n = max(1, round((q - p).length / step)); log('rp', p + Vector((0, 0, h)), q + Vector((0, 0, h)), .045, M['cane'], 16)
        for i in range(n + 1): c = p.lerp(q, i / n); cane(c.x, c.y, -.10, h + .01, .040, M, 'rq', ph=i * .3); lash(c.x, c.y, h - .075, .040, M, n=3)
        for i in range(n):
            a, b = p.lerp(q, i / n), p.lerp(q, (i + 1) / n)
            for z in (.30, .55, .80): tube('ro', [tuple(a.lerp(b, t) + Vector((0, 0, z - .045 * 4 * t * (1 - t)))) for t in np.linspace(0, 1, 7)], .0135, M['rope'], seg=7)


def tree(x, y, z0, z1, r, M, seed=1, cut=-1.2):
    """One of the great trunks that hold the lodge up. The part below the deck is a piece of its own, so it can have less of the light map."""
    for za, zb in ((z0, cut), (cut, z1)): _trunk(x, y, z0, z1, za, zb, r, M, seed)
def _trunk(x, y, z0, z1, za, zb, r, M, seed):
    n, m, back = 40, 16, math.atan2(y, x + 15.35); v, f, uv = [], [], []; tile = 1.6; rep = max(2, round(2 * math.pi * r / tile))      # back is the side nobody can see, which is where the join goes
    for j in range(m + 1):
        z = za + (zb - za) * j / m; t = (z - z0) / (z1 - z0)
        for i in range(n + 1): a = back + 2 * math.pi * i / n; k = r * (1 + .07 * math.sin(5 * a + seed + .5 * t) + .035 * math.sin(11 * a - t * 3)) * (1.25 - .30 * t); v.append((x + k * math.cos(a), y + k * math.sin(a), z)); uv.append((rep * i / n, z / tile, r * i / n * 2 * math.pi, z))
    for j in range(m):
        for i in range(n): p = j * (n + 1) + i; f.append((p, p + 1, p + n + 2, p + n + 1))
    me = bpy.data.meshes.new('tr'); me.from_pydata(v, [], f); me.update(); l = me.uv_layers.new(name='UV0'); g = me.uv_layers.new(name='OWN')
    for q in me.loops: l.data[q.index].uv = uv[q.vertex_index][:2]; g.data[q.index].uv = uv[q.vertex_index][2:]
    from lib import _finish; _finish(obj('trunk', me), M['trunk'], 'static', 0, None, 70)


SKY = (-15.35, 0, 1.6)
def _slice(src, name, a0, a1, e0, e1, px, A=(64, 296), E=(-52, 60), mirror=False):
    """One piece of the painted valley, between these angles (degrees from east, going anticlockwise) and these heights."""
    from PIL import Image
    p = f'{G}/{name}.jpg'
    if not os.path.exists(p) or os.path.getmtime(p) < os.path.getmtime(src):
        Image.MAX_IMAGE_PIXELS = None; im = Image.open(src); W, H = im.size; u = lambda a: (A[1] - a) / (A[1] - A[0]) * W; v = lambda e: (E[1] - e) / (E[1] - E[0]) * H; c = im.crop((round(u(a1)), round(v(e1)), round(u(a0)), round(v(e0)))); c = c.transpose(Image.FLIP_LEFT_RIGHT) if mirror else c; c.resize((px, max(4, round(px * c.size[1] / c.size[0] / 4) * 4)), Image.LANCZOS).save(p, quality=94)
    return p


def shell(name, pic, a0, a1, e0, e1, r, key, n=40, m=24):
    """A piece of a ball round the lodge, with that piece of picture on its inside."""
    mat = picture(key, pic, 1); v, uv, f = [], [], []
    for j in range(m + 1):
        e = rad(e0 + (e1 - e0) * j / m)
        for i in range(n + 1): a = rad(a1 + (a0 - a1) * i / n); v.append((SKY[0] + r * math.cos(e) * math.cos(a), SKY[1] + r * math.cos(e) * math.sin(a), SKY[2] + r * math.sin(e))); uv.append((i / n, j / m))
    for j in range(m):
        for i in range(n): q = j * (n + 1) + i; f.append((q, q + 1, q + n + 2, q + n + 1))
    return backcloth(name, v, f, uv, mat)


def valley(r=66.0):
    """The island outside, all the way round, and the sunrise that goes over the top of it. The side behind the hut is a smaller picture of the same place."""
    E = (-52, 60); P = [_slice(f'{G}/dino_sky.jpg', f'dino_vista{i}', *a, 2048) for i, a in enumerate(((64, 141.333, *E), (141.333, 218.667, *E), (218.667, 296, *E)))]
    for i, a in enumerate(((64, 141.333), (141.333, 218.667), (218.667, 296))): shell(f'sky_{i}', P[i], *a, *E, r, f'divista{i}')
    for i, a in enumerate(((0, 64), (-64, 0))): shell(f'sky_s{i}', _slice(f'{G}/dino_east.jpg', f'dino_side{i}', *a, *E, 1024, A=(-64, 64)), *a, *E, r, f'diside{i}', 30)
    hid = 'look' in sys.argv[0] and not os.environ.get('SUN'); s = shell('sunrise_e', _slice(f'{G}/dino_sune.jpg', 'dino_sunrise_e', -64, 64, *E, 1024, A=(-64, 64)), -64, 64, *E, r - 1.5, 'disunrise_e', 34); s.hide_render = hid
    s = shell('sunrise', _slice(f'{G}/dino_sun.jpg', 'dino_sunrise', 64, 296, -52, 60, 2048), 64, 296, -52, 60, r - 1.5, 'disunrise', 60); s.hide_render = 'look' in sys.argv[0] and not os.environ.get('SUN')
    from PIL import Image
    c = tuple(int(q) for q in np.asarray(Image.open(f'{G}/dino_sky.jpg').convert('RGB').resize((64, 32)))[0].mean(0)); return c
