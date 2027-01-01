"""Set pieces for the Sweet Factory: jars by the hundred, shop counters, a street outside, a gumball machine, lollipops, copper kettles, a glasshouse and a gingerbread house."""
from santa import *
from santa import _I, _finish
import candyart; candyart.make()
from airship import opal
W3 = 3.0; GROUND = -.14; KINDS = 12


def heavens(name, a0, a1, e0, e1, px=3072, R=66.0, at=(-15.35, 0), n=64):
    """A piece of the evening outside, from a0 to a1 degrees round from +x. Below the skyline it's laid on the ground, so the grass runs right up to the building and stays put as you walk about."""
    src = f'{G}/candy_sky.jpg'; p = f'{G}/candy_vista_{name}.jpg'; EYE = 1.74; U = lambda a: .6013 - (a - 166) / 360
    if not os.path.exists(p) or os.path.getmtime(p) < os.path.getmtime(src):
        _I.MAX_IMAGE_PIXELS = None; im = _I.open(src).convert('RGB'); w, h = im.size; x0 = U(a1) % 1 * w; wd = (a1 - a0) / 360 * w; y0, y1 = (90 - e1) / 180 * h, (90 - e0) / 180 * h; big = _I.new('RGB', (w * 2, h)); big.paste(im, (0, 0)); big.paste(im, (w, 0)); big.crop((round(x0), round(y0), round(x0 + wd), round(y1))).resize((px, round(px * (y1 - y0) / wd / 4) * 4), _I.LANCZOS).save(p, quality=94)
    mat = picture('canvista_' + name, p, 1); v, f, uv = [], [], []; E_ = sorted({e0, e1, *[e for e in (-32, -28, -24, -20.5, -17.5, -15, -13, -11, -9.5, -8, -7, -6, -5, -4.3, -3.6, -3, -2.5, -2.1, -1.8, -1.51, 0, 3, 6, 10, 14, 18, 23, 28, 33, 38, 43, 48, 54, 60, 66, 72, 78, 84, 88) if e0 < e < e1]}); m = len(E_) - 1
    for e in E_:
        for i in range(n + 1):
            a = rad(a1 + (a0 - a1) * i / n); d = EYE / math.tan(rad(-e)) if e < -1.5 else 1e9; r, z = (d, GROUND) if d < R else (R * math.cos(rad(e)) if e > 0 else R, GROUND + EYE + (R * math.sin(rad(e)) if e > 0 else R * math.tan(rad(e)))); v.append((at[0] + r * math.cos(a), at[1] + r * math.sin(a), z)); uv.append((i / n, (e - e0) / (e1 - e0)))
    for j in range(m):
        for i in range(n): k = j * (n + 1) + i; f.append((k, k + 1, k + n + 2, k + n + 1))
    return backcloth('sky_' + name, v, f, uv, mat)


def hammered(name, tint, key, tile=.36, cells=15, px=1024):
    """Beaten metal: every blow of the hammer leaves a shallow dish, so it catches the light in a hundred places. Drawn here, and it repeats without a seam."""
    p = f'{ASSETS}/tex/{name}'
    if not os.path.exists(p + '_nor.jpg'):
        q = np.random.default_rng(7); c = (np.stack(np.meshgrid(np.arange(cells), np.arange(cells)), -1).reshape(-1, 2) + .5 + q.uniform(-.34, .34, (cells * cells, 2))) / cells; y, x = np.mgrid[0:px, 0:px] / px; d = np.full((px, px), 9.0); who = np.zeros((px, px), int)
        for i, (a, b) in enumerate(c): u = (x - a + .5) % 1 - .5; v = (y - b + .5) % 1 - .5; e = u * u + v * v; m = e < d; d[m] = e[m]; who[m] = i
        h = d * cells * cells; k = np.exp(-np.arange(-8, 9) ** 2 / 18.0); k /= k.sum(); soft = lambda g: sum(w * np.roll(np.roll(g, i, 0), 0, 1) for i, w in zip(range(-8, 9), k)); h = soft(soft(h).T).T; gx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * px / cells * .085; gy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * px / cells * .085; n = np.stack([-gx, gy, np.ones_like(h)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True); _I.fromarray(((n * .5 + .5) * 255).round().astype(np.uint8)).save(p + '_nor.jpg', quality=95)
        t = .90 + .10 * q.random(cells * cells)[who] - .16 * np.clip(h - .28, 0, .3) / .3; _I.fromarray((np.clip(np.stack([t] * 3, -1), 0, 1) * 255).astype(np.uint8)).save(p + '_diff.jpg', quality=94)
    M = tex(name, tile, tint=tint, key=key, rough=.27); next(n for n in M.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Metallic'].default_value = 1.0; return M


def mats():
    M = dict(marble=tex('marble_01', 1.5, tint=(.86, .80, .76), key='canmarble', nor=.15), wood=flat('canwood', (.90, .835, .715), .38), teal=flat('canteal', (.030, .230, .205), .30), plank=tex('fine_grained_wood', 1.2, tint=(.60, .36, .19), key='canplank', nor=.4), crate=tex('weathered_planks', 1.4, tint=(.62, .42, .25), key='cancrate', nor=.7), sack=tex('hessian_230', .5, tint=(.74, .60, .42), key='cansack'), brick=tex('brick_wall_04', 1.3, tint=(.62, .34, .27), key='canbrick', nor=.9), stone=tex('stone_pathway_02', 1.6, tint=(.62, .56, .52), key='canstone', nor=.8),
        gold=flat('cangold', (.93, .66, .28), .24, 1.0), copper=hammered('hammered', (.98, .50, .29), 'cancopper'), steel=flat('cansteel', (.70, .70, .72), .24, 1.0), iron=flat('caniron', (.060, .055, .060), .42, .8), rose=flat('canrose', (.58, .040, .125), .26), pink=flat('canpink', (.90, .385, .480), .34), pale=flat('canpale', (.94, .66, .68), .40), mint=flat('canmint', (.235, .62, .47), .34), lemon=flat('canlemon', (.96, .72, .20), .34), lilac=flat('canlilac', (.50, .36, .76), .36), sky=flat('cansky', (.24, .50, .80), .34), orange=flat('canorange', (.94, .36, .07), .34), cream=flat('cancream', (.93, .85, .70), .42), white=flat('canwhite', (.93, .91, .87), .34), black=flat('canblack', (.024, .018, .022), .34), bone=flat('canbone', (.88, .82, .68), .4), choc=flat('canchoc', (.155, .060, .030), .26), milk2=flat('canmilk2', (.42, .215, .110), .30), ginger=picture('canginger', f'{G}/candy_ginger.jpg', .80), icing=flat('canicing', (.96, .94, .91), .46), wafer=flat('canwafer', (.80, .54, .28), .8), sponge=flat('cansponge', (.86, .62, .32), .95), leaf=flat('canleaf', (.090, .300, .110), .5), rope=flat('canrope', (.66, .50, .30), .95), dough=flat('candough', (.90, .74, .50), .8), syrup=flat('cansyrup', (.50, .030, .070), .10), caramel=flat('cancaramel', (.72, .33, .070), .16),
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
    h = 8.5; w = 15; z = GROUND + .02; v = [(cx + w / 2, y, z), (cx - w / 2, y, z), (cx - w / 2, y, z + h), (cx + w / 2, y, z + h)]; backcloth('terrace', v, [(0, 1, 2, 3)[::-1]], [(0, 0), (1, 0), (1, 1), (0, 1)], leafy('canterrace_vista', f'{G}/candy_street.png')); p = f'{G}/candy_road_vista.jpg'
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
    L = [(x0 - .10, yi + .10), (x0 - .10, yi + .001), (x0 - .002, yi + .001)] + A + [(x1 + .002, yi + .001), (x1 + .10, yi + .001), (x1 + .10, yi + .10)]; extrude('wl', L, .050, (0, 0, z0 - .025), M['marble'], bevel=.006); box('wb', (w + .16, .030, .090), (cx, yi + .014, z0 - .098), M['wood'], bevel=.006, grain=False)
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


# ---------------------------------------------------------------- the works
FACE_ROT = {('y', -1): 0, ('x', 1): 90, ('y', 1): 180, ('x', -1): -90}


def tiled(axis, pos, a0, a1, H, M, face, gaps=(), dado=2.02):
    """Cream brick tiles to above head height, a pink border, and painted brick over that."""
    G_ = [(g0, g1, -1, h) for g0, g1, h in gaps]; wall(axis, pos, a0, a1, 0, dado, M['tiles'], G_, face=face); wall(axis, pos, a0, a1, dado, dado + .15, M['border'], G_, face=face); wall(axis, pos, a0, a1, dado + .15, H, M['brick'], G_, face=face); low = [g[:2] for g in gaps]; hi = [g[:2] for g in gaps if g[2] > dado - .03]
    run(axis, pos, a0, a1, .06, .12, .022, M['teal'], face, .006, low); run(axis, pos, a0, a1, dado, .026, .021, M['mint'], face, .008, hi); run(axis, pos, a0, a1, dado + .15, .030, .034, M['mint'], face, .009, hi); run(axis, pos, a0, a1, H - .045, .09, .060, M['wood'], face, .012)


def dial(x, y, z, rot, r, k, M, tilt=0, stem=0):
    """A brass gauge. Its face looks along -y at rot 0."""
    u0, v0 = (k % 2) / 2, .5 - .5 * (k // 2); n = 36; v = [(0, 0, 0)] + [(r * .90 * math.cos(2 * math.pi * i / n), 0, r * .90 * math.sin(2 * math.pi * i / n)) for i in range(n)]; me = bpy.data.meshes.new('df'); me.from_pydata(v, [], [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)]); l = me.uv_layers.new(name='UV0')
    for i, lp in enumerate(me.loops): q = v[lp.vertex_index]; l.data[i].uv = (u0 + .5 * (.5 + .485 * q[0] / (r * .90)), v0 + .5 * (.5 + .485 * q[2] / (r * .90)))
    f = _finish(obj('df', me), M['faces'], 'static', 0, None); f.location = (0, -.030, 0); O = [f, lathe('db', [(0, 0), (r * .98, 0), (r, .008), (r, .030), (r * .97, .040), (r * .90, .038), (r * .895, .0285), (0, .0285)], (0, 0, 0), M['gold'], seg=36, rot=(90, 0, 0))]
    if stem: O.append(cyl('ds', .012, stem, (0, .012, -r - stem / 2 + .004), M['gold'], seg=14))
    o = place('dial', O, x, y, z, rot); o.rotation_euler = (rad(tilt), 0, rad(rot)); bpy.context.view_layer.update(); return o


def pipe(P, r, M, mat='copper', flange=.9, ends=True, off=.0):
    """A run of pipe with rounded corners and bolted joints."""
    P = [Vector(p) for p in P]; Q = [P[0]]
    for a, b, c in zip(P, P[1:], P[2:]): d, e = (b - a).normalized(), (c - b).normalized(); k = min(r * 2.6, (b - a).length * .45, (c - b).length * .45); s, t = b - d * k, b + e * k; Q += [((1 - q) ** 2) * s + 2 * q * (1 - q) * b + q * q * t for q in np.linspace(0, 1, 7)]
    Q.append(P[-1]); O = [mus_tube([tuple(q) for q in Q], r, M[mat])]
    def ring(p, d, w=.020): o = cyl('pf', r * 1.42, w, (0, 0, 0), M['gold' if mat == 'copper' else 'steel'], seg=20, bevel=.003); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = d.to_track_quat('Z', 'Y'); o.location = p; bpy.context.view_layer.update(); O.append(o)
    for i, (a, b) in enumerate(zip(P, P[1:])):
        L = (b - a).length; d = (b - a).normalized(); n = int(L / flange)
        for j in range(1, n + 1): ring(a + d * (L * j / (n + 1)), d)
        if ends and i == 0: ring(a + d * .011, d)
        if ends and i == len(P) - 2: ring(b - d * .011, d)
    return O


def mus_tube(P, r, mat, seg=14):
    from mus import tube as round_
    return round_('pp', P, r, mat, seg)


def valve(x, y, z, rot, r, M, col='rose', tilt=0):
    """A little spoked handwheel on a stem, facing -y at rot 0."""
    O = [cyl('vs', r * .13, .07, (0, -.035, 0), M['gold'], seg=12, rot=(90, 0, 0)), sphere('vh', r * .20, (0, -.070, 0), M['gold'], seg=14)]; n = 28; t = tube('vr', [(r * math.cos(2 * math.pi * i / n), -.066, r * math.sin(2 * math.pi * i / n)) for i in range(n)], r * .13, M[col], seg=2, cyclic=True); O.append(t)
    for i in range(3): O.append(cyl('vp', r * .075, 2 * r, (0, -.066, 0), M[col], seg=8, rot=(0, 60 * i, 0)))
    o = place('valve', O, x, y, z, rot); o.rotation_euler = (rad(tilt), 0, rad(rot)); bpy.context.view_layer.update(); return o


def kettle(x, y, M, r=.60, h=.94, H=3.4):
    """The great copper sugar pan, on its brick hearth, with a paddle that hangs from a gearbox in the roof and goes round and round."""
    lathe('kb', [(0, 0), (r * 1.04, 0), (r * 1.04, .30), (r * 1.0, .335), (0, .335)], (x, y, 0), M['brick'], seg=40); lathe('kg', [(r * 1.0, .335), (r * 1.10, .335), (r * 1.12, .350), (r * 1.10, .372), (r * .98, .372)], (x, y, 0), M['iron'], seg=40)
    lathe('kk', [(r * .60, .345), (r * .82, .40), (r * .965, .52), (r * 1.0, .66), (r * 1.0, h - .05), (r * 1.055, h - .025), (r * 1.065, h - .005), (r * 1.045, h + .012), (r * .985, h + .004), (r * .955, h - .04), (r * .95, h - .16)], (x, y, 0), M['copper'], seg=56, smooth=50); lathe('kr', [(r * 1.0, .66), (r * 1.022, .668), (r * 1.022, .705), (r * 1.0, .713)], (x, y, 0), M['gold'], seg=56)
    O = [sphere('kv', .011, (x + r * 1.020 * math.cos(a), y + r * 1.020 * math.sin(a), .6865), M['gold'], seg=8) for a in np.linspace(0, 2 * math.pi, 29)[:-1]]; join('rivets', O); q = random.Random(4); n, g = 7, 48; v, f = [(x, y, h - .135)], []
    for j in range(1, n + 1):
        for i in range(g): a = 2 * math.pi * i / g; t = j / n; v.append((x + r * .953 * t * math.cos(a), y + r * .953 * t * math.sin(a), h - .13 + .007 * math.sin(a * 2 + t * 9) * t * (1 - t * .8)))
    for i in range(g): f.append((0, 1 + i, 1 + (i + 1) % g))
    for j in range(n - 1):
        for i in range(g): a, b = 1 + j * g + i, 1 + j * g + (i + 1) % g; f.append((a, a + g, b + g, b))
    mesh('syrup', v, f, M['caramel'], 'static', 80)
    for s in (-1, 1): c = (x + s * r * 1.04, y); tube('kh', [(c[0], c[1] - .11, .80), (c[0] + s * .065, c[1] - .09, .80), (c[0] + s * .080, c[1], .80), (c[0] + s * .065, c[1] + .09, .80), (c[0], c[1] + .11, .80)], .013, M['gold'], seg=3)
    box('kd', (.20, .030, .16), (x, y - r * 1.045, .18), M['iron'], bevel=.006, grain=False); box('kl', (.14, .010, .035), (x, y - r * 1.045 - .016, .15), M['glow'], bevel=0, grain=False); [box('kq', (.010, .014, .10), (x + d * .045, y - r * 1.045 - .018, .18), M['iron'], bevel=0, grain=False) for d in (-1, 0, 1)]
    # the gearbox, and the paddle under it
    Z = H; box('ge', (.34, .24, .20), (x, y, Z - .10), M['iron2'], bevel=.018, grain=False); cyl('gf', .10, .06, (x, y, Z - .225), M['gold'], seg=26, bevel=.006); cyl('gm', .085, .30, (x + .30, y, Z - .11), M['steel'], seg=26, rot=(0, 90, 0), bevel=.012)
    O = [cyl('ps', .020, Z - .25 - h + .12, (x, y, (Z - .25 + h - .12) / 2), M['steel'], seg=16), cyl('pc', .042, .10, (x, y, h + .46), M['gold'], seg=20, bevel=.006)]
    for s in (-1, 1): O += [tube('pa', [(x, y, h + .46), (x + s * r * .42, y, h + .40), (x + s * r * .66, y, h + .16), (x + s * r * .68, y, h - .09)], .014, M['steel'], seg=4), box('pb', (.16, .024, .10), (x + s * r * .56, y, h - .095), M['plank'], bevel=.005, rot=(0, 0, 12 * s))]
    o = join('paddle', O, 'move', (x, y, h + .46)); o.visible_shadow = o.visible_diffuse = False  # it goes round, so it mustn't leave its shadow behind
    return o


def rollers(x0, x1, y, z, w, M, h=.88):
    """A conveyor: a dark belt over rollers, between painted rails."""
    L = x1 - x0; cx = (x0 + x1) / 2; box('be', (L, w, .014), (cx, y, z - .007), M['black'], bevel=.003, grain=False); box('bu', (L, w - .04, .010), (cx, y, z - .100), M['black'], bevel=0, grain=False)
    for s in (-1, 1): box('br', (L, .034, .110), (cx, y + s * (w / 2 + .020), z - .040), M['iron2'], bevel=.008, grain=False); box('bg', (L, .012, .018), (cx, y + s * (w / 2 + .038), z - .040), M['gold'], bevel=.004, grain=False)
    n = max(2, round(L / .22)); O = []
    for i in range(n + 1): x = x0 + .05 + (L - .10) * i / n; O += [cyl('bo', .032, w, (x, y, z - .050), M['steel'], seg=14, rot=(90, 0, 0))] + [cyl('bc', .019, .010, (x, y + s * (w / 2 + .042), z - .050), M['gold'], seg=12, rot=(90, 0, 0)) for s in (-1, 1)]
    join('rollers', O); m = max(2, round(L / 1.1))
    for i in range(m + 1):
        x = x0 + .10 + (L - .20) * i / m
        for s in (-1, 1): box('bl', (.060, .040, z - .09), (x, y + s * (w / 2 + .010), (z - .09) / 2), M['iron2'], bevel=.008, grain=False); cyl('bf', .050, .016, (x, y + s * (w / 2 + .010), .008), M['iron'], seg=18, bevel=.003)
        box('bx', (.036, w - .02, .036), (x, y, .20), M['iron2'], bevel=.006, grain=False)


def moulder(x, y, rot, M, z=.88):
    """The machine that makes them: a pink cabinet with a copper funnel on top, and a hatch the belt comes out of."""
    O = [box('ma', (.62, .84, 1.50), (0, 0, .75), M['pink'], bevel=.035, grain=False), box('mb', (.66, .88, .10), (0, 0, .05), M['choc'], bevel=.012, grain=False), box('mc', (.645, .865, .05), (0, 0, 1.28), M['gold'], bevel=.010, grain=False), lathe('mf', [(0, 0), (.085, 0), (.085, .10), (.30, .36), (.318, .372), (.305, .385), (.285, .372), (0, .22)], (0, 0, 1.485), M['copper'], seg=40, smooth=50)]
    return place('moulder', O, x, y, 0, rot)


def churn(x, y, M, s=1.0):
    """A steel milk churn."""
    lathe('ch', [(0, 0), (.150, 0), (.158, .012), (.155, .05), (.155, .40), (.150, .43), (.095, .52), (.090, .56), (.112, .60), (.116, .615), (.112, .625), (.118, .632), (.118, .655), (.060, .672), (.030, .690), (.034, .712), (0, .720)], (x, y, 0), M['steel'], seg=34, smooth=50).scale = (s, s, s); bpy.context.view_layer.update()
    for d in (-1, 1): tube('cj', [(x + d * .100 * s, y, .55 * s), (x + d * .175 * s, y, .55 * s), (x + d * .180 * s, y, .47 * s), (x + d * .148 * s, y, .44 * s)], .009 * s, M['steel'], seg=3)


def crateful(x, y, rot, k, M, w=.52, d=.38, h=.30, z=0):
    """A wooden crate heaped with sweets."""
    t = .018; O = [box('cc', (w, d, t), (0, 0, t / 2), M['crate'], bevel=.002)]
    for i in range(3): zz = t + .045 + i * (h - .05) / 3 + .01; O += [box('cs', (w, t, .080), (0, s * (d / 2 - t / 2), zz), M['crate'], bevel=.003) for s in (-1, 1)] + [box('cs', (t, d - 2 * t, .080), (s * (w / 2 - t / 2), 0, zz), M['crate'], bevel=.003) for s in (-1, 1)]
    for a in (-1, 1):
        for b in (-1, 1): O.append(box('cp', (.030, .030, h - .03), (a * (w / 2 - t - .014), b * (d / 2 - t - .014), t + (h - .05) / 2), M['plank'], bevel=.002))
    O.append(heap(0, 0, h * .60, w / 2 - t, d / 2 - t, .11, k, M, n=6, seg=24, tile=.42)); O.append(box('ci', (w - 2 * t, d - 2 * t, .01), (0, 0, h * .60 - .004), M['choc'], bevel=0, grain=False)); return place('crateful', O, x, y, z, rot)


def rooflight(x0, x1, y0, y1, H, M, up=.42, n=3, sky='dusk'):
    """A skylight: a white shaft up to panes with the evening over them."""
    for a, b, c, d in ((x0, x1, y0, y0), (x0, x1, y1, y1)): wall('y', c, a, b, H, H + up, M['white'], face=1 if c == y0 else -1)
    for c in (x0, x1): wall('x', c, y0, y1, H, H + up, M['white'], face=1 if c == x0 else -1)
    z = H + up; backcloth('pane', [(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], [(3, 2, 1, 0)], [(0, 0), (1, 0), (1, 1), (0, 1)], picture('candusk_vista', f'{G}/candy_dusk.jpg', 1))
    for i in range(n + 1): box('sb', (.034, y1 - y0, .050), (x0 + (x1 - x0) * i / n, (y0 + y1) / 2, z - .030), M['wood'], bevel=.005, grain=False)
    m = max(2, round((y1 - y0) / .55)); [box('sc', (x1 - x0, .028, .046), ((x0 + x1) / 2, y0 + (y1 - y0) * i / m, z - .030), M['wood'], bevel=.005, grain=False) for i in range(m + 1)]
    for s in (-1, 1): box('sf', (x1 - x0 + .16, .080, .040), ((x0 + x1) / 2, (y0 if s < 0 else y1) + s * .040, H - .019), M['wood'], bevel=.010, grain=False); box('sf', (.080, y1 - y0, .040), ((x0 if s < 0 else x1) + s * .040, (y0 + y1) / 2, H - .019), M['wood'], bevel=.010, grain=False)


def girders(xs, M, W=W3, H=3.4, h=.18, w=.11):
    """Painted steel beams across the ceiling, with rivets."""
    for x in xs:
        for z, hh, ww in ((H - .010, .020, w), (H - h + .010, .020, w), (H - h / 2, h - .03, .022)): box('ib', (ww, 2 * W - .02, hh), (x, 0, z), M['iron2'], bevel=.003, grain=False)
        join('ir', [sphere('iv', .0085, (x + s * .0125, -W + .2 + i * .2, H - h / 2), M['gold'], seg=6) for i in range(int(2 * W / .2) - 1) for s in (-1, 1)])


if not os.path.exists(f'{G}/candy_pinkbrick.jpg'):
    im = np.asarray(_I.open(f'{G}/candy_tiles.jpg').convert('RGB'), 'f4') / 255; l = im.mean(2, keepdims=True); candyart.rgb(np.clip(l / l.mean() * np.array((.90, .62, .64)), 0, 1)).save(f'{G}/candy_pinkbrick.jpg', quality=93)
if not os.path.exists(f'{G}/candy_dusk.jpg'):
    W_, H_ = 512, 512; q = np.linspace(0, 1, H_)[:, None, None]; a = (1 - q) * np.array((.56, .62, .90)) + q * np.array((1.0, .74, .62)); c = candyart.cloudy(W_, H_, (220, 90, 30), 5)[..., None]; c = np.clip((c - c.mean()) / (c.std() * 2.2) + .30, 0, 1); candyart.rgb(a * (1 - c * .6) + np.array((1.0, .86, .84)) * c * .6).save(f'{G}/candy_dusk.jpg', quality=93)


# ---------------------------------------------------------------- the garden
EAVE, RIDGE = 2.62, 4.20


def glasshouse(x0, x1, M, W=W3, n=10, dado=.52):
    """White iron and nothing else: a low brick wall, then bars all the way up to the ridge."""
    O = []; A = lambda p, q, w=.034, d=.046, up=(0, 0, 1): O.append(beam3('gb', p, q, w, d, M['white'], bevel=0, up=up)); s = (x1 - x0) / n
    for sd in (-1, 1):
        y = sd * W; wall('y', y, x0, x1, 0, dado, M['brick'], face=-sd); wall('y', y + sd * .12, x0 - .12, x1, GROUND - .02, dado, M['brick'], face=sd); box('gs', (x1 - x0 + .02, .22, .040), ((x0 + x1) / 2, y + sd * .045, dado + .020), M['marble'], bevel=.008)
        for i in range(n + 1): x = x0 + s * i; big = i % 3 == 0; x += .026 if i == 0 else -.026 if i == n else 0; A((x, y + sd * .03, dado + .04), (x, y + sd * .03, EAVE), .056 if big else .030, .070 if big else .044, (0, 1, 0)); A((x, y + sd * .03, EAVE), (x, 0, RIDGE), .056 if big else .030, .070 if big else .044)
        for z in (1.24, 1.98): A((x0, y + sd * .03, z), (x1, y + sd * .03, z), .030, .026)
        A((x0, y + sd * .03, EAVE), (x1, y + sd * .03, EAVE), .080, .090)
        for t in (.34, .68): A((x0, (1 - t) * (y + sd * .03), EAVE + (RIDGE - EAVE) * t), (x1, (1 - t) * (y + sd * .03), EAVE + (RIDGE - EAVE) * t), .030, .030)
    A((x0, 0, RIDGE), (x1, 0, RIDGE), .080, .110); x = x0 - .03
    wall('x', x0, -W, W, 0, dado, M['brick'], face=1); wall('x', x0 - .12, -W - .12, W + .12, GROUND - .02, dado, M['brick'], face=-1); box('gs', (.22, 2 * W, .040), (x0 - .045, 0, dado + .020), M['marble'], bevel=.008)
    for i in range(-4, 5): y = i * W / 4.0; top = EAVE + (RIDGE - EAVE) * (1 - abs(y) / W); (abs(i) < 4) and A((x, y, dado + .04), (x, y, top), .056 if i in (-2, 2) else .030, .060, (1, 0, 0))
    for z in (1.24, 1.98): A((x, -W, z), (x, W, z), .026, .030)
    A((x, -W, EAVE), (x, W, EAVE), .070, .080); hw = W * (1 - .45 * 1.0); A((x, -W * .5, EAVE + (RIDGE - EAVE) * .5), (x, W * .5, EAVE + (RIDGE - EAVE) * .5), .030, .030)
    for k in (2, 5, 8):
        X = x0 + s * k; A((X, -W, EAVE), (X, W, EAVE), .026, .026); A((X, 0, EAVE), (X, 0, RIDGE), .022, .022, (0, 1, 0))
        for sd in (-1, 1): A((X, sd * W * .5, EAVE), (X, sd * W * .5, (EAVE + RIDGE) / 2), .020, .020, (0, 1, 0))
    return join('glasshouse', O, 'static')


def bed(x0, x1, y0, y1, M, h=.085, seed=1):
    """A flower bed of green sugar with a kerb of seaside rock."""
    q = random.Random(seed); nx, ny = max(2, int((x1 - x0) / .11)), max(2, int((y1 - y0) / .11)); v, f = [], []
    for j in range(ny + 1):
        for i in range(nx + 1): e = i in (0, nx) or j in (0, ny); v.append((x0 + (x1 - x0) * i / nx, y0 + (y1 - y0) * j / ny, h - .012 + (0 if e else q.uniform(.0, .030))))
    for j in range(ny):
        for i in range(nx): k = j * (nx + 1) + i; f.append((k, k + 1, k + nx + 2, k + nx + 1))
    mesh('bed', v, f, M['lawn'], 'static', 70); r = .042
    for a, b, on in (((x0, y0), (x1, y0), abs(y0) < 2.9), ((x0, y1), (x1, y1), abs(y1) < 2.9), ((x0, y0), (x0, y1), x0 > -18.7), ((x1, y0), (x1, y1), x1 < -11.95)):
        if on: rockstick('kerb', (*a, h - r * .55), (*b, h - r * .55), r, M, 'rose', turns=math.hypot(b[0] - a[0], b[1] - a[1]) / .26, seg=12, n=max(6, int(math.hypot(b[0] - a[0], b[1] - a[1]) / .05)))
    for x, y in {(x0, y0), (x1, y0), (x0, y1), (x1, y1)}:
        if abs(y) < 2.9 and -18.7 < x < -11.95: sphere('kn', r * 1.5, (x, y, h - r * .3), M['lemon'], seg=18)


def gumdrop(x, y, z, r, c, M, h=None):
    """A sugary jelly, big enough to sit on."""
    h = h or r * 1.15; return lathe('gd', [(0, 0), (r * .98, 0), (r, r * .10), (r * .93, h * .45), (r * .76, h * .80), (r * .48, h * .96), (0, h)], (x, y, z), M[c], seg=22, smooth=80)


def toadstool(x, y, z, s, c, M, q=random.Random(5)):
    """A sugar toadstool with sweets for spots."""
    lathe('ts', [(0, 0), (.060 * s, 0), (.048 * s, .05 * s), (.038 * s, .16 * s), (.046 * s, .215 * s), (0, .215 * s)], (x, y, z), M['cream'], seg=18, smooth=70); lathe('tc', [(0, .205 * s), (.10 * s, .200 * s), (.150 * s, .205 * s), (.158 * s, .222 * s), (.140 * s, .275 * s), (.090 * s, .320 * s), (0, .338 * s)], (x, y, z), M[c], seg=26, smooth=70); O = []
    for i in range(9): a = i * 2.4; t = .25 + .62 * ((i * .618) % 1); r = .150 * s * t; zz = z + s * (.205 + .133 * (1 - t ** 2.2)); O.append(sphere('tp', .017 * s, (x + r * math.cos(a), y + r * math.sin(a), zz), M['white'], seg=10))
    return join('spots', O)


def lollytree(x, y, h, r, k, M, rot=0, c='rose', z=0):
    """A lollipop as tall as a tree."""
    o = lolly(x, y, z + h - r * 1.9, r, k, M, rot, stick=r * .9, t=r * .22); rockstick('lt', (x, y, z), (x, y, z + h - r * .98), r * .105, M, c, turns=(h - r) / (r * .8), seg=14); return o


def flower(i, x, y, z, s, lean, rot, M):
    """A stem and two leaves, and the place where the petals go."""
    a = rad(rot); d = (math.sin(a) * lean, -math.cos(a) * lean); tip = (x + d[0], y + d[1], z); P = [(x, y, .04), (x + d[0] * .2, y + d[1] * .2, z * .45), (x + d[0] * .75, y + d[1] * .75, z * .85), tip]; tube('fs', P, .0095, M['mint'], seg=3); sphere('fc', s * .13, (tip[0], tip[1], z - s * .03), M['mint'], seg=14)
    for sd, t in ((-1, .30), (1, .48)):
        b = a + sd * 1.3; L = s * 1.05; w = L * .24; zz = z * t; p = (x + d[0] * t * .6, y + d[1] * t * .6); u = (math.sin(b), -math.cos(b)); n = (-u[1], u[0]); pt = lambda t_, e: (p[0] + u[0] * L * t_ + n[0] * w * e, p[1] + u[1] * L * t_ + n[1] * w * e, zz + L * (.55 * t_ - .38 * t_ * t_) - abs(e) * .0 + .006 * (1 - abs(e))); v, f = [], []
        for side in (1, -1):
            m = len(v)
            for j in range(7):
                q = j / 6; e = math.sin(math.pi * min(.97, q * .9 + .06)) ** .8
                for e2 in (-e, 0, e): c = pt(q, e2); v.append((c[0], c[1], c[2] + (.002 if side > 0 else -.002)))
            for j in range(6):
                for g in (0, 1): a0 = m + j * 3 + g; f.append((a0 + 3, a0 + 4, a0 + 1, a0) if side > 0 else (a0, a0 + 1, a0 + 4, a0 + 3))
        o = mesh('fl', v, f, M['mint'], 'static', 70)
    e = empty(f'flower{i}', tip, (lean * 60 * math.cos(a), lean * 60 * math.sin(a), rot)); e.scale = (s, s, s); return e


def chocfount(x, y, M, TIER=((.045, 2.70), (.300, 2.08), (.520, 1.34), (.860, .52))):
    """The fountain, dry. Its bowls match the numbers in src/rooms/candy/garden.js."""
    R0 = TIER[3][0]; lathe('fb', [(0, 0), (R0 + .055, 0), (R0 + .055, .045), (R0 + .020, .065), (R0 + .010, .41), (R0 + .050, .44), (R0 + .072, .48), (R0 + .068, .515), (R0 + .040, .526), (R0, .520), (R0 - .025, .490), (R0 - .030, .40), (.20, .385), (0, .385)], (x, y, 0), M['pink'], seg=64, smooth=40); lathe('fg', [(R0 + .028, .378), (R0 + .040, .384), (R0 + .040, .404), (R0 + .028, .410)], (x, y, 0), M['gold'], seg=64); lathe('fh', [(R0 + .030, .064), (R0 + .048, .070), (R0 + .048, .092), (R0 + .030, .098)], (x, y, 0), M['gold'], seg=64); O = []
    for i in range(20): a = 2 * math.pi * i / 20; O.append(sphere('fs', .038, (x + (R0 + .016) * math.cos(a), y + (R0 + .016) * math.sin(a), .240), M[('lemon', 'mint', 'white', 'lilac')[i % 4]], seg=14))
    [join('gems', [o for i, o in enumerate(O) if i % 4 == k]) for k in range(4)]
    for (r, h), (rl, hl), s in ((TIER[2], TIER[3], .130), (TIER[1], TIER[2], .085)):
        b = hl - .135 if hl < 1 else hl - .10; lathe('fp', [(0, b), (s * 1.5, b), (s * 1.5, b + .03), (s * .95, b + .07), (s * .62, (b + h) / 2 - .03), (s * .95, (b + h) / 2), (s * .62, (b + h) / 2 + .03), (s * .70, h - .20), (s * 1.3, h - .135), (0, h - .135)], (x, y, 0), M['white'], seg=36, smooth=50)
        lathe('fq', [(s * .6, h - .15), (s * 1.6, h - .135), (r * .62, h - .105), (r * .90, h - .050), (r + .014, h - .006), (r + .016, h + .004), (r + .006, h + .010), (r - .004, h + .004), (r - .014, h - .016), (r * .84, h - .055), (r * .5, h - .085), (0, h - .092)], (x, y, 0), M['pink'], seg=56, smooth=55); lathe('fr', [(r + .012, h - .014), (r + .022, h - .008), (r + .022, h + .006), (r + .013, h + .011)], (x, y, 0), M['gold'], seg=56)
    h1 = TIER[1][1]; h0 = TIER[0][1]; lathe('ft', [(.075, h1 - .095), (.075, h1 - .07), (.040, h1 - .03), (.026, h1 + .15), (.044, h1 + .20), (.024, h1 + .25), (.022, h0 - .09), (.040, h0 - .045), (.045, h0 - .006), (.040, h0), (.030, h0 - .012), (0, h0 - .014)], (x, y, 0), M['gold'], seg=30, smooth=50); empty('fountop', (x, y, 0))


def icing(P, M, r=.022, every=.052):
    """A piped line of icing, in little blobs."""
    O = []; P = [Vector(p) for p in P]
    for a, b in zip(P, P[1:]): L = (b - a).length; n = max(1, round(L / every)); O += [sphere('ic', r, tuple(a.lerp(b, (i + .5) / n)), M['icing'], seg=10, scale=(1, 1, .86)) for i in range(n)]
    return join('icing', O)


def gingerhouse(x, y, rot, M, w=.98, d=.78, h=.98, top=1.66):
    """The gingerbread house, with a door that opens and a shelf inside it for the prize."""
    O = []; hw, hd = w / 2, d / 2; dw, dh, t = .17, .62, .055; A = O.append; P = [(-hw, 0), (hw, 0), (hw, h), (0, top - .03), (-hw, h)]; C = lambda q: O.extend(q if isinstance(q, list) else [q])
    door = [(-dw, .075), (dw, .075), (dw, dh - .09), (dw * .72, dh - .03), (0, dh), (-dw * .72, dh - .03), (-dw, dh - .09)]; A(extrude('hf', P, t, (0, -hd + t / 2, .0), M['ginger'], rot=(90, 0, 0), holes=(door[::-1],), bevel=0)); A(extrude('hb', P, t, (0, hd - t / 2, .0), M['ginger'], rot=(90, 0, 0), bevel=0)); [A(box('hs', (t, d - .01, h), (s * (hw - t / 2), 0, h / 2), M['ginger'], bevel=.004)) for s in (-1, 1)]; A(box('hg', (w - .02, d - .02, .072), (0, 0, .036), M['ginger'], bevel=0))
    A(box('hk', (w - 2 * t, .02, h), (0, -hd + .40, h / 2), M['pale'], bevel=0, grain=False)); A(box('hl', (w - 2 * t, .42, .02), (0, -hd + .22, dh + .12), M['pale'], bevel=0, grain=False)); [A(box('hm', (.02, .42, dh + .1), (s * .25, -hd + .22, (dh + .1) / 2 + .03), M['pale'], bevel=0, grain=False)) for s in (-1, 1)]
    sl = math.atan2(top - h, hw); L = (hw + .12) / math.cos(sl); cols = ('pink', 'mint', 'lemon', 'lilac', 'white')
    for s in (-1, 1):
        m = (s * (hw + .12) / 2, 0, top + .03 - (hw + .12) / 2 * math.tan(sl)); A(box('hr', (L, d + .20, .040), m, M['choc'], bevel=.008, rot=(0, s * math.degrees(sl), 0), grain=False)); nr, nc = 6, 7
        for j in range(nr):
            for i in range(nc + j % 2): u = L * ((j + .5) / nr); yy = -hd - .10 + (d + .20) * (i + (.5 if j % 2 == 0 else 0)) / nc; yy = min(max(yy, -hd - .045), hd + .045); q = (s * u * math.cos(sl), yy, top + .052 - u * math.sin(sl)); A(cyl('ht', .058, .020, (q[0] + s * .024 * math.sin(sl), q[1], q[2] + .0), M['wafer'] if (i + j) % 3 else M[cols[(i * 2 + j) % 5]], seg=18, rot=(0, s * math.degrees(sl), 0), bevel=.005))
    for yy in (-hd - .105, hd + .105): A(icing([(-hw - .12, yy, h - .12 * math.tan(sl) + .03), (0, yy, top + .045), (hw + .12, yy, h - .12 * math.tan(sl) + .03)], M, .026, .058))
    for s in (-1, 1): A(icing([(s * (hw + .125), -hd - .10, h - .12 * math.tan(sl) + .020), (s * (hw + .125), hd + .10, h - .12 * math.tan(sl) + .020)], M, .028, .062)); A(icing([(s * (hw - .005), -hd - .004, .05), (s * (hw - .005), -hd - .004, h - .03)], M, .020, .046))
    [A(gumdrop(0, yy, top + .055, .044, c, M)) for yy, c in zip(np.linspace(-hd - .02, hd + .02, 6), ('rose', 'lemon', 'mint', 'lilac', 'orange', 'rose'))]
    A(icing([(-dw - .022, -hd - .006, .09), (-dw - .022, -hd - .006, dh - .08), (-dw * .74, -hd - .006, dh + .005), (0, -hd - .006, dh + .034), (dw * .74, -hd - .006, dh + .005), (dw + .022, -hd - .006, dh - .08), (dw + .022, -hd - .006, .09)], M, .016, .032))
    for s in (-1, 1):
        cx, cz = s * .325, .46; A(box('hp', (.170, .012, .200), (cx, -hd - .002, cz), M['glow'], bevel=0, grain=False)); [A(box('hq', (.014, .020, .20), (cx, -hd - .005, cz), M['icing'], bevel=.004, grain=False)), A(box('hq', (.17, .020, .014), (cx, -hd - .005, cz), M['icing'], bevel=.004, grain=False))]; A(icing([(cx - .095, -hd - .006, cz - .11), (cx + .095, -hd - .006, cz - .11), (cx + .095, -hd - .006, cz + .11), (cx - .095, -hd - .006, cz + .11), (cx - .095, -hd - .006, cz - .11)], M, .013, .027)); A(gumdrop(cx - .05, -hd - .030, cz - .150, .024, 'rose', M)); A(gumdrop(cx, -hd - .030, cz - .150, .024, 'mint', M)); A(gumdrop(cx + .05, -hd - .030, cz - .150, .024, 'lemon', M)); A(box('hw', (.20, .050, .018), (cx, -hd - .024, cz - .158), M['choc'], bevel=.004, grain=False))
    A(cyl('hc', .105, .030, (0, -hd - .008, top - .36), M['lemon'], seg=30, rot=(90, 0, 0), bevel=.008)); A(rockstick('hx', (.24, .16, top - .30), (.24, .16, top + .16), .066, M, 'rose', turns=2.5)); A(cyl('hy', .088, .035, (.24, .16, top + .17), M['icing'], seg=22, bevel=.012)); lamp('POINT', tuple(Vector((x, y, .42)) + Vector((-(-hd + .16) * -math.sin(rad(rot)) * -1, 0, 0)) * 0 + Vector(((-hd + .17) * -math.sin(rad(rot)), (-hd + .17) * math.cos(rad(rot)), 0))), (1, .74, .44), 2.6, .05)
    place('gingerhouse', O, x, y, 0, rot); D = [extrude('dd', [(a * .965, b) for a, b in door], .030, (0, -hd + .034, .0), M['choc'], rot=(90, 0, 0), bevel=.004), sphere('dk', .016, (-dw + .045, -hd + .008, .32), M['gold'], seg=14)]
    for i in range(3): D.append(box('de', (.25, .010, .010), (0, -hd + .0165, .16 + .17 * i), M['milk2'], bevel=.003, grain=False))
    D.append(extrude('dh', [(.055 * math.sin(a) ** 3 * 1.0, .30 + .055 * (.81 * math.cos(a) - .31 * math.cos(2 * a) - .12 * math.cos(3 * a) - .06 * math.cos(4 * a)) + .14) for a in np.linspace(0, 2 * math.pi, 29)[:-1]][::-1], .012, (0, -hd + .0150, 0), M['rose'], rot=(90, 0, 0), bevel=.002)); o = join('housedoor', D, 'move', (dw * .965, -hd + .020, .075)); c, s = math.cos(rad(rot)), math.sin(rad(rot)); p = o.location.copy(); o.location = (x + c * p.x - s * p.y, y + s * p.x + c * p.y, p.z); o.rotation_euler = (0, 0, rad(rot)); bpy.context.view_layer.update(); q = (0, -hd + .215); empty('prize', (x + c * q[0] - s * q[1], y + s * q[0] + c * q[1], .0725), (0, 0, rot))


def cupcake(x, y, M, r=.30, c='pink'):
    """A cupcake the size of a footstool, for a bee to land on."""
    n = 48; v, f = [], []
    for z, q in ((0, .80), (.36, 1.0)):
        for i in range(n): a = 2 * math.pi * i / n; k = r * q * (1 if i % 2 else .945); v.append((x + k * math.cos(a), y + k * math.sin(a), z))
    f += [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]; mesh('cc', v, f, M['mint'], 'static', None); lathe('cs', [(r * .93, .34), (r * 1.02, .37), (r * 1.06, .42), (r * .98, .46), (0, .46)], (x, y, 0), M['sponge'], seg=40, smooth=60); P = []
    for i in range(110): t = i / 109; a = t * 2 * math.pi * 3.6; k = r * .84 * (1 - t) ** .82; P.append((x + k * math.cos(a), y + k * math.sin(a), .475 + .26 * t))
    from mus import tube as round_
    round_('ci', P, .068, M[c], 12); lathe('cj', [(r * .80, .44), (r * .60, .58), (r * .25, .72), (0, .78)], (x, y, 0), M[c], seg=30, smooth=60); q = random.Random(3); O = {}
    for i in range(46): a = q.uniform(0, 6.28); t = q.uniform(.1, .95); k = (r * .84 * (1 - t) ** .82) + .058; O.setdefault(i % 4, []).append(cyl('cp', .0055, .030, (x + k * math.cos(a), y + k * math.sin(a), .49 + .26 * t + .020), M[('lemon', 'mint', 'white', 'lilac')[i % 4]], seg=6, rot=(q.uniform(50, 130), 0, q.uniform(0, 360))))
    [join('spr', L) for L in O.values()]; lathe('ct', [(0, 0), (.110, 0), (.118, .010), (.110, .024), (0, .028)], (x, y, .795), M['choc'], seg=30, smooth=50); return .8235
