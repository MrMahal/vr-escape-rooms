"""Set pieces for Santa's Workshop: a doll's house as big as a wall, a fire with stockings, fir garlands and a Christmas tree, toys, sleeping elves, pigeonholes, a barn and a sleigh."""
from viking import *; from viking import _finish
import santart; santart.make(); from PIL import Image as _I
from west import sash, chair, papered
W3 = 3.0; SKY = (88, 362, -34, 56); GROUND = -.14; DOOR, DTOP = .86, 2.40      # half the width of the doll's house doors, and how tall they are


def heavens(name, a0, a1, e0, e1, r=76.0, at=(-19.5, 0, 1.6), px=4096, n=48, m=18):
    """A piece of the snowy village, from a0 to a1 degrees round from +x. Cut from the big picture so it stays sharp."""
    src = f'{G}/santa_sky.jpg'; p = f'{G}/santa_vista_{name}.jpg'; _I.MAX_IMAGE_PIXELS = None; A0, A1, E0, E1 = SKY
    if not os.path.exists(p) or os.path.getmtime(p) < os.path.getmtime(src): im = _I.open(src); w, h = im.size; k = lambda a: round((A1 - a) / (A1 - A0) * w); q = im.crop((k(a1), round((E1 - e1) / (E1 - E0) * h), k(a0), round((E1 - e0) / (E1 - E0) * h))).convert('RGB'); q.resize((px, round(px * q.height / q.width / 4) * 4), _I.LANCZOS).save(p, quality=94)
    mat = picture('santavista_' + name, p, 1); v = []; f = []; uv = []
    for j in range(m + 1):
        e = rad(e0 + (e1 - e0) * j / m)
        for i in range(n + 1): a = rad(a1 + (a0 - a1) * i / n); v.append((at[0] + r * math.cos(e) * math.cos(a), at[1] + r * math.cos(e) * math.sin(a), at[2] + r * math.sin(e))); uv.append((i / n, j / m))
    for j in range(m):
        for i in range(n): k = j * (n + 1) + i; f.append((k, k + 1, k + n + 2, k + n + 1))
    return backcloth('sky_' + name, v, f, uv, mat)


def apron(at=(-19.5, 0, 1.6), e=-7.5, n=3072):
    """The nearest snow, laid flat and coloured from the painting so there's no edge to see, with a warm patch where the light falls out of the barn."""
    R = (at[2] - GROUND) / math.tan(rad(-e)); src = f'{G}/santa_sky.jpg'; p = f'{G}/santa_apron_vista.jpg'
    if not os.path.exists(p) or os.path.getmtime(p) < max(os.path.getmtime(src), os.path.getmtime(__file__) * 0):
        from PIL import ImageFilter; A0, A1, E0, E1 = SKY; _I.MAX_IMAGE_PIXELS = None; im = np.asarray(_I.open(src).convert('RGB'), 'f4') / 255; h, w = im.shape[:2]; yy, xx = np.mgrid[0:n, 0:n].astype('f4'); X = ((xx + .5) / n * 2 - 1) * R; Y = (1 - (yy + .5) / n * 2) * R; r = np.hypot(X, Y); az = np.degrees(np.arctan2(Y, X)) % 360; u = np.clip((A1 - az) / (A1 - A0) * w, 0, w - 1).astype(int); el = -np.degrees(np.arctan2(at[2] - GROUND, np.maximum(r, .01))); v = np.clip((E1 - np.maximum(el, E0 + .8)) / (E1 - E0) * h, 0, h - 1).astype(int); a = im[v, u]; low = im[int(h * .97):].reshape(-1, 3).mean(0); t = np.clip((el - E0 - 1) / 6, 0, 1)[..., None]; a = low * (1 - t) + a * t
        big = santart.cloudy(n, n, (700, 260, 90), 5)[..., None]; fine = santart.cloudy(n, n, (26, 9, 4), 9)[..., None]; near = np.clip(1 - r / R * 1.15, 0, 1)[..., None]; a = a * (1 + near * (.26 * (big - .5) + .16 * (fine - .5))); dx = -(X - .7); wide = np.clip(1 - (np.abs(Y) / (1.5 + .62 * np.maximum(dx, 0))) ** 2.2, 0, 1) * np.clip((X < .8) * 1.0, 0, 1) * np.exp(-np.maximum(dx, 0) / 3.4); wide = np.asarray(rgb_blur(wide, 22)); a = a * (1 + .25 * wide[..., None]) + wide[..., None] * np.array((.52, .30, .10)) * .62; _I.fromarray((np.clip(a, 0, 1) * 255).astype('uint8')).save(p, quality=94)
    m = picture('santavista_apron', p, 1); N = 72; v = [(at[0], at[1], GROUND)]; uv = [(.5, .5)]
    for i in range(N + 1): a = rad(96 + 168 * i / N); v.append((at[0] + R * math.cos(a), at[1] + R * math.sin(a), GROUND)); uv.append((.5 + .5 * math.cos(a), .5 + .5 * math.sin(a)))
    return backcloth('apron', v, [(0, i + 1, i + 2) for i in range(N)], uv, m)


def rgb_blur(a, k):
    from PIL import ImageFilter; return np.asarray(_I.fromarray((np.clip(a, 0, 1) * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(k)), 'f4') / 255


def woods(spots, seed=3):
    """Snowy fir trees standing in the yard, coloured by hand so they sit with the painting behind them."""
    p = f'{G}/santa_tones_vista.png'
    if not os.path.exists(p): T = [(18, 40, 40), (28, 58, 52), (40, 76, 66), (92, 112, 158), (132, 152, 196), (172, 190, 226), (44, 32, 34), (255, 214, 130)]; _I.fromarray(np.kron(np.array([T], 'uint8'), np.ones((8, 8, 1), 'uint8'))).save(p)
    q = random.Random(seed); v, f, uv = [], [], []; U = lambda k: ((k + .5) / 8, .5)
    def face(P, k): i = len(v); v.extend(P); uv.extend([U(k)] * len(P)); f.append(tuple(range(i, i + len(P))))
    for x, y, s in spots:
        n = 15; z0 = GROUND - .05; [face([(x + .035 * s * math.cos(a), y + .035 * s * math.sin(a), z0), (x + .035 * s * math.cos(a + 1.05), y + .035 * s * math.sin(a + 1.05), z0), (x + .03 * s * math.cos(a + 1.05), y + .03 * s * math.sin(a + 1.05), z0 + .2 * s), (x + .03 * s * math.cos(a), y + .03 * s * math.sin(a), z0 + .2 * s)], 6) for a in np.arange(6) * 1.0472]
        for L in range(8):
            t = L / 8; b = .09 + .112 * L; r = .29 * (1 - t) ** .88 + .025; h_ = .24 - .014 * L; zig = [q.uniform(.80, 1.10) * (1 if i % 2 else .80) for i in range(n)]; tip = (x, y, z0 + (b + h_) * s)
            for i in range(n):
                a, c = 2 * math.pi * i / n + L * .5, 2 * math.pi * (i + 1) / n + L * .5; A = (x + r * zig[i] * s * math.cos(a), y + r * zig[i] * s * math.sin(a), z0 + (b - .04 * zig[i]) * s); j = (i + 1) % n; B = (x + r * zig[j] * s * math.cos(c), y + r * zig[j] * s * math.sin(c), z0 + (b - .04 * zig[j]) * s); m = (a + c) / 2; lit = math.cos(m - rad(146)); snow = q.random() < .74; k = (3 if lit < -.2 else 4 if lit < .5 else 5) if snow else (0 if lit < -.2 else 1 if lit < .5 else 2); face([A, B, tip], k); C = (x + r * .25 * s * math.cos(m), y + r * .25 * s * math.sin(m), z0 + (b + .02) * s); face([B, A, C], 0)
                if snow: M_ = tuple((A[w] * .5 + B[w] * .5) * .94 + tip[w] * .06 for w in range(3)); face([A, B, (M_[0], M_[1], M_[2] - .035 * s)], 3 if lit < .2 else 4)
    return backcloth('garden_firs', v, f, uv, picture('santavista_tones', p, 1))


def mats():
    M = dict(wood=tex('fine_grained_wood', 1.3, tint=(.36, .190, .098), key='sanwood', nor=.45), pale=tex('fine_grained_wood', 1.2, tint=(.66, .44, .24), key='sanpale', nor=.4), floor=tex('old_wooden_floor_02', 2.3, tint=(.52, .315, .175), key='sanfloor', nor=.5), plank=tex('weathered_planks', 1.8, tint=(.52, .345, .205), key='sanplank', nor=.7), barn=tex('weathered_planks', 1.9, tint=(.50, .330, .205), key='sanbarn', nor=.8), redbarn=tex('weathered_planks', 1.9, tint=(.50, .085, .060), key='sanredbarn', nor=.8), roof=tex('weathered_planks', 2.0, tint=(.40, .255, .150), key='sanroof', nor=.7), brick=tex('brick_wall_04', 1.3, tint=(.50, .255, .185), key='sanbrick', nor=.9), stone=tex('stone_wall_04', 1.5, tint=(.54, .50, .46), key='sanstone', nor=.9), sack=tex('hessian_230', .5, tint=(.66, .52, .33), key='sansack'), velvet=tex('velour_velvet', .8, tint=(.045, .20, .115), key='sanvelvet'), 
        gold=flat('sangold', (.93, .64, .24), .26, 1.0), iron=flat('saniron', (.085, .082, .082), .45, .85), steel=flat('sansteel', (.60, .60, .62), .28, 1.0), red=flat('sanred', (.47, .025, .030), .32), deep=flat('sandeep', (.20, .012, .018), .5), green=flat('sangreen', (.030, .150, .072), .45), blue=flat('sanblue', (.040, .110, .290), .42), cream=flat('sancream', (.86, .76, .56), .55), white=flat('sanwhite', (.88, .88, .86), .6), fluff=flat('sanfluff', (.93, .92, .90), 1.0), black=flat('sanblack', (.022, .018, .018), .4), skin=flat('sanskin', (.80, .50, .35), .6), rosy=flat('sanrosy', (.76, .30, .23), .65), hair=flat('sanhair', (.34, .15, .060), .85), bear=flat('sanbear', (.48, .26, .105), .95), muzzle=flat('sanmuzzle', (.78, .58, .35), .95), cocoa=flat('sancocoa', (.16, .060, .028), .25), leather=flat('sanleather', (.26, .105, .045), .5), rope=flat('sanrope', (.58, .42, .22), .95), cloth=flat('sancloth', (.84, .76, .60), .95), wax=flat('sanwax', (.90, .82, .64), .5), ash=flat('sanash', (.075, .066, .060), .98), char=flat('sanchar', (.040, .032, .028), .9), ice=flat('sanice', (.66, .80, .92), .15),
        slate=flat('sanslate', (.085, .155, .235), .5), pink=flat('sanpink', (.80, .435, .375), .6), ember=flat('sanember', (1, .30, .06), .8, 0, (1, .22, .03), 7.0), glow=flat('sanglow', (1, .82, .52), .5, 0, (1, .66, .30), 5.0), milk=flat('sanmilk', (1, .90, .74), .4, 0, (1, .74, .42), 2.6), lampr=flat('sanlampr', (1, .20, .14), .4, 0, (1, .10, .06), 3.2), lampg=flat('sanlampg', (.30, 1, .40), .4, 0, (.10, .9, .22), 2.2), lampb=flat('sanlampb', (.40, .68, 1), .4, 0, (.14, .42, 1), 3.0), lampy=flat('sanlampy', (1, .84, .46), .4, 0, (1, .68, .24), 4.2))
    for k, n, t in (('front', 'front.jpg', 0), ('paper', 'paper.jpg', .62), ('paper2', 'paper2.jpg', .74), ('rug', 'rug.jpg', 0), ('wrap0', 'wrap0.jpg', .30), ('wrap1', 'wrap1.jpg', .30), ('wrap2', 'wrap2.jpg', .34), ('wrap3', 'wrap3.jpg', .30), ('print0', 'print0.jpg', 0), ('print1', 'print1.jpg', 0), ('print2', 'print2.jpg', 0), ('list', 'list.jpg', 0), ('blocks', 'blocks.jpg', 0), ('stalls', 'stalls.jpg', 0), ('straw', 'straw.jpg', .42)): M[k] = picture('san' + k, f'{G}/santa_{n}', .85); M[k]['tile'] = t
    M['fir'] = leafy('sanfir', f'{G}/santa_fir.png'); M['stave'] = M['barn']; M['brass'] = M['gold']; M['spar'] = M['pale']; M['oak'] = M['pale']; M['rock'] = M['stone']; M['bread'] = M['muzzle']; return M


# ---------------------------------------------------------------- shapes
def taper(name, P, R, mat, kind='static', seg=14, n=10, ends=True):
    """A round limb through the points P, as thick as R at each of them. A thickness can be (across, deep)."""
    P = [Vector(p) for p in P]; R = [(r, r) if not isinstance(r, tuple) else r for r in R]; m = len(P); Q, W_ = [], []
    for i in range(m - 1):
        a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(m - 1, i + 2)]; steps = n if i < m - 2 else n + 1
        for k in range(steps): t = k / n; Q.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)); s = t * t * (3 - 2 * t); W_.append(tuple(R[i][j] * (1 - s) + R[i + 1][j] * s for j in (0, 1)))
    T = [(Q[min(len(Q) - 1, i + 1)] - Q[max(0, i - 1)]).normalized() for i in range(len(Q))]; up = Vector((0, 0, 1)) if abs(T[0].z) < .9 else Vector((0, 1, 0)); N = (up - T[0] * up.dot(T[0])).normalized(); v, f = [], []
    for q, t, (a, b) in zip(Q, T, W_):
        N = (N - t * N.dot(t)).normalized(); B = t.cross(N)
        for k in range(seg): w = 2 * math.pi * k / seg; v.append(tuple(q + B * a * math.cos(w) + N * b * math.sin(w)))
    for i in range(len(Q) - 1):
        for k in range(seg): a, b = i * seg + k, i * seg + (k + 1) % seg; f.append((a, b, b + seg, a + seg))
    if ends:
        for i, s in ((0, 1), (len(Q) - 1, -1)): c = len(v); v.append(tuple(Q[i] - T[i] * s * min(W_[i]) * .55)); [f.append((i * seg + (k + 1) % seg, i * seg + k, c) if s > 0 else (i * seg + k, i * seg + (k + 1) % seg, c)) for k in range(seg)]
    return mesh(name, v, [t[::-1] for t in f], mat, kind, 70)      # faces outwards: the other way round it bakes black


def place(name, O, x, y, z, rot=0, s=1.0, kind='static'):
    """Join the parts made round nothing, then stand them where they belong."""
    o = join(name, O, kind, (0, 0, 0)); o.location = (x, y, z); o.rotation_euler = (0, 0, rad(rot)); o.scale = (s, s, s); bpy.context.view_layer.update(); return o


def bow(x, y, z, r, mat, kind='static'):
    """A ribbon bow lying on top of a parcel."""
    O = []
    for q in (-1, 1): O.append(tube('bw', [(x, y, z + r * .10), (x + q * r * .55, y + r * .22, z + r * .52), (x + q * r * .98, y + r * .06, z + r * .40), (x + q * r * .60, y - r * .18, z + r * .12), (x, y, z + r * .12)], r * .085, mat, kind, seg=1)); O.append(tube('bt', [(x, y, z + r * .10), (x + q * r * .40, y - r * .40, z + r * .10), (x + q * r * .62, y - r * .86, z + r * .035)], r * .07, mat, kind, seg=1))
    O.append(sphere('bk', r * .17, (x, y, z + r * .16), mat, kind, seg=10)); return O


def present(x, y, z, w, d, h, rot, k, M, ribbon='gold', kind='static', name='gift'):
    """A wrapped parcel with a ribbon both ways and a bow."""
    O = [box('pb', (w, d, h), (0, 0, h / 2), M[f'wrap{k}'], kind, bevel=.006, grain=False), box('pr', (w * .15, d + .008, h + .004), (0, 0, h / 2), M[ribbon], kind, bevel=.002, grain=False), box('pr', (w + .008, d * .15, h + .0055), (0, 0, h / 2), M[ribbon], kind, bevel=.002, grain=False)] + bow(0, 0, h + .002, min(w, d) * .42, M[ribbon], kind); return place(name, O, x, y, z, rot)


def garland(P, M, r=.13, sag=0, lights=True, every=.105, seed=1, step=.085, balls=True):
    """Fir branches bound along a line of points, with little coloured lamps in them."""
    q = random.Random(seed); P = [Vector(p) for p in P]; L = [(a - b).length for a, b in zip(P, P[1:])]; tot = sum(L); v, f, uv = [], [], []; O = []
    def at(s):
        s = min(max(s, 0), tot - 1e-4); i = 0
        while s > L[i]: s -= L[i]; i += 1
        t = s / L[i]; p = P[i].lerp(P[i + 1], t); return p - Vector((0, 0, sag * 4 * t * (1 - t))), ((P[i + 1] - P[i]).normalized() + Vector((0, 0, -sag / L[i] * 4 * (1 - 2 * t)))).normalized()
    n = int(tot / step)
    for i in range(n):
        p, t = at((i + .5) * tot / n); u = Vector((0, 0, 1)); s = t.cross(u).normalized(); u = s.cross(t)
        for k in range(3): a = q.uniform(0, 6.28) if k else q.uniform(3.6, 5.8); w = (s * math.cos(a) + u * math.sin(a)); d_ = (t * q.uniform(.55, .9) * (1 if q.random() < .8 else -1) + w * .7).normalized(); c = d_.cross(w).normalized(); l = r * q.uniform(1.3, 1.75); b = len(v); g = l * .30; v += [tuple(p - c * g), tuple(p + d_ * l - c * g), tuple(p + d_ * l + c * g), tuple(p + c * g)]; uv += [(0, 0), (1, 0), (1, 1), (0, 1)]; f.append((b, b + 1, b + 2, b + 3))
    me = bpy.data.meshes.new('grl'); me.from_pydata(v, [], f); l_ = me.uv_layers.new(name='UV0')
    for i, lp in enumerate(me.loops): l_.data[i].uv = uv[lp.vertex_index]
    _finish(obj('grl', me), M['fir'], 'static', 0, None); O = {k: [] for k in ('lampy', 'lampr', 'lampb', 'lampg')}
    if lights:
        for i in range(int(tot / every)): p, t = at((i + .5) * every); a = q.uniform(3.6, 5.8); s = t.cross(Vector((0, 0, 1))).normalized(); O[('lampy', 'lampr', 'lampy', 'lampb', 'lampy', 'lampg')[i % 6]].append(sphere('lb', .0115, tuple(p + s * math.cos(a) * r * .55 + Vector((0, 0, math.sin(a) * r * .45))), M['lampy'], seg=8, scale=(1, 1, 1.3)))
        for k, L_ in O.items():
            for o in L_: o.data.materials.clear(); o.data.materials.append(M[k])
    if balls:
        for i in range(1, int(tot / .46)): p, t = at(i * .46); sphere('bb', .030, tuple(p - Vector((0, 0, r * .55))), M[('red', 'gold')[i % 2]], seg=14)


def wreath(axis, pos, a, z, r, M, face, seed=2):
    """A ring of fir with berries and a red bow, flat against a wall."""
    n = 26; P = [AX(axis, pos, face, .055, a + r * math.cos(t), z + r * math.sin(t)) for t in np.linspace(0, 2 * math.pi, n + 1)]; garland(P, M, .090, lights=False, seed=seed, step=.036, balls=False); q = random.Random(seed); [sphere('wb', .013, AX(axis, pos, face, .105 + q.uniform(-.01, .01), a + r * math.cos(t) * q.uniform(.9, 1.1), z + r * math.sin(t) * q.uniform(.9, 1.1)), M['red'], seg=8) for t in np.linspace(0, 6.1, 22)]
    for s in (-1, 1): box('wr', SZ(axis, .006, .085, .050), AX(axis, pos, face, .118, a + s * .045, z - r + .012), M['red'], bevel=.002, rot=(0, 0, 0), grain=False); tube('wt', [AX(axis, pos, face, .116, a, z - r), AX(axis, pos, face, .118, a + s * .030, z - r - .07), AX(axis, pos, face, .112, a + s * .045, z - r - .16)], .011, M['red'], seg=1)
    sphere('wk', .020, AX(axis, pos, face, .122, a, z - r + .010), M['red'], seg=10)


def christmas_tree(x, y, M, h=2.75, r=.80, seed=5):
    """A real fir in a tub, with glass balls, candy canes, lamps and a star."""
    q = random.Random(seed); z0 = .40; cyl('tt', .050, h * .55, (x, y, z0 + h * .22), M['leather'], seg=12, r2=.020); v, f, uv = [], [], []; spots = []; N = 15
    for L in range(N):
        t = L / (N - 1); z = z0 + .16 + (h - z0 - .34) * t; R = r * (1 - t) ** .88 + .09; n = max(6, int(6 + R * 14)); droop = .30 - .42 * t
        for i in range(n):
            a = 2 * math.pi * (i + q.uniform(-.22, .22)) / n + L * .83; l = R * q.uniform(.90, 1.06) + .05; d_ = Vector((math.cos(a), math.sin(a), 0)); s = Vector((-math.sin(a), math.cos(a), 0)); w = l * .32 + .03; zz = z + q.uniform(-.025, .025); roll = q.uniform(-.35, .35); b = len(v)
            for k in range(4): u = k / 3; p = Vector((x, y, zz)) + d_ * l * u - Vector((0, 0, droop * l * u ** 1.6 - .05 * u)); c = s * math.cos(roll) + Vector((0, 0, math.sin(roll))); e = Vector((0, 0, -.05 * l * (1 if k else 0))); v += [tuple(p - c * w + e), tuple(p + Vector((0, 0, .012))), tuple(p + c * w + e)]; uv += [(u, 0), (u, .5), (u, 1)]
            for k in range(3): j = b + k * 3; f += [(j, j + 3, j + 4, j + 1), (j + 1, j + 4, j + 5, j + 2)]
            if i % 2 == L % 2: spots.append((tuple(Vector((x, y, zz)) + d_ * l * .84 - Vector((0, 0, droop * l * .76 - .04))), R))
    for a in (0, 2.1, 4.2): b = len(v); d_ = Vector((math.cos(a), math.sin(a), 0)); v += [(x - d_.y * .0, y, h - .34)] and [tuple(Vector((x, y, h - .36)) - d_ * .09), tuple(Vector((x, y, h + .02)) - d_ * .09), tuple(Vector((x, y, h + .02)) + d_ * .09), tuple(Vector((x, y, h - .36)) + d_ * .09)]; uv += [(.45, .1), (1, .1), (1, .9), (.45, .9)]; f.append((b, b + 1, b + 2, b + 3))
    me = bpy.data.meshes.new('fir'); me.from_pydata(v, [], f); l_ = me.uv_layers.new(name='UV0')
    for i, lp in enumerate(me.loops): l_.data[i].uv = uv[lp.vertex_index]
    _finish(obj('fir', me), M['fir'], 'static', 0, None); q.shuffle(spots)
    for i, (p, R) in enumerate(spots):
        if i % 3 == 0: k = ('red', 'gold', 'blue', 'white', 'red', 'gold')[i // 3 % 6]; s = q.uniform(.030, .044); sphere('bl', s, (p[0], p[1], p[2] - s - .016), M[k], seg=16); cyl('bc', .010, .016, (p[0], p[1], p[2] - .012), M['gold'], seg=8)
        elif i % 3 == 1: sphere('ll', .013, (p[0], p[1], p[2] + .010), M[('lampy', 'lampr', 'lampy', 'lampb', 'lampy', 'lampg')[i // 3 % 6]], seg=8, scale=(1, 1, 1.3))
        elif i % 6 == 2: cane(p[0], p[1], p[2] - .135, M, .13, q.uniform(0, 180))
    P = [(.15 if k % 2 == 0 else .062, k * math.pi / 5 + math.pi / 2) for k in range(10)]; extrude('str', [(a * math.cos(t), a * math.sin(t)) for a, t in P], .030, (x, y, h + .12), M['lampy'], rot=(90, 0, -45), bevel=.006)
    lathe('tub', [(0, 0), (.20, 0), (.25, .30), (.262, .31), (.262, .335), (.235, .335), (.225, .29), (0, .29)], (x, y, 0), M['red'], seg=26, smooth=40); [lathe('th', [(k, a), (k + .010, a + .004), (k + .011, a + .026), (k + .003, a + .030)], (x, y, 0), M['gold'], seg=26) for k, a in ((.212, .060), (.238, .215))]; cyl('te', .23, .01, (x, y, .294), M['char'], seg=22)


def cane(x, y, z, M, h=.13, rot=0, r=None, kind='static'):
    """A candy cane standing on its long end."""
    r = r or h * .065; c, s = math.cos(rad(rot)), math.sin(rad(rot)); R = h * .17; P = [(0, h * t) for t in np.linspace(0, .78, 6)] + [(R - R * math.cos(t), h * .78 + R * math.sin(t)) for t in np.linspace(.35, math.pi * .96, 7)]; P = [(x + a * c, y + a * s, z + b) for a, b in P]; n = len(P); O = [tube('cn', P, r, M['white'], kind, seg=2)]
    for i in range(0, n - 1, 1): a, b = Vector(P[i]), Vector(P[i + 1]); O.append(cyl('cs', r * 1.06, (b - a).length * .46, tuple(a.lerp(b, .5)), M['red'], kind, seg=10)); O[-1].rotation_euler = (b - a).to_track_quat('Z', 'Y').to_euler()
    return join('cane', O, kind)


# ---------------------------------------------------------------- toys
def teddy(x, y, z, rot, M, s=1.0, scarf='red', kind='static'):
    """Sitting down, looking along -y before he's turned."""
    b, m = M['bear'], M['muzzle']; O = [sphere('tb', .100, (0, 0, .105), b, kind, seg=20, scale=(1, .92, 1.1)), sphere('tt', .070, (0, -.030, .100), m, kind, seg=18, scale=(1, .95, 1.15)), sphere('th', .082, (0, -.010, .262), b, kind, seg=20), sphere('tm', .042, (0, -.072, .245), m, kind, seg=16, scale=(1.1, .9, .85)), sphere('tn', .014, (0, -.112, .258), M['black'], kind, seg=10, scale=(1.3, .8, .9))]
    for q in (-1, 1): O += [sphere('te', .031, (q * .062, .0, .330), b, kind, seg=14, scale=(1, .6, 1)), sphere('ti', .018, (q * .062, -.014, .330), m, kind, seg=12, scale=(1, .6, 1)), sphere('ty', .0095, (q * .030, -.080, .283), M['black'], kind, seg=10), taper('ta', [(q * .078, -.01, .185), (q * .125, -.045, .130), (q * .118, -.085, .085)], [.036, .034, .036], b, kind, 10, 4), taper('tl', [(q * .055, -.050, .050), (q * .085, -.120, .042), (q * .098, -.165, .050)], [.045, .042, .044], b, kind, 10, 4), sphere('tf', .034, (q * .100, -.196, .058), m, kind, seg=12, scale=(1, .35, 1.1))]
    O += [lathe('ts', [(.060, -.016), (.078, -.010), (.080, .008), (.060, .014)], (0, -.004, .190), M[scarf], kind, seg=20, rot=(-6, 0, 0)), box('tk', (.030, .014, .080), (.030, -.088, .150), M[scarf], kind, bevel=.004, rot=(-14, 0, -12), grain=False)]; return place('teddy', O, x, y, z, rot, s, kind)


def nutcracker(x, y, z, rot, M, h=.50, coat='red'):
    """A wooden soldier with a big jaw, looking along -y before he's turned."""
    k = h / .50; O = [cyl('nb', .075, .024, (0, 0, .012), M['green'], seg=24), lathe('nc', [(0, .205), (.050, .205), (.058, .215), (.048, .29), (.056, .345), (.030, .358), (0, .358)], (0, 0, 0), M[coat], seg=20)]
    for q in (-1, 1): O += [cyl('nl', .021, .085, (q * .026, 0, .165), M['white'], seg=14), lathe('nt', [(0, .022), (.026, .022), (.028, .034), (.022, .050), (.025, .125), (0, .125)], (q * .026, -.004, 0), M['black'], seg=14), cyl('na', .0165, .115, (q * .072, -.004, .282), M[coat], seg=12, rot=(0, q * -9, 0)), sphere('ng', .018, (q * .082, -.006, .218), M['white'], seg=10), cyl('ne', .027, .010, (q * .060, 0, .346), M['gold'], seg=14), sphere('ny', .0052, (q * .0165, -.0400, .410), M['black'], seg=8), box('nq', (.016, .005, .004), (q * .0165, -.0405, .421), M['black'], bevel=.001, grain=False), box('nm', (.022, .008, .007), (q * .012, -.0425, .388), M['black'], bevel=.002, rot=(0, q * 20, 0), grain=False)]
    O += [cyl('nh', .041, .082, (0, 0, .395), M['skin'], seg=22), sphere('nn', .008, (0, -.044, .399), M['rosy'], seg=8), box('nj', (.036, .010, .020), (0, -.0395, .372), M['white'], bevel=.002, grain=False), lathe('nk', [(0, .430), (.047, .430), (.045, .442), (.040, .446), (.043, .500), (.030, .508), (0, .508)], (0, 0, 0), M['black'], seg=22), cyl('np', .0475, .007, (0, 0, .4375), M['gold'], seg=22), sphere('nz', .011, (0, -.042, .474), M['gold'], seg=10), cyl('nw', .0535, .010, (0, 0, .252), M['black'], seg=20), box('nu', (.018, .006, .014), (0, -.053, .252), M['gold'], bevel=.001, grain=False)] + [sphere('no', .0052, (0, -.0535 - .002 * i, .275 + i * .022), M['gold'], seg=8) for i in range(3)] + [taper('ns', [(0, .036, .44), (0, .052, .39), (0, .050, .345)], [.022, .028, .010], M['white'], 'static', 10, 4), taper('nd', [(0, -.034, .362), (0, -.050, .335), (0, -.046, .312)], [(.022, .012), (.018, .012), (.005, .005)], M['white'], 'static', 10, 4)]; return place('soldier', O, x, y, z, rot, k)


def drum(x, y, z, M, r=.13, h=.15, rot=0, sticks=True, col='red'):
    O = [cyl('dr', r, h, (0, 0, h / 2), M[col], seg=32), cyl('dt', r * .985, .004, (0, 0, h + .001), M['cream'], seg=32)] + [lathe('dh', [(r - .002, a), (r + .008, a + .002), (r + .008, a + .018), (r - .002, a + .020)], (0, 0, 0), M['gold'], seg=32) for a in (0, h - .018)]; n = 8
    for i in range(n): a, b = 2 * math.pi * i / n, 2 * math.pi * (i + .5) / n; O += [tube('dc', [((r + .004) * math.cos(a), (r + .004) * math.sin(a), .018), ((r + .006) * math.cos((a + b) / 2), (r + .006) * math.sin((a + b) / 2), h / 2), ((r + .004) * math.cos(b), (r + .004) * math.sin(b), h - .018)], .0035, M['white'], seg=1), tube('dc', [((r + .004) * math.cos(a), (r + .004) * math.sin(a), .018), ((r + .006) * math.cos(a - (b - a) / 2), (r + .006) * math.sin(a - (b - a) / 2), h / 2), ((r + .004) * math.cos(a - b + a), (r + .004) * math.sin(a - b + a), h - .018)], .0035, M['white'], seg=1)]
    if sticks: [O.extend([cyl('ds', .006, .20, (q * .02, q * .02, h + .010), M['pale'], seg=8, rot=(90, 0, 35 * q + 20)), sphere('db', .011, (q * .02 + .1 * math.sin(rad(-35 * q - 20)) * 1, q * .02 + .1 * math.cos(rad(35 * q + 20)), h + .011), M['pale'], seg=10)]) for q in (-1, 1)]
    return place('drum', O, x, y, z, rot)


def top(x, y, z, M, s=1.0, tilt=24, rot=0):
    """A humming top lying over on its side a little."""
    O = [lathe('tp', [(0, 0), (.006, .008), (.020, .030), (.085, .070)], (0, 0, 0), M['blue'], seg=28), lathe('tq', [(.085, .070), (.094, .082), (.085, .094)], (0, 0, 0), M['gold'], seg=28), lathe('tr', [(.085, .094), (.030, .128), (.010, .140), (.008, .190), (.018, .196), (.018, .208), (0, .212)], (0, 0, 0), M['red'], seg=28)]; o = place('top', O, x, y, z, rot, s); o.rotation_euler = (rad(tilt), 0, rad(rot)); return o


def alphabet(x, y, z, M, seed=1, s=.085, pile=((0, 0, 0), (1, 0, 8), (.45, 1, -6))):
    """Toy blocks with letters on every side."""
    q = random.Random(seed); v, f, uv = [], [], []
    for i, j, r in pile:
        a = rad(r); c, n = math.cos(a), math.sin(a); cx, cy, cz = x + i * s * 1.10, y, z + j * s + s / 2
        for F in (((-1, -1, -1), (1, -1, -1), (1, -1, 1), (-1, -1, 1)), ((1, 1, -1), (-1, 1, -1), (-1, 1, 1), (1, 1, 1)), ((1, -1, -1), (1, 1, -1), (1, 1, 1), (1, -1, 1)), ((-1, 1, -1), (-1, -1, -1), (-1, -1, 1), (-1, 1, 1)), ((-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1)), ((-1, 1, -1), (1, 1, -1), (1, -1, -1), (-1, -1, -1))):
            k = q.randrange(8); u0, v0 = (k % 4) / 4, .5 - (k // 4) * .5; b = len(v); v += [(cx + (p[0] * c - p[1] * n) * s / 2, cy + (p[0] * n + p[1] * c) * s / 2, cz + p[2] * s / 2) for p in F]; uv += [(u0 + .004, v0 + .008), (u0 + .246, v0 + .008), (u0 + .246, v0 + .492), (u0 + .004, v0 + .492)]; f.append((b, b + 1, b + 2, b + 3))
    me = bpy.data.meshes.new('abc'); me.from_pydata(v, [], f); l = me.uv_layers.new(name='UV0')
    for i, lp in enumerate(me.loops): l.data[i].uv = uv[lp.vertex_index]
    return _finish(obj('abc', me), M['blocks'], 'static', 0, None)


def train(x, y, z, M, n=3, way=1, s=1.0):
    """A little wooden train standing along x. way is which end the engine's at."""
    O = []; W_ = lambda a, r=.030: [O.append(cyl('tw', r, .014, (a, q * .052, r), M['black'], seg=18, rot=(90, 0, 0))) or O.append(cyl('tx', r * .45, .018, (a, q * .052, r), M['gold'], seg=12, rot=(90, 0, 0))) for q in (-1, 1)]
    O += [box('tb', (.24, .085, .022), (0, 0, .045), M['black'], bevel=.004, grain=False), cyl('tc', .042, .145, (way * .035, 0, .100), M['green'], seg=22, rot=(0, 90, 0)), box('td', (.080, .096, .120), (way * -.075, 0, .116), M['red'], bevel=.005, grain=False), box('te', (.104, .116, .012), (way * -.075, 0, .182), M['black'], bevel=.004, grain=False), lathe('tf', [(0, 0), (.013, 0), (.013, .030), (.022, .052), (.018, .056), (0, .050)], (way * .080, 0, .138), M['black'], seg=14), sphere('tg', .017, (way * .030, 0, .142), M['gold'], seg=12), cyl('th', .020, .010, (way * .110, 0, .100), M['gold'], seg=16, rot=(0, 90, 0)), box('ti', (.005, .060, .045), (way * -.0345, 0, .135), M['glow'], bevel=.001, grain=False)]; [W_(a) for a in (-.075, .0, .075)]
    for i in range(n):
        a = -way * (.235 + i * .200); c = ('red', 'blue', 'green', 'gold')[i % 4]; O += [box('tk', (.170, .092, .050), (a, 0, .068), M[c], bevel=.005, grain=False), cyl('tl', .005, .05, (a + way * .100, 0, .045), M['gold'], seg=8, rot=(0, 90, 0))]; W_(a - .050, .024); W_(a + .050, .024)
        if i % 3 == 0: [O.append(sphere('tm', .022, (a + p, r, .106), M[m], seg=10)) for p, r, m in ((-.045, -.018, 'gold'), (.0, .020, 'red'), (.045, -.014, 'green'), (-.012, -.026, 'blue'), (.032, .022, 'white'))]
        elif i % 3 == 1: O.append(box('tn', (.090, .070, .060), (a, 0, .122), M['wrap1'], bevel=.003, grain=False)); O.append(box('to', (.016, .074, .063), (a, 0, .122), M['red'], bevel=.001, grain=False))
        else: [O.append(cyl('tq', .016, .15, (a, p, r), M['pale'], seg=12, rot=(0, 90, 0))) for p, r in ((-.026, .108), (.010, .108), (-.008, .136))]
    return place('train', O, x, y, z, 0, s)


def rocker(x, y, rot, M, s=1.0):
    """A dapple grey rocking horse, looking along +x before it's turned."""
    w, r = M['white'], M['red']; O = [taper('rb', [(-.30, 0, .60), (-.12, 0, .585), (.10, 0, .590), (.27, 0, .625)], [(.085, .10), (.120, .135), (.115, .130), (.095, .115)], w, seg=20), taper('rn', [(.23, 0, .655), (.34, 0, .78), (.405, 0, .92)], [(.080, .115), (.062, .090), (.050, .068)], w, seg=18), taper('rh', [(.385, 0, .945), (.47, 0, .895), (.545, 0, .835)], [(.052, .068), (.046, .058), (.036, .040)], w, seg=18)]
    for q in (-1, 1):
        O += [taper('rl', [(.25, q * .070, .56), (.345, q * .125, .40), (.42, q * .150, .235)], [(.050, .060), (.032, .036), (.026, .030)], w, seg=12), taper('rk', [(-.27, q * .070, .58), (-.315, q * .125, .41), (-.415, q * .150, .235)], [(.060, .075), (.036, .042), (.026, .030)], w, seg=12), taper('rf', [(.415, q * .150, .245), (.43, q * .152, .190)], [.030, .036], M['black'], seg=12), taper('rf', [(-.41, q * .150, .245), (-.425, q * .152, .190)], [.030, .036], M['black'], seg=12), taper('re', [(.395, q * .030, .985), (.400, q * .042, 1.045)], [.018, .004], w, seg=8, n=4), sphere('ry', .011, (.468, q * .041, .925), M['black'], seg=10)]
        arc_ = [(.66 * math.sin(t), .66 * (1 - math.cos(t))) for t in np.linspace(-.98, .98, 25)]; O.append(extrude('rr', [(a, b + .020 + (.046 if abs(a) < .5 else .046)) for a, b in arc_[::-1]] + [(a, b + .0) for a, b in arc_], .040, (0, q * .152, .0), M['green'], rot=(90, 0, 0), bevel=.005))
        O.append(box('rs', (.96, .05, .030), (0, q * .152, .170), M['gold'], bevel=.006, grain=False))
        O.append(tube('rq', [(.525, q * .038, .862), (.44, q * .058, .868), (.30, q * .078, .86), (.10, q * .060, .775)], .008, r, seg=1))
    O += [box('rc', (.05, .34, .026), (a, 0, .170 + .013), M['gold'], bevel=.005, grain=False) for a in (-.36, .36)]; O += [taper('rd', [(-.10, 0, .700), (.0, 0, .682), (.13, 0, .712)], [(.095, .030), (.100, .030), (.085, .040)], r, seg=16), taper('rg', [(-.02, 0, .59), (.02, 0, .59)], [(.128, .145), (.128, .145)], M['gold'], seg=24, n=2, ends=False)]
    for i in range(9): t = i / 8; p = Vector((.405, 0, 1.01)).lerp(Vector((.20, 0, .75)), t); O.append(taper('rm', [tuple(p), tuple(p + Vector((-.055, .030 * (-1) ** i, -.01))), tuple(p + Vector((-.075, .060 * (-1) ** i, -.085)))], [.020, .024, .004], M['black'], seg=8, n=4))
    for i in range(6): O.append(taper('rt', [(-.335, .01 * (i - 2.5), .655), (-.45, .016 * (i - 2.5), .62 - .01 * i), (-.50, .020 * (i - 2.5), .42 + .02 * i)], [.020, .026, .004], M['black'], seg=8, n=5))
    O.append(tube('rw', [(.548, -.03, .868), (.556, 0, .880), (.548, .03, .868)], .007, r, seg=1)); return place('rocker', O, x, y, 0, rot, s)


def elf(x, y, z, rot, M, lean=18, coat='green', legs=('red', 'white'), nod=(24, 14), mug=True, s=1.0, name='elf'):
    """Fast asleep and sitting down, looking along -y before he's turned. z is the seat."""
    c, t = M[coat], M['red' if coat == 'green' else 'green']; B = []
    B += [taper('eb', [(0, .0, .03), (0, .0, .14), (0, .005, .27), (0, .005, .345)], [(.145, .125), (.140, .125), (.105, .092), (.055, .050)], c, seg=20), lathe('eq', [(.100, -.018), (.152, -.016), (.152, .016), (.100, .018)], (0, 0, .115), M['leather'], seg=26), box('ek', (.050, .012, .044), (0, -.142, .115), M['gold'], bevel=.004, grain=False)] + [sphere('eo', .011, (0, -.128 + .026 * i, .175 + .052 * i), M['gold'], seg=10) for i in range(3)]
    for i in range(9): a = 2 * math.pi * i / 9; p = [(.050 * math.cos(a), .046 * math.sin(a), .338), (.105 * math.cos(a), .098 * math.sin(a), .322), (.155 * math.cos(a + .0), .145 * math.sin(a), .285)]; B.append(taper('ec', p, [(.030, .010), (.042, .010), (.006, .006)], t, seg=8, n=4)); B.append(sphere('ej', .011, tuple(p[2]), M['gold'], seg=8))
    for q in (-1, 1): B += [taper('ea', [(q * .100, .005, .285), (q * .175, -.045, .190), (q * .105, -.150, .140)], [.047, .043, .036], c, seg=14), lathe('ew', [(.024, -.014), (.044, -.012), (.044, .012), (.024, .014)], (q * .112, -.142, .142), M['fluff'], seg=14, rot=(70, 0, q * 48)), sphere('eh', .034, (q * .060, -.180, .136), M['skin'], seg=14, scale=(1.2, 1, .9))]
    if mug: B += [lathe('em', [(0, 0), (.036, 0), (.041, .085), (.037, .085), (.033, .070), (0, .068)], (0, -.196, .112), M['red'], seg=22), lathe('eu', [(0, .066), (.0345, .066), (.0345, .076), (.018, .088), (0, .084)], (0, -.196, .112), M['fluff'], seg=16)]
    hx, hy, hz = 0, -.010, .445; H = [sphere('fh', .108, (0, 0, 0), M['skin'], seg=24, scale=(1, .95, 1.0)), sphere('fn', .021, (0, -.108, -.008), M['rosy'], seg=12), taper('fs', [(-.030, -.092, -.046), (0, -.103, -.055), (.030, -.092, -.046)], [.003, .0055, .003], M['rosy'], seg=6, n=4)]
    for q in (-1, 1): H += [taper('fe', [(q * .056, -.088, .020), (q * .038, -.100, .010), (q * .020, -.104, .020)], [.0025, .0048, .0025], M['black'], seg=6, n=5), sphere('fc', .025, (q * .060, -.078, -.026), M['rosy'], seg=12, scale=(1, .5, .8)), taper('fr', [(q * .096, 0, .0), (q * .140, .012, .020), (q * .180, .020, .050)], [(.020, .030), (.014, .026), (.003, .004)], M['skin'], seg=10, n=4), taper('fb', [(q * .058, -.086, .046), (q * .038, -.098, .050), (q * .020, -.102, .044)], [.003, .006, .004], M['hair'], seg=6, n=4)]
    for i in range(10): a = -2.5 + i * .55; H.append(taper('fl', [(.090 * math.sin(a), .020 + .080 * math.cos(a) * .8, .050), (.106 * math.sin(a), .020 + .096 * math.cos(a) * .9, -.005), (.100 * math.sin(a), .020 + .090 * math.cos(a) * .9, -.050)], [.018, .022, .005], M['hair'], seg=8, n=4) if abs(math.sin(a)) < .99 and math.cos(a) > -.55 else None)
    H += [lathe('ft', [(.082, -.018), (.114, -.022), (.122, .0), (.112, .022), (.080, .018)], (0, .004, .058), M['fluff'], seg=26), taper('fp', [(0, .004, .055), (.0, .010, .140), (.035, .020, .220), (.110, .026, .250), (.180, .024, .205), (.205, .020, .130)], [.104, .086, .060, .040, .025, .012], t, seg=20), sphere('fq', .030, (.208, .018, .105), M['fluff'], seg=14)]; h = join('hd', [o for o in H if o], 'static', (0, 0, 0)); h.rotation_euler = (rad(nod[0]), rad(nod[1]), 0); h.location = (hx, hy, hz); B.append(h); b = join('bd', B, 'static', (0, 0, 0)); b.rotation_euler = (-rad(lean), 0, 0); L = [b]
    for q in (-1, 1):
        P = [Vector((q * .062, -.030, .055)), Vector((q * .085, -.200, .070)), Vector((q * .090, -.330, .035)), Vector((q * .096, -.365, -.110)), Vector((q * .100, -.372, -.235))]; n = 11; U = []
        for i in range(n + 1): u = i / n * 4; k = min(3, int(u)); U.append(P[k].lerp(P[k + 1], u - k))
        for i in range(n): L.append(taper('el', [tuple(U[i]), tuple(U[i + 1])], [.056 - .0016 * i, .0545 - .0016 * i], M[legs[i % 2]], seg=14, n=2, ends=False))
        L += [taper('es', [(q * .100, -.370, -.225), (q * .101, -.378, -.290), (q * .104, -.440, -.305), (q * .108, -.520, -.290), (q * .110, -.545, -.235)], [.050, .052, .048, .030, .010], M['leather'], seg=14), lathe('ez', [(.034, -.014), (.058, -.012), (.058, .014), (.034, .016)], (q * .100, -.371, -.225), M['fluff'], seg=16), sphere('ei', .017, (q * .110, -.545, -.222), M['gold'], seg=10)]
    return place(name, L, x, y, z, rot, s)


def mug(x, y, z, M, col='red', rot=0):
    """Cocoa with a marshmallow in it."""
    place('mug', [lathe('mg', [(0, 0), (.036, 0), (.041, .004), (.042, .088), (.037, .088), (.034, .074), (0, .072)], (0, 0, 0), M[col], seg=24), cyl('mc', .0355, .002, (0, 0, .0745), M['cocoa'], seg=22), tube('mh', [(.039, 0, .070), (.070, 0, .064), (.072, 0, .032), (.040, 0, .020)], .0065, M[col], seg=2), box('mm', (.018, .018, .014), (.008, .004, .081), M['fluff'], bevel=.004, rot=(8, 12, 30), grain=False), box('mm', (.017, .017, .014), (-.014, -.006, .080), M['fluff'], bevel=.004, rot=(-10, 6, 0), grain=False)], x, y, z, rot)


def stocking(axis, pos, a, z, M, face, col='red', d=.03):
    """A knitted stocking, full of something lumpy. z is the nail."""
    O = [extrude('sk', [(-.045, 0), (.045, 0), (.046, -.16), (.062, -.215), (.118, -.245), (.128, -.290), (.098, -.318), (.030, -.312), (-.028, -.285), (-.048, -.215)][::-1], .040, (0, 0, -.045), M[col], rot=(90, 0, 0), bevel=.014, smooth=60), box('sc', (.112, .066, .060), (0, 0, -.028), M['fluff'], bevel=.016, grain=False), tube('sl', [(.030, 0, -.005), (.045, 0, .030), (.018, 0, .030), (.012, 0, -.005)], .005, M['gold'], seg=1), sphere('sp', .028, (-.012, .002, .016), M['gold'], seg=12)]; rot = {('y', -1): 0, ('x', 1): 90, ('y', 1): 180, ('x', -1): -90}[(axis, face)]; p = AX(axis, pos, face, d, a, z); return place('stock', O, *p, rot)


def fairy(P, M, sag=.16, every=.17, seed=1):
    """A string of little lamps, looped from point to point."""
    i = 0
    for a, b in zip(P, P[1:]):
        a, b = Vector(a), Vector(b); pt = lambda t: a.lerp(b, t) - Vector((0, 0, sag * 4 * t * (1 - t))); tube('fw', [tuple(pt(t)) for t in np.linspace(0, 1, 9)], .0035, M['green'], seg=1); n = int((a - b).length / every)
        for k in range(n): p = pt((k + .5) / n); i += 1; cyl('fc', .0075, .018, (p.x, p.y, p.z - .006), M['green'], seg=8); sphere('fl', .014, (p.x, p.y, p.z - .026), M[('lampy', 'lampr', 'lampy', 'lampg', 'lampy', 'lampb')[i % 6]], seg=10, scale=(1, 1, 1.35))


def framed_print(axis, pos, a, z, k, M, face, w=.60, h=.78):
    rot = {('y', -1): 0, ('x', 1): 90, ('y', 1): 180, ('x', -1): -90}[(axis, face)]; box('fp', SZ(axis, .028, w + .10, h + .10), AX(axis, pos, face, .014, a, z), M['wood'], bevel=.008, grain=False); box('fg', SZ(axis, .004, w + .030, h + .030), AX(axis, pos, face, .0290, a, z), M['gold'], bevel=.001, grain=False); plane('fa', w, h, AX(axis, pos, face, .0325, a, z), M[f'print{k}'], rot=(0, 0, rot))


def lantern(x, y, H, M, drop=.55, power=18):
    """A square brass lantern on a chain, with a warm glass middle."""
    z = H - drop; cyl('lc', .005, drop - .12, (x, y, H - (drop - .12) / 2), M['gold'], seg=8); lathe('lr', [(0, .02), (.040, .018), (.050, 0), (0, 0)][::-1], (x, y, H - .020), M['gold'], seg=16); lathe('lt', [(.115, 0), (.060, .060), (.020, .085), (.016, .11), (0, .115)], (x, y, z), M['gold'], seg=4, rot=(0, 0, 45), smooth=5); box('lb', (.150, .150, .018), (x, y, z - .215), M['gold'], bevel=.004, grain=False); q_ = box('lg', (.112, .112, .195), (x, y, z - .105), M['milk'], bevel=.002, grain=False); q_.visible_shadow = False
    for a in (-1, 1):
        for b in (-1, 1): box('lp', (.014, .014, .205), (x + a * .062, y + b * .062, z - .104), M['gold'], bevel=.003, grain=False)
    sphere('lk', .016, (x, y, z - .234), M['gold'], seg=10); lamp('POINT', (x, y, z - .40), (1, .76, .46), power, .10)


def dollhouse(x0, M, H):
    """The front of a doll's house as big as the wall. The middle of it is four narrow leaves that fold back."""
    FW, FH = santart.FW, santart.FH; d = .0565; U = lambda y: .5 + y / FW; Vv = lambda z: z / FH      # seen from in front, +y is on the right
    for s in (-1, 1):
        a, b = sorted((s * (DOOR + .004), s * FW / 2)); box('hb', (d - .0015, b - a, FH), (x0 + (d - .0015) / 2, (a + b) / 2, FH / 2), M['white'], bevel=.003, grain=False); plane('hf', b - a - .004, FH - .004, (x0 + d, (a + b) / 2, FH / 2), M['front'], rot=(0, 0, 90), uv=(U(a + .002), .001, U(b - .002), .999))
    box('hb', (d - .0015, 2 * DOOR + .008, FH - DTOP - .004), (x0 + (d - .0015) / 2, 0, (FH + DTOP + .004) / 2), M['white'], bevel=.002, grain=False); plane('hf', 2 * DOOR, FH - DTOP - .008, (x0 + d, 0, (FH + DTOP + .003) / 2), M['front'], rot=(0, 0, 90), uv=(U(-DOOR), Vv(DTOP + .006), U(DOOR), .999))
    # leaves: A and B on the right as you face it, C and D on the left. They turn on their front edges
    for n_, y0, y1, hy in (('leafA', .43, .86, .86), ('leafB', 0, .43, .43), ('leafC', -.43, 0, -.43), ('leafD', -.86, -.43, -.86)):
        c, w = (y0 + y1) / 2, y1 - y0; f = x0 + d; O = [box('lb', (.026, w - .003, DTOP - .008), (f - .0150, c, DTOP / 2), M['white'], 'move', bevel=.0012, grain=False), plane('lf', w - .0036, DTOP - .010, (f - .0005, c, DTOP / 2), M['front'], 'move', rot=(0, 0, 90), uv=(U(y0 + .0018), Vv(.005), U(y1 - .0018), Vv(DTOP - .005))), plane('lp', w - .05, DTOP - .06, (f - .0294, c, DTOP / 2), M['paper'], 'move', rot=(0, 0, -90), uv=(0, 0, .7, 3.8))] + [box('lt', (.008, .030, DTOP - .008), (f - .0315, y, DTOP / 2), M['green'], 'move', bevel=.002, grain=False) for y in (y0 + .018, y1 - .018)] + [box('lt', (.008, w - .066, .030), (f - .0315, c, z), M['green'], 'move', bevel=.002, grain=False) for z in (.020, 1.20, DTOP - .022)]
        for z in (.28, 1.20, 2.12): O.append(cyl('lh', .0058, .075, (f - .0055, hy - (.004 if hy > c else -.004) * 1, z), M['gold'], 'move', seg=10))
        o = join(n_, O, 'move', (f, hy, 0)); o['ghost'] = 1
    # cornice, a steep slate roof in scallops, three dormers and two chimneys
    box('hc', (.145, FW + .10, .075), (x0 + .0725, 0, FH + .0375), M['white'], bevel=.014, grain=False); z0, z1 = FH + .070, H - .10; xa, xb = x0 + .190, x0 + .050; rows = 7; v, f_, k_ = [], [], []
    for j in range(rows):
        t0, t1 = j / rows, (j + 1.35) / rows; n = 26 + (j % 2); w = (FW + .12) / 26; za, zb = z0 + (z1 - z0) * t0, min(z1 + .04, z0 + (z1 - z0) * t1); px, qx = xa + (xb - xa) * t0 + .016, xa + (xb - xa) * (zb - z0) / (z1 - z0)
        for i in range(n):
            y = -(FW + .12) / 2 + (i + (.5 if n == 26 else 0)) * w; a, b = max(-(FW + .12) / 2, y - w / 2 + .002), min((FW + .12) / 2, y + w / 2 - .002); base = len(v); q = 6
            if b - a < .02: continue
            for s in range(q + 1): u = s / q; v.append((px - .004 * (1 - math.sin(math.pi * u)), a + (b - a) * u, za + .030 * (1 - math.sin(math.pi * u))))
            v += [(qx, b, zb), (qx, a, zb)]; f_.append(tuple(range(base, base + q + 3)))
    o = mesh('roof', v, f_, M['slate']); md = o.modifiers.new('s', 'SOLIDIFY'); md.thickness = .008; md.offset = -1; bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_apply(modifier='s'); box_uv(o); Y = FW / 2 + .055; mesh('roofb', [(x0 + .001, -Y, z0), (xa - .004, -Y, z0), (xb - .004, -Y, z1), (x0 + .001, -Y, z1), (x0 + .001, Y, z0), (xa - .004, Y, z0), (xb - .004, Y, z1), (x0 + .001, Y, z1)], [(0, 1, 2, 3), (7, 6, 5, 4), (1, 5, 6, 2), (3, 2, 6, 7), (0, 4, 5, 1)], M['pink']); box('hr', (.060, FW + .14, .035), (x0 + .045, 0, z1 + .018), M['gold'], bevel=.008, grain=False)
    for i, y in enumerate((-1.06, 0, 1.06)):
        z, w, h = z0 + .055, .34, .36; xf = x0 + .215; box('dm', (.19, w, h), (xf - .095, y, z + h / 2), M['pink'], bevel=.003, grain=False); cx = (-.645, .215, .645)[i]; plane('dp', .30, .300, (xf + .0012, y, z + h * .46), M['front'], rot=(0, 0, 90), uv=(U(cx - .15), Vv(1.90 - .150 + .05), U(cx + .15), Vv(1.90 + .150 + .05)))
        for s in (-1, 1): beam3('dr', (xf - .075, y + s * (w / 2 + .050), z + h - .035), (xf - .075, y - s * .004, z + h + .135), .215, .026, M['slate'], up=(1, 0, 0), bevel=.004); beam3('dw', (xf + .016, y + s * (w / 2 + .046), z + h - .052), (xf + .016, y - s * .002, z + h + .112), .018, .030, M['white'], up=(1, 0, 0), bevel=.003)
        mesh('dg', [(xf - .001, y - w / 2, z + h - .01), (xf - .001, y + w / 2, z + h - .01), (xf - .001, y, z + h + .115)], [(0, 1, 2)], M['white']); sphere('do', .026, (xf + .004, y, z + h + .035), M['gold'], seg=14, scale=(.4, 1, 1)); box('ds', (.05, w + .06, .022), (xf + .012, y, z + .012), M['white'], bevel=.005, grain=False)
    for y in (-.53, .53): box('hk', (.10, .15, .34), (x0 + .075, y, H - .17 - .004), M['brick'], bevel=.004, grain=False); box('hk', (.125, .175, .035), (x0 + .078, y, H - .115), M['white'], bevel=.006, grain=False)
    # the way through behind it
    t = DOOR + .055; top_ = DTOP + .045; xe = x0 - .70
    for q in (-1, 1): wall('y', q * t, xe, x0 + .002, 0, top_, M['paper'], face=-q); box('hs', (.70, .020, .12), (x0 - .35, q * (t - .010), .06), M['green'], bevel=.004, grain=False); wall('x', x0 + .002, *sorted((q * (DOOR + .004), q * (t + .001))), 0, top_, M['white'], face=-1)
    slab(xe, x0 + .03, -t, t, 0, M['floor']); slab(xe, x0 + .002, -t, t, top_, M['pale'], up=False); wall('x', x0 + .002, -t, t, DTOP + .004, top_ + .002, M['white'], face=-1); lamp('AREA', (x0 - .36, 0, top_ - .05), (1, .82, .58), 10, .4, (0, 0, 0), 1.2)


def fireside(x, M, H, hw=.53, w=1.02, d=.46, top_=.86):
    """A brick chimney breast with an arched fire, a long wooden mantelpiece and five stockings. It faces west."""
    f = x - d; n = 16; A = [(hw * math.cos(t), top_ - .20 + .20 * math.sin(t)) for t in np.linspace(0, math.pi, n)]; hole = [(hw, .04)] + A + [(-hw, .04)]; extrude('fb', [(w, 0), (w, H), (-w, H), (-w, 0)], .10, (f + .05, 0, 0), M['brick'], rot=(90, 0, 90), holes=[hole]); [box('fs', (d - .10, .10, H), (x - (d - .10) / 2, q * (w - .05), H / 2), M['brick'], bevel=0, grain=False) for q in (-1, 1)]
    m = len(hole); wide = [(a * (1 + .004 / hw), b + (.004 if b > .05 else 0)) for a, b in hole]; v = [(xx, a, b) for xx in (f + .094, x - .02) for a, b in wide]; mesh('fi', v, [(i, i + m, i + m + 1, i + 1) for i in range(m - 1)], M['char'], smooth=40); mesh('fj', [(x - .02, a, b) for a, b in wide], [tuple(range(m))[::-1]], M['char']); slab(f + .0195, x - .02, -hw - .004, hw + .004, .05, M['char']); box('fh', (.40, 2 * w + .10, .050), (f - .20 + .02, 0, .025), M['stone'], bevel=.008, grain=False)
    for i in range(n - 1): a0, a1 = A[i], A[i + 1]; c = ((a0[0] + a1[0]) / 2, (a0[1] + a1[1]) / 2); an = math.degrees(math.atan2((c[1] - top_ + .20) / .20 * hw, c[0])); nrm = Vector((c[0] / hw ** 2, (c[1] - top_ + .20) / .04)).normalized(); box('fv', (.030, math.hypot(a0[0] - a1[0], a0[1] - a1[1]) * .97, .125), (f - .006, c[0] + nrm.x * .064, c[1] + nrm.y * .064), M['stone'], bevel=.006, rot=(math.degrees(math.atan2(nrm.y, nrm.x)) - 90, 0, 0), grain=False)
    zm = 1.20; box('fm', (.235, 2 * w + .22, .070), (f - .075, 0, zm), M['wood'], bevel=.012); box('fn', (.120, 2 * w + .10, .070), (f - .050, 0, zm - .068), M['wood'], bevel=.010); [box('fo', (.10, .11, .20), (f - .040, q * (w - .12), zm - .19), M['wood'], bevel=.012) for q in (-1, 1)]
    for i in range(5): y = -.72 + i * .36; stocking('x', f - .158, y, zm - .038, M, -1, ('red', 'green', 'blue', 'green', 'red')[i], .030); sphere('fk', .010, (f - .195, y + .0, zm - .020), M['gold'], seg=8)
    q = random.Random(3)
    for _ in range(60): a, b = q.uniform(-.34, .34), q.uniform(f + .12, x - .10); k = q.uniform(.014, .030); sphere('em', k, (b, a, .052 + k * .4), M['ember' if q.random() < .66 else 'char'], seg=7, scale=(1.2, 1, .7))
    for i, (a0, b0, a1, b1, z) in enumerate(((-.30, .16, .28, .22, .100), (-.26, .30, .32, .27, .105), (-.30, .28, .20, .17, .175), (.30, .29, -.12, .20, .180))): beam3('lg', (f + b0, a0, z), (f + b1, a1, z + .02), .078, .078, M['char'], bevel=.024)
    for q_ in (-1, 1): tube('fd', [(f + .06, q_ * .33, .050), (f + .06, q_ * .33, .20), (f + .055, q_ * .33, .29)], .012, M['iron'], seg=2); sphere('fe', .024, (f + .055, q_ * .33, .305), M['gold'], seg=14); box('fg', (.30, .020, .020), (f + .19, q_ * .33, .085), M['iron'], bevel=.003, grain=False)
    for i, a in enumerate((-.20, .02, .22)): empty(f'fire{i}', (f + .21, a, .13)); lamp('POINT', (f + .16, 0, .24), (1, .42, .12), 5, .08); lamp('AREA', (f - .05, 0, .36), (1, .50, .20), 40, .5, (0, 90, 0), .9); return f, zm + .035


def pigeonholes(x0, x1, y, z0, z1, nx, nz, M, d=.30, seed=4, axis='y', face=-1, mark=()):
    """A wall of little square boxes stuffed with letters. mark lists (column, row) to put the game's letters in."""
    w, h = x1 - x0, z1 - z0; cx = (x0 + x1) / 2; B = lambda s, p, m='wood', b=.004: box('pg', SZ(axis, *s), AX(axis, y, face, *p), M[m], bevel=b, grain=False); B((.014, w, h), (.007, cx, (z0 + z1) / 2)); q = random.Random(seed); cw, ch = w / nx, h / nz; v = {k: ([], []) for k in ('cloth', 'white', 'muzzle', 'ice')}
    for i in range(nx + 1): B((d, .016, h), (d / 2, x0 + i * cw, (z0 + z1) / 2), 'pale', .002)
    for j in range(nz + 1): B((d + .006, w + .016, .016), ((d + .006) / 2, cx, z0 + j * ch), 'pale', .002)
    B((d + .05, w + .09, .050), ((d + .05) / 2, cx, z1 + .032), 'wood', .010); B((d + .03, w + .06, .060), ((d + .03) / 2, cx, z0 - .038), 'wood', .008); M_ = [tuple(k) for k in mark]
    for i in range(nx):
        for j in range(nz):
            a, b = x0 + (i + .5) * cw, z0 + j * ch + .008
            if (i, j) in M_: empty(f'pig{M_.index((i, j))}', AX(axis, y, face, d * .72, a, b + .054)); continue
            n = q.choice((0, 2, 4, 5, 6)); t = -cw / 2 + .016
            for k in range(n):
                lean = q.uniform(-.25, .25); e = q.uniform(.55, .80) * ch; l = q.uniform(.55, .95) * d; x_ = a + t + .010; t += q.uniform(.014, .026); V_, F_ = v[q.choice(('cloth', 'white', 'muzzle', 'ice', 'white'))]; m = len(V_); th = .0045; off = lean * e * .35; V_ += [AX(axis, y, face, p, x_ + s * th + (off if r else 0), b + (e if r else 0)) for p in (.016, l) for r in (0, 1) for s in (-1, 1)]; F_ += [(m + 4, m + 5, m + 7, m + 6), (m + 2, m + 6, m + 7, m + 3), (m, m + 4, m + 6, m + 2), (m + 5, m + 1, m + 3, m + 7)]
                if t > cw / 2 - .03: break
    for k, (V_, F_) in v.items():
        if V_: o = mesh('ltr', V_, F_, M[k]); bm = bmesh.new(); bm.from_mesh(o.data); [bmesh.ops.recalc_face_normals(bm, faces=bm.faces)]; bm.to_mesh(o.data); bm.free()


def mailsack(x, y, M, h=.62, r=.26, seed=1, letters=9, lie=False):
    """A sack so full of letters that they're coming out of the top."""
    k = sack((x, y, 0), M, h, r, seed, lie); q = random.Random(seed)
    if not lie:
        for i in range(letters): a = q.uniform(0, 6.28); d = q.uniform(0, r * .50); box('ml', (.150, .004, .100), (x + d * math.cos(a), y + d * math.sin(a), h * q.uniform(.98, 1.08)), M[q.choice(('white', 'cloth', 'muzzle', 'ice'))], bevel=0, rot=(q.uniform(-50, 50), q.uniform(-50, 50), q.uniform(0, 180)), grain=False)
    return k


def pillarbox(x, y, rot, M, r=.215, h=1.40):
    """A red iron pillar box with a cap of snow. Just the place for a robin."""
    O = [cyl('pb', r * 1.10, .13, (0, 0, .065), M['black'], seg=36), cyl('pc', r, h - .30, (0, 0, .13 + (h - .30) / 2), M['red'], seg=36), lathe('pd', [(r, h - .185), (r * 1.14, h - .170), (r * 1.16, h - .120), (r * 1.10, h - .105), (r * 1.02, h - .060), (r * .60, h - .012), (0, h)], (0, 0, 0), M['red'], seg=36, smooth=60), lathe('pe', [(r * 1.0, h - .078), (r * 1.04, h - .050), (r * .84, h - .006), (r * .4, h + .020), (0, h + .026)], (0, 0, 0), M['fluff'], seg=30, smooth=70), lathe('pf', [(r, .130), (r * 1.06, .135), (r * 1.06, .165), (r, .170)], (0, 0, 0), M['red'], seg=36)]
    O += [box('pg', (.230, .030, .036), (0, -r - .004, h - .290), M['black'], bevel=.004, grain=False), box('ph', (.260, .046, .018), (0, -r - .006, h - .262), M['red'], bevel=.005, grain=False), box('pi', (.145, .012, .180), (0, -r - .003, h - .450), M['cream'], bevel=.003, grain=False), box('pj', (.170, .010, .205), (0, -r - .000, h - .450), M['gold'], bevel=.003, grain=False), box('pk', (.24, .014, .56), (0, -r + .002, h - .87), M['red'], bevel=.004, grain=False), sphere('pl', .013, (.085, -r - .010, h - .86), M['gold'], seg=10)] + [box('pm', (.100 - .02 * (i % 2), .004, .008), (0, -r - .0105, h - .395 - i * .028), M['black'], bevel=0, grain=False) for i in range(5)]; return place('pillarbox', O, x, y, 0, rot)


def bale(x, y, z, rot, M, w=.90, d=.44, h=.38, seed=1):
    """A bale of straw with two strings round it and a few stalks sticking out."""
    q = random.Random(seed); O = [box('hb', (w, d, h), (0, 0, h / 2), M['straw'], bevel=.022, grain=False)] + [box('hs', (.012, d + .006, h + .006), (s * w * .24, 0, h / 2), M['red'], bevel=.002, grain=False) for s in (-1, 1)]
    for _ in range(34): s = q.randrange(3); a, b = q.uniform(-.45, .45), q.uniform(-.42, .42); p = ((a * w, b * d, h) if s == 0 else (a * w, -d / 2, h * (b + .5)) if s == 1 else (w / 2 * q.choice((-1, 1)), b * d, h * (a + .5))); O.append(cyl('hq', .0028, q.uniform(.07, .14), p, M['straw'], seg=4, rot=(q.uniform(-80, 80), q.uniform(-80, 80), 0)))
    return place('bale', O, x, y, z, rot)


def sleigh(x, M, kind='move'):
    """Santa's sleigh, with its nose along -x: a scarlet body with a swan's curl, gold runners, a buttoned green seat and a sack as big as a sofa."""
    O = []; A = O.append; k = kind; side_ = [(1.20, .42), (1.27, .70), (1.30, .98), (1.25, 1.10), (1.16, 1.13), (1.06, 1.06), (.98, .92), (.84, .80), (.62, .74), (.38, .74), (.14, .72), (-.06, .66), (-.24, .60), (-.44, .58), (-.62, .63), (-.78, .74), (-.90, .90), (-1.02, 1.03), (-1.17, 1.07), (-1.29, .99), (-1.30, .86), (-1.21, .80), (-1.13, .85), (-1.12, .90), (-1.07, .84), (-1.06, .66), (-.98, .48), (-.84, .36), (-.60, .30), (.80, .30), (1.06, .33)]
    def smooth(P, n=5): out = []; m = len(P); [out.append(tuple(.5 * (2 * b[j] + (c[j] - a[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (3 * b[j] - a[j] - 3 * c[j] + d[j]) * t ** 3) for j in (0, 1))) for i in range(m) for a, b, c, d in [(P[i - 1], P[i], P[(i + 1) % m], P[(i + 2) % m])] for t in np.arange(n) / n]; return out
    S_ = smooth(side_, 3); Wd = .50
    for q in (-1, 1): A(extrude('sl', S_, .036, (0, q * Wd, 0), M['red'], k, rot=(90, 0, 0), bevel=.006, smooth=45)); A(tube('sm', [(a, q * (Wd + .024), b) for a, b in S_], .013, M['gold'], k, seg=1, cyclic=True)); A(tube('sn', [(a, q * (Wd + .022), b) for a, b in [(-.84, .48), (-.50, .42), (.10, .42), (.70, .42), (1.02, .50), (1.10, .74), (1.00, .70), (.80, .62), (.30, .58), (-.20, .50), (-.62, .50)]], .006, M['gold'], k, seg=2, cyclic=True))
    [A(tube('so', [(px + .065 * (1 - u) * math.cos(a * s_), q * (Wd + .026), pz + .065 * (1 - u) * math.sin(a * s_)) for u, a in [(i / 20, i / 20 * 9) for i in range(18)]], .007, M['gold'], k, seg=1)) for q in (-1, 1) for px, pz, s_ in ((.92, .62, 1), (-.74, .50, -1))]
    low = [(1.19, .43), (1.06, .34), (.80, .31), (-.60, .31), (-.84, .37), (-.98, .49), (-1.055, .67)]; v = [(a, s * (Wd - .016), b) for a, b in low for s in (-1, 1)]; f = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(low) - 1)]; o = mesh('sf', v, f, M['red'], k, 50); md = o.modifiers.new('s', 'SOLIDIFY'); md.thickness = .026; md.offset = 0; bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_apply(modifier='s'); box_uv(o); A(o)
    bk = [(1.19, .42), (1.255, .70), (1.285, .97), (1.24, 1.085)]; v = [(a, s * (Wd - .016), b) for a, b in bk for s in (-1, 1)]; o = mesh('sg', v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(3)], M['red'], k, 50); md = o.modifiers.new('s', 'SOLIDIFY'); md.thickness = .028; md.offset = 0; bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_apply(modifier='s'); box_uv(o); A(o)
    # the seat, its back, and a footboard
    A(box('st', (.50, .96, .10), (.02, 0, .700), M['velvet'], k, bevel=.034, grain=False)); A(box('su', (.46, .965, .34), (.03, 0, .485), M['red'], k, bevel=.006, grain=False)); A(box('sv', (.10, .96, .56), (.305, 0, .955), M['velvet'], k, bevel=.040, rot=(0, 9, 0), grain=False)); A(box('sw', (.040, .98, .62), (.370, 0, .935), M['red'], k, bevel=.010, rot=(0, 9, 0), grain=False)); A(cyl('sx', .022, 1.0, (.418, 0, 1.245), M['gold'], k, seg=14, rot=(90, 0, 0)))
    for i in range(5):
        for j in range(2): A(sphere('sb', .012, (.262 - .010 * j + .030 * j, -.36 + i * .18, .86 + j * .19), M['gold'], k, seg=8))
    # runners
    for q in (-1, 1):
        y = q * .46; A(tube('rn', [(1.34, y, .055), (1.10, y, .030), (.3, y, .030), (-.6, y, .030), (-1.05, y, .045), (-1.36, y, .16), (-1.50, y, .36), (-1.46, y, .56), (-1.32, y, .62), (-1.24, y, .53), (-1.31, y, .46)], .026, M['gold'], k, seg=3))
        for a, b in ((-.72, -.62), (.10, .06), (.92, .84)): A(tube('rs', [(a, y, .040), (a + .01, y * .99, .17), (b, y * .97, .315)], .017, M['gold'], k, seg=2)); A(sphere('rb', .030, (a + .01, y * .99, .165), M['gold'], k, seg=12))
        A(tube('rt', [(-.72, y, .17), (.10, y, .155), (.92, y, .17)], .011, M['gold'], k, seg=1))
    A(cyl('ra', .016, .94, (-1.44, 0, .50), M['gold'], k, seg=12, rot=(90, 0, 0))); 
    for q in (-1, 1): A(cyl('lq', .010, .24, (-.90, q * .53, .98), M['gold'], k, seg=10)); A(lathe('lr', [(0, 0), (.040, .004), (.046, .020), (.046, .100), (.056, .108), (.020, .150), (0, .158)], (-.90, q * .53, 1.095), M['milk'], k, seg=8, smooth=10)); A(lathe('ls', [(.046, .098), (.060, .106), (.022, .152), (0, .162)], (-.90, q * .53, 1.097), M['gold'], k, seg=8, smooth=10))
    # the sack, with parcels and a bear looking out of the top
    b = taper('bg', [(.80, 0, .33), (.80, 0, .58), (.80, 0, .92), (.79, 0, 1.16), (.78, 0, 1.30)], [(.30, .40), (.345, .455), (.335, .45), (.27, .36), (.24, .33)], M['sack'], k, seg=26); A(b); A(tube('bc', [(.78 + .255 * math.sin(t) * .98, .345 * math.cos(t), 1.285) for t in np.linspace(0, 2 * math.pi, 20, endpoint=False)], .022, M['sack'], k, seg=1, cyclic=True))
    for (a, c, z, w, d_, h_, r_, n_, rb) in ((.68, -.17, 1.20, .24, .24, .26, 12, 1, 'red'), (.72, .20, 1.16, .26, .22, .22, -18, 2, 'gold'), (.92, -.02, 1.22, .22, .26, .34, 30, 0, 'gold'), (.94, .22, 1.20, .18, .18, .18, 5, 3, 'green')): o = present(a, c, z, w, d_, h_, r_, n_, M, rb, k); A(o)
    A(teddy(.66, .03, 1.28, -78, M, .95, 'green', k)); o = join('sleigh', O, k, (0, 0, 0)); o.location = (x, 0, 0); bpy.context.view_layer.update(); return o


def arched(x, pos, hw, z0, spring, M, face, H, a0, a1, paper='paper2', gaps=(), d=.16):
    """A papered y wall with a big round-topped window in it. Returns nothing; the view is for somebody else to hang."""
    zt = spring + hw; papered('y', pos, a0, a1, H, M, face, gaps=gaps, holes=[(x - hw, x + hw, z0, zt)], paper=paper); n = 20; A = [(x + hw * math.cos(t), spring + hw * math.sin(t)) for t in np.linspace(0, math.pi, 2 * n + 1)]; Y = lambda q: pos + face * q; w = M['wood']
    for L, c in ((A[:n + 1], x + hw), (A[n:], x - hw)): P = [(a, pos, z) for a, z in L] + [(c, pos, zt)]; m = mesh('spn', P, [tuple(range(len(P)))], M[paper]); k = m.data.polygons[0].normal.y * face; (m.data.flip_normals() if k < 0 else None); box_uv(m)
    Q = [(x + hw, z0)] + A + [(x - hw, z0)]; v = [(a, yy, z) for yy in (Y(.004), Y(-d)) for a, z in Q]; N = len(Q); o = mesh('rvl', v, [((i, i + 1, i + 1 + N, i + N) if face > 0 else (i + N, i + 1 + N, i + 1, i)) for i in range(N - 1)], M['cream'], smooth=40)
    for (p, q), (r, s) in zip([(x + hw + .036, z0)] + [(x + (hw + .036) * math.cos(t), spring + (hw + .036) * math.sin(t)) for t in np.linspace(0, math.pi, 25)], [(x + (hw + .036) * math.cos(t), spring + (hw + .036) * math.sin(t)) for t in np.linspace(0, math.pi, 25)] + [(x - hw - .036, z0)]): beam3('arc', (p, Y(.020), q), (r, Y(.020), s), .050, .095, w, up=(0, 1, 0), bevel=.006)
    box('sil', (2 * hw + .34, d + .15, .050), (x, Y(-d / 2 + .065), z0 - .002), w, bevel=.012); box('sil', (2 * hw + .22, .026, .09), (x, Y(.013), z0 - .07), w, bevel=.006, grain=False); yb = Y(-d * .62)
    for a in np.linspace(0, math.pi, 25)[:-1]: b = a + math.pi / 24; c_ = hw - .022; beam3('fr', (x + c_ * math.cos(a), yb, spring + c_ * math.sin(a)), (x + c_ * math.cos(b), yb, spring + c_ * math.sin(b)), .045, .050, w, up=(0, 1, 0), bevel=.003)
    for s in (-1, 1): box('fr', (.050, .045, spring - z0), (x + s * (hw - .022), yb, (spring + z0) / 2), w, bevel=.003, grain=False)
    for t in (-.5, 0, .5): box('fm', (.030, .032, spring - z0), (x + t * hw, yb, (spring + z0) / 2), w, bevel=.003, grain=False)
    for z, h in ((z0 + .030, .050), ((z0 + spring) / 2, .028), (spring, .050)): box('fm', (2 * hw - .07, .036, h), (x, yb, z), w, bevel=.003, grain=False)
    for t in np.linspace(0, math.pi, 7)[1:-1]: beam3('fb', (x + hw * .30 * math.cos(t), yb, spring + hw * .30 * math.sin(t)), (x + (hw - .04) * math.cos(t), yb, spring + (hw - .04) * math.sin(t)), .026, .028, w, up=(0, 1, 0), bevel=.003)
    for a in np.linspace(0, math.pi, 13)[:-1]: b = a + math.pi / 12; beam3('fb', (x + hw * .30 * math.cos(a), yb, spring + hw * .30 * math.sin(a)), (x + hw * .30 * math.cos(b), yb, spring + hw * .30 * math.sin(b)), .026, .028, w, up=(0, 1, 0), bevel=.003)


def planked(axis, pos, a0, a1, H, M, face, gaps=(), skip=(), holes=()):
    """A barn wall of upright boards between a heavy sill and a wall plate. Gaps are (from, to, height), skip is (from, to) with no battens."""
    wall(axis, pos, a0, a1, 0, H, M['barn'], [(g0, g1, -1, h) for g0, g1, h in gaps] + list(holes), face=face); G_ = [g[:2] for g in gaps]
    for s0, s1 in runs(a0, a1, G_): box('sl', SZ(axis, .070, s1 - s0, .18), AX(axis, pos, face, .035, (s0 + s1) / 2, .09), M['wood'], bevel=.010)
    for s0, s1 in runs(a0, a1, [g[:2] for g in gaps if g[2] > H - .2]): box('pl', SZ(axis, .090, s1 - s0, .17), AX(axis, pos, face, .045, (s0 + s1) / 2, H - .085), M['wood'], bevel=.012)
    n = round((a1 - a0) / .30)
    for i in range(1, n):
        a = a0 + (a1 - a0) * i / n
        if not any(s0 - .05 < a < s1 + .05 for s0, s1 in list(skip) + G_): box('bt', SZ(axis, .016, .038, H - .35), AX(axis, pos, face, .008, a, .18 + (H - .35) / 2), M['barn'], bevel=.003, grain=False)


def sleighbells(P, M, n=9, sag=.10):
    """A leather strap of round brass bells, hung in a loop."""
    a, b = Vector(P[0]), Vector(P[1]); pt = lambda t: a.lerp(b, t) - Vector((0, 0, sag * 4 * t * (1 - t))); O = [tube('bst', [tuple(pt(t)) for t in np.linspace(0, 1, 9)], .011, M['leather'], seg=1)] + [sphere('bsb', .021, tuple(pt((i + .5) / n) - Vector((0, 0, .022))), M['gold'], seg=12) for i in range(n)]; return join('bells', O, 'static')


def carrot(x, y, z, M, rot=0, tilt=80, s=1.0):
    O = [lathe('ct', [(0, 0), (.006, .010), (.018, .10), (.021, .125), (.012, .138), (0, .138)], (0, 0, 0), flat('sancarrot', (.86, .28, .035), .6), seg=12)] + [tube('cg', [(0, 0, .135), (.008 * k, .006 * k, .17), (.022 * k, .010 * (k % 2), .205)], .0035, M['green'], seg=1) for k in (-1, 0, 1)]; o = place('carrot', O, x, y, z, 0, s); o.rotation_euler = (rad(tilt), 0, rad(rot)); return o


def stall(x, side, w, k, M, y0=W3, d=1.05, h=2.22, seed=0):
    """A reindeer's stall let into the wall, with straw on the floor, a hay net, and a half door with a name on it. side is +1 for the north wall. k is whose it is."""
    q = random.Random(seed); s = side; yb = y0 + d; Y = lambda t: s * (y0 + t); wall('y', Y(d), x - w / 2, x + w / 2, 0, h, M['barn'], face=-s)
    for e in (-1, 1): wall('x', x + e * w / 2, *sorted((Y(-.001), Y(d))), 0, h, M['barn'], face=-e)
    a, b = sorted((Y(0), Y(d))); slab(x - w / 2, x + w / 2, a, b, .0, M['floor']); slab(x - w / 2, x + w / 2, a, b, h, M['roof'], up=False); O = [box('sw', (w - .02, d - .12, .10), (x, Y(d / 2 + .05), .05), M['straw'], bevel=.03, grain=False)]
    for _ in range(26): O.append(cyl('sq', .003, q.uniform(.10, .20), (x + q.uniform(-.42, .42) * w, Y(q.uniform(.12, d - .05)), q.uniform(.095, .125)), M['straw'], seg=4, rot=(q.uniform(70, 110), 0, q.uniform(0, 180))))
    O.append(sphere('hn', .15, (x + .10, Y(d - .17), 1.50), M['straw'], seg=14, scale=(.9, .75, 1.25))); [O.append(tube('hm', [(x + .10 + .139 * math.cos(t) * math.cos(u), Y(d - .17) + .118 * math.sin(t) * math.cos(u), 1.50 + .192 * math.sin(u)) for u in np.linspace(-1.5, 1.5, 9)], .005, M['rope'], seg=1)) for t in np.arange(6) * 1.047]; O.append(cyl('hr', .005, .46, (x + .10, Y(d - .17), 1.92), M['rope'], seg=6)); join('straw', O, 'static')
    f = -.030; zt = 1.16      # the half door
    for i in range(4): box('hd', (w / 4 - .016, .032, zt - .10), (x - w / 2 + .012 + (w - .024) * (i + .5) / 4, Y(f + .016), .06 + (zt - .10) / 2), M['barn'], bevel=.005, grain=False)
    for z in (.17, zt - .28): box('he', (w - .03, .026, .085), (x, Y(f - .012), z), M['wood'], bevel=.006, grain=False)
    beam3('hf', (x - w / 2 + .05, Y(f - .012), .23), (x + w / 2 - .05, Y(f - .012), zt - .34), .024, .075, M['wood'], up=(0, 1, 0), bevel=.005); box('hg', (w - .004, .085, .045), (x, Y(f + .012), zt - .020), M['pale'], bevel=.010, grain=False)
    c, r = k % 2, k // 2; plane('hn', .54, .54 * .15 / .62, (x, Y(f - .0052), zt - .135), M['stalls'], rot=(0, 0, 0 if s > 0 else 180), uv=(c / 2 + .003, 1 - (r + 1) / 4 + .004, (c + 1) / 2 - .003, 1 - r / 4 - .004)); box('ho', (.555, .006, .145), (x, Y(f - .0005), zt - .135), M['gold'], bevel=.001, grain=False)
    for z in (.20, zt - .25): box('hi', (.14, .007, .030), (x - w / 2 + .085, Y(f - .029), z), M['iron'], bevel=.001, grain=False)
