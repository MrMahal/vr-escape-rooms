"""Set pieces for the Sweet Factory: jars by the hundred, shop counters, a street outside, a gumball machine, lollipops, copper kettles, a glasshouse and a gingerbread house."""
from santa import *
from santa import _I, _finish
import candyart; candyart.make()
from airship import opal
W3 = 3.0; GROUND = -.14; KINDS = 12


def heavens(name, a0, a1, e0, e1, px=3072, R=66.0, at=(-15.35, 0), n=64, m=40, rmin=0):
    """A piece of the evening outside, from a0 to a1 degrees round from +x. Below the skyline it's laid on the ground, so the grass runs right up to the building and stays put as you walk about."""
    src = f'{G}/candy_sky.jpg'; p = f'{G}/candy_vista_{name}.jpg'; EYE = 1.74; U = lambda a: .6013 - (a - 166) / 360
    if not os.path.exists(p) or os.path.getmtime(p) < os.path.getmtime(src):
        _I.MAX_IMAGE_PIXELS = None; im = _I.open(src).convert('RGB'); w, h = im.size; x0 = U(a1) % 1 * w; wd = (a1 - a0) / 360 * w; y0, y1 = (90 - e1) / 180 * h, (90 - e0) / 180 * h; big = _I.new('RGB', (w * 2, h)); big.paste(im, (0, 0)); big.paste(im, (w, 0)); big.crop((round(x0), round(y0), round(x0 + wd), round(y1))).resize((px, round(px * (y1 - y0) / wd / 4) * 4), _I.LANCZOS).save(p, quality=94)
    mat = picture('canvista_' + name, p, 1); v, f, uv = [], [], []; E_ = [e0 + (e1 - e0) * (j / m) for j in range(m + 1)]
    for e in E_:
        for i in range(n + 1):
            a = rad(a1 + (a0 - a1) * i / n); d = EYE / math.tan(rad(-e)) if e < -.2 else 1e9; r, z = (d, GROUND) if d < R else (R * math.cos(rad(e)) if e > 0 else R, GROUND + EYE + (R * math.sin(rad(e)) if e > 0 else R * math.tan(rad(e)))); v.append((at[0] + r * math.cos(a), at[1] + r * math.sin(a), z)); uv.append((i / n, (e - e0) / (e1 - e0)))
    for j in range(m):
        for i in range(n): k = j * (n + 1) + i; f.append((k, k + 1, k + n + 2, k + n + 1))
    return backcloth('sky_' + name, v, f, uv, mat)


def mats():
    M = dict(marble=tex('marble_01', 1.5, tint=(.86, .80, .76), key='canmarble', nor=.15), wood=flat('canwood', (.90, .835, .715), .38), teal=flat('canteal', (.030, .230, .205), .30), plank=tex('fine_grained_wood', 1.2, tint=(.60, .36, .19), key='canplank', nor=.4), crate=tex('weathered_planks', 1.4, tint=(.62, .42, .25), key='cancrate', nor=.7), sack=tex('hessian_230', .5, tint=(.74, .60, .42), key='cansack'), brick=tex('brick_wall_04', 1.3, tint=(.62, .34, .27), key='canbrick', nor=.9), stone=tex('stone_pathway_02', 1.6, tint=(.62, .56, .52), key='canstone', nor=.8),
        gold=flat('cangold', (.93, .66, .28), .24, 1.0), copper=flat('cancopper', (.88, .42, .24), .22, 1.0), steel=flat('cansteel', (.70, .70, .72), .24, 1.0), iron=flat('caniron', (.060, .055, .060), .42, .8), rose=flat('canrose', (.58, .040, .125), .26), pink=flat('canpink', (.90, .385, .480), .34), pale=flat('canpale', (.94, .66, .68), .40), mint=flat('canmint', (.235, .62, .47), .34), lemon=flat('canlemon', (.96, .72, .20), .34), lilac=flat('canlilac', (.50, .36, .76), .36), sky=flat('cansky', (.24, .50, .80), .34), orange=flat('canorange', (.94, .36, .07), .34), cream=flat('cancream', (.93, .85, .70), .42), white=flat('canwhite', (.93, .91, .87), .34), black=flat('canblack', (.024, .018, .022), .34), bone=flat('canbone', (.88, .82, .68), .4), choc=flat('canchoc', (.155, .060, .030), .26), milk2=flat('canmilk2', (.42, .215, .110), .30), ginger=picture('canginger', f'{G}/candy_ginger.jpg', .80), icing=flat('canicing', (.96, .94, .91), .46), wafer=flat('canwafer', (.80, .54, .28), .8), sponge=flat('cansponge', (.86, .62, .32), .95), leaf=flat('canleaf', (.090, .300, .110), .5), rope=flat('canrope', (.66, .50, .30), .95), dough=flat('candough', (.90, .74, .50), .8), syrup=flat('cansyrup', (.50, .030, .070), .10), caramel=flat('cancaramel', (.72, .33, .070), .16),
        glow=flat('canglow', (1, .90, .74), .5, 0, (1, .76, .46), 4.2), milk=flat('canmilk', (1, .92, .80), .4, 0, (1, .78, .50), 2.4), rosy=flat('canrosy', (1, .62, .66), .4, 0, (1, .36, .42), 1.5), iron2=flat('canpipe', (.20, .50, .44), .34))
    for k, n, t in (('paper', 'paper.jpg', .60), ('floor', 'floor.jpg', 1.36), ('tin', 'tin.jpg', .62), ('sign', 'sign.jpg', 0), ('jars', 'jars.jpg', 0), ('heaps', 'heaps.jpg', 0), ('print0', 'poster0.jpg', 0), ('print1', 'poster1.jpg', 0), ('print2', 'poster2.jpg', 0), ('note0', 'notice0.jpg', 0), ('note1', 'notice1.jpg', 0), ('boxes', 'boxes.jpg', 0), ('tiles', 'tiles.jpg', .60), ('border', 'border.jpg', .60), ('hex', 'hex.jpg', 1.00), ('faces', 'faces.jpg', 0), ('swirls', 'swirls.jpg', 0), ('sprinkles', 'sprinkles.jpg', .42), ('lawn', 'lawn.jpg', .55), ('biscuit', 'biscuit.jpg', 1.52)): M[k] = picture('can' + k, f'{G}/candy_{n}', {'jars': .10, 'swirls': .16, 'floor': .30, 'hex': .34, 'tiles': .22, 'border': .22, 'tin': .5, 'heaps': .3}.get(k, .7)); M[k]['tile'] = t
    M['ginger']['tile'] = .8; M['oak'] = M['plank']; M['brass'] = M['gold']; M['red'] = M['rose']; M['glass'] = leafy('canglass', f'{G}/west_glass.png'); M['deep'] = M['rose']; M['green'] = M['leaf']; M['leather'] = M['milk2']; M['spar'] = M['wood']; return M


# ---------------------------------------------------------------- the shop
def jars(L, M, name='jars', lid='gold', seg=18):
    """Glass jars full of sweets, all in one piece. Each is (x, y, z, radius, height, sort, which way its front faces in degrees)."""
    v, f, uv = [], [], []; O = []
    for x, y, z, r, h, k, face in L:
        P = [(r * .93, 0, .0), (r, .014, .03), (r, h * .78, .90), (r * .93, h * .855, .96), (r * .80, h * .90, .995)]; u0, v0 = (k % 2) / 2, 1 - (k // 2 + 1) / 6; b = len(v)
        for q, zz, t in P:
            for i in range(seg + 1): a = rad(face) + math.pi + 2 * math.pi * i / seg; v.append((x + q * math.cos(a), y + q * math.sin(a), z + zz)); uv.append((u0 + .5 * (.003 + .994 * i / seg), v0 + (1 / 6) * (.004 + .992 * t)))
        for j in range(len(P) - 1):
            for i in range(seg): c = b + j * (seg + 1) + i; f.append((c, c + 1, c + seg + 2, c + seg + 1))
        o = lathe('jl', [(r * .80, h * .885), (r * .86, h * .905), (r * .86, h * .975), (r * .80, h * 1.0), (r * .22, h * 1.012), (r * .15, h * 1.03), (r * .20, h * 1.065), (r * .12, h * 1.10), (0, h * 1.105)], (x, y, z), M[lid if isinstance(lid, str) else lid[k % len(lid)]], seg=seg); O.append(o)
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); l = me.uv_layers.new(name='UV0')
    for i, lp in enumerate(me.loops): l.data[i].uv = uv[lp.vertex_index]
    return _finish(obj(name, me), M['jars'], 'static', 0, None, 60)


def heap(x, y, z, rx, ry, h, k, M, n=7, seg=20, tile=.34):
    """A rounded pile of sweets. k: 0 gobstoppers, 1 jelly beans, 2 liquorice, 3 bonbons."""
    v, f, uv = [(x, y, z + h)], [], []; u0, v0 = (k % 2) / 2, 1 - (k // 2 + 1) / 2; U = lambda a, b: (u0 + .25 + max(-.24, min(.24, a / tile / 2)), v0 + .25 + max(-.24, min(.24, b / tile / 2))); uv.append(U(0, 0)); q = random.Random(int(x * 97 + y * 31))
    for j in range(1, n + 1):
        t = j / n
        for i in range(seg): a = 2 * math.pi * i / seg; w = 1 + (q.uniform(-.03, .03) if j < n else 0); v.append((x + rx * t * w * math.cos(a), y + ry * t * w * math.sin(a), z + h * max(0, 1 - t * t) ** .7 + (q.uniform(-.006, .006) if j < n else 0))); uv.append(U(rx * t * math.cos(a), ry * t * math.sin(a)))
    for i in range(seg): f.append((0, 1 + i, 1 + (i + 1) % seg))
    for j in range(n - 1):
        for i in range(seg): a, b = 1 + j * seg + i, 1 + j * seg + (i + 1) % seg; f.append((a, a + seg, b + seg, b))
    me = bpy.data.meshes.new('heap'); me.from_pydata(v, [], f); l = me.uv_layers.new(name='UV0')
    for i, lp in enumerate(me.loops): l.data[i].uv = uv[lp.vertex_index]
    return _finish(obj('heap', me), M['heaps'], 'static', 0, None, 70)


def dish(x, y, z, r, M, k, h=.17, mat='white'):
    """A cake stand with a heap of sweets on it."""
    lathe('ds', [(0, 0), (r * .52, 0), (r * .50, .010), (r * .16, .026), (r * .10, h * .55), (r * .16, h - .022), (r * .94, h - .010), (r, h + .010), (r * .965, h + .010), (r * .92, h), (0, h)], (x, y, z), M[mat], seg=32, smooth=50); heap(x, y, z + h - .0005, r * .90, r * .90, r * .46, k, M)


def counter(x0, x1, y0, y1, h, M, front, drawers=0):
    """A shop counter in painted wood with gilt mouldings and a marble top. Its front faces front along y."""
    yf = y0 if front < 0 else y1; yb = y1 if front < 0 else y0; w = x1 - x0; cx = (x0 + x1) / 2; ins = .05; Y = lambda d: yf - front * (ins - d); cy = (Y(0) + yb) / 2; dp = abs(Y(0) - yb)
    box('cb', (w - 2 * ins, dp, h - .035), (cx, cy, (h - .035) / 2), M['teal'], bevel=.004, grain=False); box('ct', (w, y1 - y0, .035), (cx, (y0 + y1) / 2, h - .0175), M['marble'], bevel=.009); box('ck', (w - 2 * ins + .012, .016, .095), (cx, Y(.008), .0475), M['choc'], bevel=.004, grain=False); box('cg', (w - 2 * ins + .010, .018, .020), (cx, Y(.008), h - .050), M['gold'], bevel=.006, grain=False)
    n = max(1, round(w / .62)); s = (w - 2 * ins) / n
    for i in range(n):
        x = x0 + ins + s * (i + .5); zc = (h - .06 + .095) / 2; ph = h - .06 - .095 - .11; pw = s - .12
        for a, b in ((0, 1), (0, -1)): box('cm', (pw + .012, .014, .012), (x, Y(.0068), zc + b * ph / 2), M['gold'], bevel=.004, grain=False)
        for b in (-1, 1): box('cm', (.012, .014, ph), (x + b * pw / 2, Y(.0066), zc), M['gold'], bevel=.004, grain=False)
        box('cp', (pw - .05, .016, ph - .05), (x, Y(.0062), zc), M['teal'], bevel=.010, grain=False)
    for i in range(n + 1): x = x0 + ins + s * i; x += .028 if i == 0 else -.028 if i == n else 0; lathe('cq', [(0, 0), (.026, 0), (.026, .05), (.018, .08), (.018, h - .19), (.027, h - .16), (.027, h - .125), (0, h - .125)], (x, Y(.010), .025), M['wood'], seg=14)


def shelf(x0, x1, y, z, M, d=.25, face=-1, edge='gold', ups=0, mat='wood'):
    """A painted shelf against a y wall, with a gilt lip."""
    box('sh', (x1 - x0, d, .026), ((x0 + x1) / 2, y + face * d / 2, z - .013), M[mat], bevel=.004, grain=False); box('se', (x1 - x0, .010, .034), ((x0 + x1) / 2, y + face * (d + .004), z - .013), M[edge], bevel=.003, grain=False)
    for i in range(ups): x = x0 + (x1 - x0) * (i + .5) / ups; extrude('sb', [(0, 0), (d * .84, 0), (d * .80, -.022), (d * .34, -.055), (.030, -.15), (0, -.16)][::-1] if face < 0 else [(0, 0), (d * .84, 0), (d * .80, -.022), (d * .34, -.055), (.030, -.15), (0, -.16)][::-1], .026, (x - .013 * (1 if face < 0 else -1), y, z - .0255), M['gold'], rot=(90, 0, -90 if face < 0 else 90), bevel=.003)


def chocbox(x, y, z, s, rot, k, M, h=None, name='cbox', ribbon=None):
    """A box of chocolates, with the picture on its lid."""
    h = h or s * .22; c = ('rose', 'teal', 'cream', 'lilac')[k]; O = [box('xb', (s, s, h * .62), (0, 0, h * .31), M['cream'], bevel=.002, grain=False), box('xl', (s + .008, s + .008, h * .42), (0, 0, h * .79), M[c], bevel=.002, grain=False), plane('xp', s, s, (0, 0, h + .0016), M['boxes'], rot=(-90, 0, 0), uv=((k % 2) / 2 + .002, .5 - .5 * (k // 2) + .002, (k % 2) / 2 + .498, 1 - .5 * (k // 2) - .002))]
    return place(name, O, x, y, z, rot)


def standbox(x, y, z, s, k, M, rot=0, lean=8):
    """The same box stood up on its edge to show its lid."""
    o = chocbox(0, 0, 0, s, 0, k, M, h=.045); o.rotation_euler = (rad(90 - lean), 0, rad(rot)); o.location = (x, y, z + s / 2 * math.cos(rad(lean)) + .005); bpy.context.view_layer.update(); return o


def lolly(x, y, z, r, k, M, rot=0, stick=.30, lean=0, t=None, sm='white'):
    """A lollipop on a stick, swirly on both faces. z is the bottom of the stick."""
    t = t or r * .20; u0, v0 = (k % 3) / 3, .5 - .5 * (k // 3); O = [cyl('ls', max(.0035, r * .055), stick + r * .3, (0, 0, (stick + r * .3) / 2), M[sm], seg=10), cyl('ld', r, t, (0, 0, stick + r), M[('rose', 'mint', 'orange', 'lilac', 'sky', 'lemon')[k]], seg=40, rot=(90, 0, 0), bevel=t * .28)]
    for s in (-1, 1):
        n = 40; v = [(0, 0, 0)] + [(r * .93 * math.cos(2 * math.pi * i / n), 0, r * .93 * math.sin(2 * math.pi * i / n)) for i in range(n)]; me = bpy.data.meshes.new('lf'); me.from_pydata(v, [], [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)]); l = me.uv_layers.new(name='UV0')
        for i, lp in enumerate(me.loops): q = v[lp.vertex_index]; l.data[i].uv = (u0 + (.5 + .49 * q[0] / (r * .93)) / 3, v0 + (.5 + .49 * q[2] / (r * .93)) / 2)
        o = _finish(obj('lf', me), M['swirls'], 'static', 0, None); o.location = (0, s * (t / 2 + .0012), stick + r); o.rotation_euler = (0, 0, 0 if s < 0 else math.pi); O.append(o)
    o = place('lolly', O, x, y, z, rot); o.rotation_euler = (rad(lean), 0, rad(rot)); bpy.context.view_layer.update(); return o


def rockstick(name, a, b, r, M, c='rose', n=None, kind='static', turns=None, seg=16):
    """Seaside rock: a round stick with two stripes wound round it, from a to b."""
    a, b = Vector(a), Vector(b); L = (b - a).length; n = n or max(6, int(L / (r * 1.6))); turns = turns or L / (r * 7); T = (b - a).normalized(); U = T.orthogonal().normalized(); W_ = T.cross(U); v, f, mi = [], [], []
    for j in range(n + 1):
        p = a + T * L * j / n
        for i in range(seg): w = 2 * math.pi * (i / seg + turns * j / n); v.append(tuple(p + (U * math.cos(w) + W_ * math.sin(w)) * r))
    for j in range(n):
        for i in range(seg): q = j * seg + i; p = j * seg + (i + 1) % seg; f.append((q, p, p + seg, q + seg)); mi.append(1 if (i * 4 // seg) % 2 else 0)
    f += [tuple(range(seg))[::-1], tuple(n * seg + i for i in range(seg))]; mi += [0, 0]; o = mesh(name, v, f, M['white'], kind, 50); o.data.materials.append(M[c])
    for p, m in zip(o.data.polygons, mi): p.material_index = m
    return o


def gumballs(x, y, rot, M, H=1.36):
    """A gumball machine on a cast iron leg."""
    O = [lathe('ga', [(0, 0), (.19, 0), (.19, .020), (.10, .050), (.045, .085), (.036, .16), (.050, .20), (.036, .24), (.036, H - .74), (.060, H - .70), (.090, H - .66), (0, H - .66)], (0, 0, 0), M['iron'], seg=28), lathe('gb', [(0, 0), (.155, 0), (.165, .02), (.135, .20), (.150, .225), (.150, .245), (0, .245)], (0, 0, H - .665), M['rose'], seg=32), lathe('gt', [(.120, 0), (.135, .012), (.110, .055), (.050, .085), (.026, .095), (.030, .115), (.018, .135), (0, .140)], (0, 0, H - .095), M['rose'], seg=32), box('gp', (.120, .020, .100), (0, -.148, H - .560), M['gold'], bevel=.008, rot=(-8, 0, 0), grain=False), cyl('gk', .030, .022, (0, -.168, H - .545), M['steel'], seg=20, rot=(82, 0, 0)), box('gK', (.050, .016, .012), (0, -.184, H - .543), M['steel'], bevel=.004, rot=(-8, 0, 30), grain=False), box('gf', (.080, .050, .050), (0, -.160, H - .640), M['gold'], bevel=.010, grain=False)]
    s = .188; n, g = 14, 30; v, f, uv = [], [], []      # the globe, full of gobstoppers
    for j in range(n + 1):
        t = -1.18 + 2.36 * j / n
        for i in range(g + 1): a = 2 * math.pi * i / g + math.pi / 2; v.append((s * math.cos(t) * math.cos(a), s * math.cos(t) * math.sin(a), s * math.sin(t))); uv.append((.0 + .5 * (.003 + .994 * i / g), 1 - 3 / 6 + (1 / 6) * (.02 + .96 * j / n)))
    for j in range(n):
        for i in range(g): k = j * (g + 1) + i; f.append((k, k + 1, k + g + 2, k + g + 1))
    me = bpy.data.meshes.new('gg'); me.from_pydata(v, [], f); l = me.uv_layers.new(name='UV0')
    for i, lp in enumerate(me.loops): l.data[i].uv = uv[lp.vertex_index]
    o = _finish(obj('gg', me), M['jars'], 'static', 0, None, 80); o.location = (0, 0, H - .245); O.append(o); return place('gumballs', O, x, y, 0, rot)


def bunting(a, b, M, n=12, sag=.22, s=.15, cols=('pink', 'lemon', 'mint', 'white', 'sky', 'rose'), face=None):
    """Little flags on a string."""
    a, b = Vector(a), Vector(b); P = [a.lerp(b, t) - Vector((0, 0, sag * 4 * t * (1 - t))) for t in np.linspace(0, 1, n * 2 + 1)]; tube('bs', [tuple(p) for p in P], .0035, M['rope'], seg=1); G_ = {}
    for i in range(n):
        p, q = P[2 * i], P[2 * i + 2]; d = (q - p).normalized(); m = (p + q) / 2; w = s * .46; G_.setdefault(cols[i % len(cols)], []).append([tuple(m - d * w - Vector((0, 0, .004))), tuple(m + d * w - Vector((0, 0, .004))), tuple(m - Vector((0, 0, s * 1.15)))])
    nrm = (b - a).cross(Vector((0, 0, 1))).normalized() * .002
    for c, L in G_.items():
        v, f = [], []
        for t in L: k = len(v); v += [tuple(Vector(p) + nrm) for p in t] + [tuple(Vector(p) - nrm) for p in t]; f += [(k, k + 1, k + 2)[::-1], (k + 3, k + 4, k + 5)] + [(k + i, k + (i + 1) % 3, k + 3 + (i + 1) % 3, k + 3 + i)[::1] for i in range(3)]
        mesh('bf', v, f, M[c])


def advert(axis, pos, a, z, k, M, face, w=.62, h=.84, mat='print'):
    rot = {('y', -1): 0, ('x', 1): 90, ('y', 1): 180, ('x', -1): -90}[(axis, face)]; box('fp', SZ(axis, .026, w + .07, h + .07), AX(axis, pos, face, .013, a, z), M['gold'], bevel=.008, grain=False); plane('fa', w, h, AX(axis, pos, face, .0276, a, z), M[f'{mat}{k}'], rot=(0, 0, rot))


def street(M, y=-9.9, cx=1.25):
    """The road outside, and the houses over the way."""
    h = 8.5; w = 15; z = GROUND - .02; v = [(cx + w / 2, y, z), (cx - w / 2, y, z), (cx - w / 2, y, z + h), (cx + w / 2, y, z + h)]; backcloth('terrace', v, [(0, 1, 2, 3)[::-1]], [(1, 0), (0, 0), (0, 1), (1, 1)], leafy('canterrace_vista', f'{G}/candy_street.png')); p = f'{G}/candy_road_vista.jpg'
    if not os.path.exists(p):
        W_, H_ = 2048, 1024; t = _I.open(f"{os.environ['ASSETS']}/tex/stone_pathway_02_diff.jpg").convert('RGB').resize((340, 340), _I.LANCZOS); im = _I.new('RGB', (W_, H_)); [im.paste(t, (i, j)) for i in range(0, W_, 340) for j in range(0, H_, 340)]; a = np.asarray(im, 'f4') / 255; a = a / a.mean() * .50; q = np.linspace(0, 1, H_)[:, None, None]; x = np.linspace(0, 1, W_)[None, :, None]; a = a * np.array((1.14, .94, .88)); flag = ((q < .20) | (q > .86)) * 1.0; a = a * (1 - flag) + flag * (np.array((.72, .62, .58)) * (.92 + .16 * candyart.cloudy(W_, H_, (200, 60, 20), 3)[..., None]) * (1 - .30 * ((np.abs((x * 24) % 1 - .5) > .478) | (np.abs((q * 30) % 1 - .5) > .46)))); kerb = ((np.abs(q - .205) < .006) | (np.abs(q - .855) < .006)) * 1.0; a = a * (1 - kerb) + np.array((.84, .76, .70)) * kerb
        for c in (.13, .36, .52, .77, .92): a = a + np.exp(-(((x - c) / .045) ** 2 + ((q - .10) / .16) ** 2)) * np.array((.34, .20, .06))
        candyart.rgb(a * (.82 + .2 * (1 - q))).save(p, quality=92)
    v = [(cx - w / 2, y, z), (cx + w / 2, y, z), (cx + w / 2, -3.1, z), (cx - w / 2, -3.1, z)]; return backcloth('road', v, [(0, 1, 2, 3)[::-1]], [(0, 1), (1, 1), (1, 0), (0, 0)], picture('canroad', p, 1))


def bow_window(x0, x1, z0, z1, pos, M, d=.15, out=.52):
    """A shop's bow window in the south wall: three sides of little panes, with a deep ledge to put things on."""
    w = x1 - x0; cx = (x0 + x1) / 2; yi, ye = pos, pos - d; k = .46; A = [(x0, ye), (x0 + k, ye - out), (x1 - k, ye - out), (x1, ye)]; T = M['teal']
    for s, x in ((-1, x0), (1, x1)): box('wj', (.060, d + .02, z1 - z0 + .08), (x - s * .026, (yi + ye) / 2 + .008, (z0 + z1) / 2), M['wood'], bevel=.006, grain=False); box('wa', (.110, .034, z1 - z0 + .22), (x + s * .050, yi + .016, (z0 + z1) / 2), M['wood'], bevel=.010, grain=False)
    box('wh', (w + .30, .050, .150), (cx, yi + .024, z1 + .070), M['wood'], bevel=.012, grain=False); box('wc', (w + .36, .080, .034), (cx, yi + .038, z1 + .158), M['gold'], bevel=.010, grain=False)
    L = [(x0 - .10, yi + .10), (x0 - .10, yi + .001), (x0 - .002, yi + .001)] + A + [(x1 + .002, yi + .001), (x1 + .10, yi + .001), (x1 + .10, yi + .10)]; extrude('wl', L, .050, (0, 0, z0 - .050), M['marble'], bevel=.006); box('wb', (w + .16, .030, .090), (cx, yi + .014, z0 - .098), M['wood'], bevel=.006, grain=False)
    C_ = [(x0 + .004, yi - .002)] + A + [(x1 - .004, yi - .002)]; extrude('wt', C_, .040, (0, 0, z1 - .004), M['wood'])
    for (a, b), n in zip(zip(A, A[1:]), (2, 5, 2)):
        a, b = Vector(a), Vector(b); D_ = (b - a); l = D_.length; rot = math.degrees(math.atan2(D_.y, D_.x)); at = lambda t, z: (a.x + D_.x * t, a.y + D_.y * t, z)
        for i in range(n + 1): t = i / n; e = i in (0, n); box('wv', (.062 if e else .024, .050 if e else .034, z1 - z0), at(t, (z0 + z1) / 2), T, bevel=.005, rot=(0, 0, rot), grain=False)
        for z, q in ((z0 + .030, .060), (z1 - .034, .060), *((z0 + (z1 - z0) * f, .022) for f in (.25, .5, .75))): box('wr', (l, .040 if q > .05 else .030, q), at(.5, z), T, bevel=.004, rot=(0, 0, rot), grain=False)
    return [(cx + a, ye - out * .45) for a in (-.6, 0, .6)]


def shopdoor(x, M, w=1.02, h=2.26):
    """The way you came in, shut now, with a bell on a spring over it."""
    T, W_, g = M['teal'], M['wood'], M['gold']; X = x - .012; [box('ds', (.046, .125, h), (X - .010, s * (w / 2 - .062), h / 2), T, bevel=.006, grain=False) for s in (-1, 1)]; [box('dr', (.046, w - .24, b - a), (X - .010, 0, (a + b) / 2), T, bevel=.006, grain=False) for a, b in ((.0, .22), (.86, 1.00), (h - .14, h))]; box('dp', (.020, w - .24, .66), (X - .002, 0, .54), T, bevel=0, grain=False); box('dq', (.034, w - .40, .50), (X - .008, 0, .54), T, bevel=.014, grain=False)
    plane('dg', w - .24, h - 1.13, (X - .004, 0, (1.0 + h - .14) / 2), M['milk'], rot=(0, 0, -90)); [box('dm', (.030, .020, h - 1.13), (X - .012, a, (1.0 + h - .14) / 2), T, bevel=.003, grain=False) for a in (-.13, .13)]; [box('dm', (.029, w - .24, .020), (X - .012, 0, z), T, bevel=.003, grain=False) for z in (1.37, 1.75)]
    for s in (-1, 1): box('da', (.050, .125, h + .10), (x - .024, s * (w / 2 + .060), (h + .10) / 2), W_, bevel=.010, grain=False)
    box('dh', (.060, w + .36, .17), (x - .028, 0, h + .145), W_, bevel=.012, grain=False); box('dc', (.095, w + .44, .036), (x - .045, 0, h + .245), g, bevel=.010, grain=False); sphere('dk', .030, (X - .085, -.40, 1.02), g, seg=20); cyl('dK', .010, .07, (X - .050, -.40, 1.02), g, seg=10, rot=(0, 90, 0)); box('dl', (.010, .18, .060), (X - .038, 0, .93), g, bevel=.003, grain=False)
    tube('bc', [(x - .03, .30, h - .02), (x - .13, .30, h + .02), (x - .17, .30, h - .03), (x - .15, .30, h - .07), (x - .12, .30, h - .05), (x - .135, .30, h - .02)], .005, g, seg=2); lathe('bb', [(.050, 0), (.046, .010), (.034, .036), (.024, .062), (.010, .074), (0, .076)], (x - .145, .30, h - .165), g, seg=22); sphere('bt', .011, (x - .145, .30, h - .168), g, seg=10)
    return o if False else None


def chocway(x, M, side, half=.95, top=2.46):
    """The opening the giant chocolate bar stands in, seen from the shop (side 1) or from the works (side -1)."""
    X = x; g, W_ = M['gold'], M['wood']
    for s in (-1, 1): box('ca', (.075, .190, top + .02), (X + side * .030, s * (half + .070), (top + .02) / 2), W_, bevel=.012, grain=False); box('cg', (.084, .026, top + .01), (X + side * .034, s * (half + .070), (top + .01) / 2), g, bevel=.007, grain=False); box('cf', (.100, .225, .22), (X + side * .040, s * (half + .070), .11), W_, bevel=.012, grain=False)
    box('ch', (.080, 2 * half + .33, .150), (X + side * .032, 0, top + .055), W_, bevel=.012, grain=False); box('cG', (.088, 2 * half + .33, .024), (X + side * .036, 0, top + .050), g, bevel=.007, grain=False)


def grille(x, w, M, d=.20):
    """A brass grating in the floor, for the chocolate to go down."""
    box('gd', (d, w, .003), (x, 0, .0015), M['choc'], bevel=0, grain=False); [box('ge', (.016, w, .008), (x + s * (d / 2 - .008), 0, .004), M['gold'], bevel=.002, grain=False) for s in (-1, 1)]; n = int(w / .05); O = [box('gb', (d - .03, .012, .0065), (x, -w / 2 + w * (i + .5) / n, .0034), M['gold'], bevel=0, grain=False) for i in range(n)]; join('grille', O)
