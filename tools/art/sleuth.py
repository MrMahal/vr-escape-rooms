"""Set pieces for the Victorian Detective: a bow window on a foggy street, a fireside, coats and hats, lanterns by the hundred, a slate roof and London laid out below it."""
import sys
from candy import *
from santa import _I, _finish, place, taper
from airship import opal, bracket, girder
import sleuthart; sleuthart.make()
W3 = 2.8; GY = -4.6      # how far down the street is from the study window


def turned(f, x, y, rot, z=0):
    """Build something as if it stood at the middle facing its usual way, then stand it where it belongs."""
    old_ = set(bpy.data.objects); r = f(); bpy.context.view_layer.update(); T = Matrix.Translation((x, y, z)) @ Matrix.Rotation(rad(rot), 4, 'Z')
    for o in set(bpy.data.objects) - old_:
        if o.parent is None: o.matrix_world = T @ o.matrix_world
    bpy.context.view_layer.update(); return r


def mats():
    M = dict(wood=tex('fine_grained_wood', 1.3, tint=(.37, .185, .098), key='sluwood', nor=.45), oak=tex('fine_grained_wood', 1.2, tint=(.40, .215, .110), key='sluoak', nor=.4), floor=tex('herringbone_parquet', 1.8, tint=(.52, .300, .165), key='slufloor', nor=.5), plank=tex('weathered_planks', 1.7, tint=(.47, .315, .195), key='sluplank', nor=.7), boards=tex('old_wooden_floor_02', 2.3, tint=(.46, .285, .165), key='sluboards', nor=.5), beam=tex('weathered_planks', 1.5, tint=(.33, .215, .130), key='slubeam', nor=.8),
        brick=tex('brick_wall_04', 1.3, tint=(.52, .335, .275), key='slubrick', nor=.9), slate=tex('castle_wall_slates', 1.5, tint=(.34, .385, .46), key='sluslate', nor=.9), lead=flat('slulead', (.155, .170, .195), .55, .25), stone=tex('stone_pathway_02', 1.6, tint=(.62, .60, .58), key='slustone', nor=.8), marble=tex('marble_01', 1.2, tint=(.115, .150, .135), key='slumarble', nor=.15), velvet=tex('velour_velvet', .7, tint=(.36, .050, .070), key='sluvelvet', nor=.6), blue=tex('velour_velvet', .7, tint=(.065, .130, .235), key='slubluevelvet', nor=.6),
        plaster=flat('sluplaster', (.74, .68, .56), .8), gold=flat('slubrass', (.86, .60, .24), .25, 1.0), iron=flat('sluiron', (.055, .053, .058), .45, .7), steel=flat('slusteel', (.55, .55, .57), .28, 1.0), char=flat('sluchar', (.028, .022, .020), .95), teal=flat('sluteal', (.032, .135, .110), .32), cream=flat('slucream', (.86, .78, .60), .5), red=flat('slured', (.44, .035, .045), .36), navy=flat('slunavy', (.030, .060, .130), .5), felt=flat('slufelt', (.050, .042, .046), .9), tweed=flat('slutweed', (.33, .205, .105), .9), brown=flat('slubrown', (.20, .105, .055), .8), grey=flat('slugrey', (.30, .30, .33), .85), pot=flat('slupot', (.46, .205, .110), .8), cork=tex('hessian_230', .35, tint=(.60, .40, .24), key='slucork'), thread=flat('sluthread', (.60, .030, .045), .7), rope=flat('slurope', (.62, .48, .30), .9), leaf=flat('sluleaf', (.075, .185, .065), .7), black=flat('slublack', (.016, .015, .018), .7), sootbrick=tex('brick_wall_04', 1.3, tint=(.33, .235, .215), key='slusoot', nor=.9),
        glow=flat('sluglow', (1, .84, .56), .5, 0, (1, .68, .34), 4.4), milk=flat('slumilk', (1, .90, .74), .4, 0, (1, .74, .42), 2.4), ember=flat('sluember', (1, .30, .06), .8, 0, (1, .22, .03), 7.0), dead=flat('sludead', (.20, .25, .32), .12, .1))
    for k, c, e, s in (('lr', (.9, .10, .06), (1, .035, .015), 1.25), ('la', (1, .55, .10), (1, .30, .02), 1.7), ('lg', (.16, .75, .26), (.03, .62, .10), .95), ('lb', (.12, .38, .95), (.03, .17, 1), 1.5), ('lp', (.55, .20, .90), (.34, .05, .90), 1.25), ('lw', (1, .86, .60), (1, .66, .32), 1.9)): M[k] = flat('slu' + k, c, .35, 0, e, s)
    for k, n, t in (('paper', 'paper.jpg', .52), ('paper2', 'paper2.jpg', .52), ('rug', 'rug.jpg', 0), ('map', 'map.jpg', 0), ('papers', 'papers.jpg', 0), ('signs', 'signs.jpg', 0)): M[k] = picture('slu' + k, f'{G}/slu_{n}', .85); M[k]['tile'] = t
    M['books'] = picture('slubooks', f'{G}/books.png', .62); M['tin'] = M['plaster']; M['brass'] = M['gold']; M['rose'] = M['red']; M['spar'] = M['oak']; M['crate'] = M['plank']; M['leather'] = M['brown']; M['cloth'] = M['cream']; M['sack'] = M['cork']; M['board'] = M['wood']; M['white'] = M['cream']; M['choc'] = M['wood']; M['frame'] = M['wood']; M['dark'] = M['black']; return M


def framed(axis, pos, a, z, w, h, mat, M, face, uv=(0, 0, 1, 1), edge='gold', wood='wood'):
    """A picture in a moulded frame, flat on a wall."""
    rot = {('y', -1): 0, ('x', 1): 90, ('y', 1): 180, ('x', -1): -90}[(axis, face)]; box('fw', SZ(axis, .030, w + .11, h + .11), AX(axis, pos, face, .0155, a, z), M[wood], bevel=.010, grain=False); box('fg', SZ(axis, .035, w + .030, h + .030), AX(axis, pos, face, .0180, a, z), M[edge], bevel=.005, grain=False); return plane('fp', w, h, AX(axis, pos, face, .0370, a, z), M[mat], rot=(0, 0, rot), uv=uv)


CELL = lambda k: ((k % 4) / 4 + .001, .5 - .5 * (k // 4) + .001, (k % 4) / 4 + .249, 1 - .5 * (k // 4) - .001)
def pinned(x, y, z, k, M, s=.34, tilt=0, lift=0):
    """One of the eight papers, pinned to a board on the north wall. Returns where its pin is."""
    w, h = s, s * 1.25; t = rad(tilt); o = plane('pp', w, h, (x, y - .0016 - lift, z), M['papers'], rot=(0, tilt, 0), uv=CELL(k)); px, pz = x + math.sin(t) * (h * .44), z + math.cos(t) * (h * .44); p = (px, y - .0016 - lift, pz); sphere('pn', .0095, (px, p[1] - .010, pz), M['gold'], seg=12); return (px, p[1] - .010, pz)


def thread(a, b, M, sag=.010): d = (Vector(b) - Vector(a)).length; tube('th', [tuple(Vector(a).lerp(Vector(b), t) - Vector((0, .003, sag * d * 4 * t * (1 - t)))) for t in np.linspace(0, 1, 7)], .0022, M['thread'], seg=1)


def street(M, at=(2.4, 0, 1.6), XF=11.6, a0=-76, a1=76, e0=-45, e1=56, n=76, m=46):
    """The foggy street, laid back on to the houses over the way and the road between, so that it has depth."""
    mat = picture('sluvista_street', f'{G}/slu_street.jpg', 1); A0, A1, E0, E1 = -78, 78, -46, 58; v, uv, f = [], [], []
    for j in range(m + 1):
        e = rad(e0 + (e1 - e0) * j / m)
        for i in range(n + 1):
            a = rad(a1 + (a0 - a1) * i / n); d = Vector((math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e))); k = min(46 / math.cos(e), XF / d.x)
            if d.z < -1e-4: k = min(k, (GY - .12 - 1.6) / d.z)
            v.append(tuple(Vector(at) + d * k)); uv.append(((A1 - math.degrees(a)) / (A1 - A0), (math.degrees(e) - E0) / (E1 - E0)))
    for j in range(m):
        for i in range(n): q = j * (n + 1) + i; f.append((q, q + 1, q + n + 2, q + n + 1))
    return backcloth('vista', v, f, uv, mat)


def lamppost(x, y, z, M, h=3.3, s=1.0, dead=True):
    """A gas lamp in the street, out."""
    lathe('pl', [(0, 0), (.17, 0), (.17, .05), (.12, .09), (.105, .40), (.13, .43), (.115, .48), (.060, .56), (.045, .62), (.040, h - .30), (.060, h - .27), (.060, h - .22), (.035, h - .18), (.030, h), (0, h)], (x, y, z), M['iron'], seg=18); cyl('pb', .014, .78, (x, y, z + h - .40), M['iron'], rot=(90, 0, 0), seg=10); [sphere('pk', .026, (x, y + q * .39, z + h - .40), M['iron'], seg=10) for q in (-1, 1)]; gaslamp(x, y, z + h, M, 'dead', 1.0)


def gaslamp(x, y, z, M, glass='dead', s=1.0, rot=0, name=None, kind='static', frame='iron'):
    """A four-sided street lantern, standing on z. About 60 cm tall at full size."""
    r0, r1, h = .105 * s, .185 * s, .38 * s; c, q = math.cos(rad(45 + rot)), math.sin(rad(45 + rot)); O = []; P = lambda r, zz: [(x + r * 1.414 * math.cos(rad(45 + rot + 90 * i)), y + r * 1.414 * math.sin(rad(45 + rot + 90 * i)), z + zz) for i in range(4)]
    a, b = P(r0, .03 * s), P(r1, .03 * s + h); O.append(mesh('gl', a + b, [(i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)], M[glass], kind)); [O.append(beam3('ge', p, t, .016 * s, .016 * s, M[frame], kind, bevel=0)) for p, t in zip(a, b)]; [O.append(beam3('ge', L[i], L[(i + 1) % 4], .018 * s, .018 * s, M[frame], kind, bevel=0)) for L in (a, b) for i in range(4)]
    O.append(box('gb', (.23 * s, .23 * s, .03 * s), (x, y, z + .015 * s), M[frame], kind, bevel=0, rot=(0, 0, rot), grain=False)); t = P(r1 * 1.16, .03 * s + h + .008 * s); u = P(r0 * .55, .03 * s + h + .135 * s); O.append(mesh('gr', t + u, [(i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)] + [(3, 2, 1, 0), (4, 5, 6, 7)], M[frame], kind)); O.append(lathe('gv', [(0, 0), (.050 * s, 0), (.050 * s, .045 * s), (.066 * s, .055 * s), (.034 * s, .085 * s), (.012 * s, .100 * s), (0, .104 * s)], (x, y, z + .03 * s + h + .135 * s), M[frame], kind, seg=12)); return join(name or 'gaslamp', O, kind) if name else O


_LAN = {}
def _lan(M, k):
    """One hand lantern, a metre of nothing round it, made once for each colour of glass and copied after that."""
    if k in _LAN: return _LAN[k]
    g = ('lr', 'la', 'lg', 'lb', 'lp', 'lw')[k]; n = 6; R = lambda r, zz: [(r * math.cos(rad(60 * i)), r * math.sin(rad(60 * i)), zz) for i in range(n)]; side = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]; top = tuple(range(n, 2 * n)); bot = tuple(range(n))[::-1]
    O = [mesh('lx', R(.058, .030) + R(.068, .165), side, M[g])]; m = M['gold']; O.append(mesh('ly', R(.064, 0) + R(.064, .032), side + [top, bot], m)); O.append(mesh('ly', R(.078, .163) + R(.030, .215), side + [top, bot], m)); O.append(mesh('ly', R(.022, .215) + R(.022, .240), side + [top], m))
    for i in range(0, n): a = rad(60 * i); O.append(beam3('lz', (.060 * math.cos(a), .060 * math.sin(a), .03), (.071 * math.cos(a), .071 * math.sin(a), .165), .007, .007, m, bevel=0))
    P = [(.030 * math.cos(t), 0, .262 + .030 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 9)[:-1]]; O.append(tube('lo', P, .0035, m, seg=1, cyclic=True)); o = join('lan', O, 'static', (0, 0, 0)); _LAN[k] = me = o.data.copy(); bpy.data.objects.remove(o); return me


def lantern(x, y, z, M, k=0, s=1.0, rot=0, hang=0, kind='static'):
    """A lamplighter's hand lantern with coloured glass: six sides, a brass cap and a ring. Only a couple of hundred triangles, because there are hundreds."""
    o = bpy.data.objects.new('lantern', _lan(M, k % 6).copy()); bpy.context.scene.collection.objects.link(o); o['kind'] = kind; o.location = (x, y, z); o.rotation_euler = (0, 0, rad(rot)); o.scale = (s, s, s); O = [o]
    if hang: O.append(cyl('lc', .0025, hang, (x, y, z + .290 * s + hang / 2), M['rope'], seg=5))
    return O


def armchair(x, y, rot, M, v='velvet', s=1.06):
    v = M[v]; O = [box('ab', (.66, .62, .16), (0, .02, .29), v, bevel=.030, grain=False), box('as', (.52, .56, .15), (0, -.045, .405), v, bevel=.050, grain=False), box('ak', (.60, .15, .72), (0, .285, .72), v, bevel=.060, rot=(-10, 0, 0), grain=False)]
    for q in (-1, 1): O += [box('aa', (.13, .60, .30), (q * .315, .0, .47), v, bevel=.045, grain=False), cyl('ar', .078, .60, (q * .325, -.002, .615), v, seg=20, rot=(90, 0, 0)), cyl('af', .062, .014, (q * .325, -.308, .615), M['gold'], seg=20, rot=(90, 0, 0)), box('aw', (.11, .17, .44), (q * .285, .235, .83), v, bevel=.045, rot=(-10, 0, 0), grain=False)] + [lathe('al', [(0, 0), (.020, 0), (.028, .03), (.020, .07), (.030, .12), (.030, .22), (0, .22)], (q * .27, p, 0), M['wood'], seg=14) for p in (-.24, .26)]
    for i in range(3):
        for j in range(2): O.append(sphere('ao', .012, (-.15 + i * .15, .205 + .034 * j, .74 + .19 * j), M['gold'], seg=8))
    return place('armchair', O, x, y, 0, rot, s)


def drape(y0, y1, x, z0, z1, seed, M, tie=True):
    """A long velvet curtain, gathered at the waist, beside a window in the east wall."""
    n = 64; v, f = [], []
    for j in range(13):
        t = j / 12; z = z0 + (z1 - z0) * t; pinch = 1 - .44 * math.exp(-((t - .40) / .19) ** 2); e = y0 if seed % 2 else y1
        for i in range(n + 1): u = i / n; yy = e + ((y0 + (y1 - y0) * u) - e) * pinch; v.append((x + .042 * math.sin(u * 38 + math.sin(u * 9) * 1.2) * (.7 + .3 * pinch), yy, z))
    for j in range(12):
        for i in range(n): a = j * (n + 1) + i; f.append((a, a + n + 1, a + n + 2, a + 1))
    me = bpy.data.meshes.new('drape'); me.from_pydata(v, [], f); o = obj('drape', me); _finish(o, M['velvet'], 'static', 0, 'box', 80)
    if tie: c = (y0 + (y1 - y0) * .28) if seed % 2 else (y1 - (y1 - y0) * .28); w = (y1 - y0) * .31; zz = z0 + (z1 - z0) * .40; tube('tie', [(x + .060 * math.cos(a), c + w * math.sin(a), zz + .03 * math.cos(a)) for a in np.linspace(0, 2 * math.pi, 17)[:-1]], .012, M['gold'], seg=2, cyclic=True)
    return o


def fireside(cx, by, M, half=.86, top=1.32, open_=(.43, .84), shelf=2.40):
    """A marble chimneypiece with a cast iron grate, on a chimney breast whose face is at y = by. Gives back the height of the shelf."""
    m, i, g = M['marble'], M['iron'], M['gold']; ow, oh = open_; Y = lambda d: by - d
    for s in (-1, 1):
        box('fl', (.25, .15, top - .22), (cx + s * (half - .125), Y(.075), (top - .22) / 2), m, bevel=.010, grain=False); box('fp', (.150, .020, top - .52), (cx + s * (half - .125), Y(.156), .56), m, bevel=.010, grain=False); box('fb', (.29, .185, .16), (cx + s * (half - .125), Y(.090), .08), m, bevel=.012, grain=False); lathe('fr', [(0, 0), (.055, 0), (.050, .010), (.030, .016), (.018, .026), (0, .028)], (cx + s * (half - .125), Y(.1505), top - .145), g, seg=24, rot=(90, 0, 0))
        box('ft', (half - .25 - ow, .020, oh + .10), (cx + s * (half - .25 + ow) / 2, Y(.011), (oh + .10) / 2), M['teal'], bevel=0, grain=False)
        for k in range(6): z = .075 + (oh + .05) / 6 * (k + .5) - .02; box('fz', (half - .25 - ow - .020, .012, (oh + .05) / 6 - .012), (cx + s * (half - .25 + ow) / 2, Y(.0245), z), M['teal'] if k % 2 else M['cream'], bevel=.005, grain=False)
    box('fh', (2 * half, .15, .22 - .05), (cx, Y(.075), top - .135), m, bevel=.008, grain=False); box('fH', (2 * half - .50, .025, oh * 0 + top - .22 - oh - .10 + .012), (cx, Y(.011), (top - .22 + oh + .10) / 2), m, bevel=0, grain=False); box('fs', (shelf - .10, .235, .035), (cx, Y(.1175), top - .0665), m, bevel=.010, grain=False); box('fS', (shelf, .290, .048), (cx, Y(.145), top - .024), m, bevel=.014, grain=False)
    # the iron part, with an arched mouth
    n = 20; A = [(.315 * math.cos(t), .46 + .24 * math.sin(t)) for t in np.linspace(0, math.pi, n)]; hole = [(.315, .10)] + A + [(-.315, .10)]; extrude('fi', [(ow, 0), (ow, oh + .10), (-ow, oh + .10), (-ow, 0)], .030, (cx, Y(.018), 0), i, rot=(90, 0, 0), holes=[hole], bevel=.003); N = len(hole); k_ = .003; W_ = [(a * (1 + k_ / .3), b + (k_ if b > .2 else 0)) for a, b in hole]; d1 = .33; v = [(cx + a, yy, b) for yy in (by - .004, by + d1) for a, b in W_]; mesh('fj', v, [(q, q + 1, q + 1 + N, q + N) for q in range(N - 1)], M['char'], smooth=40); mesh('fk', [(cx + a, by + d1, b) for a, b in W_], [tuple(range(N))[::-1]], M['char']); slab(cx - .322, cx + .322, by - .004, by + d1, .1001, M['char'])
    for (a0, b0), (a1, b1) in zip(A, A[1:]): beam3('fa', (cx + a0 * 1.06, Y(.038), .46 + (b0 - .46) * 1.08), (cx + a1 * 1.06, Y(.038), .46 + (b1 - .46) * 1.08), .022, .022, g, bevel=.003)
    q = random.Random(5)
    for a in np.linspace(-.25, .25, 9): cyl('fv', .0075, .17, (cx + a, Y(-.050), .205), i, seg=8)
    for z in (.135, .285): box('fw', (.56, .018, .018), (cx, Y(-.050), z), i, bevel=.003, grain=False)
    for s in (-1, 1): box('fx', (.022, .022, .24), (cx + s * .285, Y(-.050), .22), i, bevel=.003, grain=False); sphere('fy', .024, (cx + s * .285, Y(-.050), .360), g, seg=14); box('fq', (.018, .20, .018), (cx + s * .285, Y(-.15), .135), i, bevel=.003, grain=False)
    for _ in range(95): r = q.uniform(.020, .040); a, b = q.uniform(-.235, .235), q.uniform(.075, .245); h = .125 + q.random() * .15 * (1 - (abs(a) / .27) ** 2); sphere('fe', r, (cx + a, by + b, h), M['ember' if q.random() < .62 and h > .16 else 'char'], seg=7, scale=(1.2, 1, .8))
    box('fo', (2 * half + .30, .52, .040), (cx, Y(.26), .020), M['stone'], bevel=.008, grain=False); P = [(cx - half - .08, Y(.47)), (cx - half - .08, Y(.06)), (cx + half + .08, Y(.06)), (cx + half + .08, Y(.47))]
    for a, b in ((P[1], P[0]), (P[0], P[3]), (P[3], P[2])): beam3('fn', (*a, .062), (*b, .062), .035, .044, g, bevel=.006)
    empty('fire', (cx, by + .14, .245)); return top


def bowler(x, y, z, rot, M, mat='felt', s=1.0): return place('bowler', [lathe('bw', [(.120, .014), (.118, .050), (.105, .085), (.070, .112), (.030, .121), (0, .122)][::-1], (0, 0, 0), M[mat], seg=30, smooth=80), lathe('bx', [(.118, .012), (.150, .006), (.168, .014), (.172, .024), (.166, .022), (.148, .013), (.118, .018)], (0, 0, 0), M[mat], seg=30, smooth=80), lathe('by', [(.1195, .016), (.1210, .018), (.1205, .038), (.1185, .040)], (0, 0, 0), M['black'], seg=30)], x, y, z, rot, s)
def topper(x, y, z, rot, M, mat='felt', s=1.0, band='red'): o = place('topper', [lathe('tp', [(.092, .014), (.088, .060), (.092, .150), (.098, .178), (.094, .184), (0, .186)][::-1], (0, 0, 0), M[mat], seg=30, smooth=35), lathe('tq', [(.090, .012), (.130, .008), (.150, .016), (.156, .026), (.150, .023), (.128, .015), (.090, .020)], (0, 0, 0), M[mat], seg=30, smooth=80), lathe('tr', [(.0935, .018), (.0950, .020), (.0915, .052), (.0895, .054)], (0, 0, 0), M[band], seg=30)], x, y, z, rot, s); o.scale = (s * .92, s * 1.06, s); bpy.context.view_layer.update(); return o
def stalker(x, y, z, rot, M, s=1.0):
    """A tweed cap with a peak at each end and its ears tied up on top."""
    O = [lathe('sk', [(.100, .006), (.108, .020), (.104, .060), (.080, .095), (.040, .112), (0, .116)][::-1], (0, 0, 0), M['tweed'], seg=28, smooth=80)]
    for q in (-1, 1): O.append(extrude('sl', [(.075 * math.cos(t), .062 * math.sin(t)) for t in np.linspace(math.pi, 2 * math.pi, 15)], .007, (0, q * .088, .012), M['tweed'], rot=(0, 0, 0 if q < 0 else 180), bevel=.002)); O.append(box('sm', (.020, .100, .060), (q * .084, 0, .078), M['brown'], bevel=.008, rot=(0, q * -32, 0), grain=False))
    O.append(box('sn', (.060, .018, .014), (0, 0, .121), M['red'], bevel=.005, grain=False)); return place('stalker', O, x, y, z, rot, s)


def brolly(p, q, M, col='felt', hook=True):
    """A rolled umbrella from its tip p to its handle q."""
    p, q = Vector(p), Vector(q); d = (q - p).normalized(); L = (q - p).length; R = [(.004, 0), (.004, .07), (.020, .09), (.030, .30), (.033, .44), (.022, .62), (.010, .64)]; O = [lathe('br', [(0, 0)] + [(r, t * L) for r, t in R] + [(0, .64 * L)], (0, 0, 0), M[col], seg=12, smooth=60), cyl('bs', .0065, L * .36, (0, 0, L * .82), M['oak'], seg=10)]
    if hook: O.append(tube('bh', [(0, 0, L), (.004, 0, L + .03), (.032, 0, L + .055), (.062, 0, L + .035), (.064, 0, L + .005)], .0095, M['oak'], seg=3))
    o = join('brolly', O, 'static', (0, 0, 0)); o.matrix_world = Matrix.Translation(p) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4(); bpy.context.view_layer.update(); return o


def rack(y0, y1, x, M, face=1, deep=.30, H=2.20, rows=5, seed=1, back=True, kind='static', name=None, ends=(1, 1), z0=.0, per=None):
    """Shelves full of coloured lanterns, backed on to a wall across the room. Its front looks along face."""
    q = random.Random(seed); w = M['oak']; O = []; W_ = y1 - y0; c = (y0 + y1) / 2; X = lambda d: x + face * d; t = .026; A = O.append
    if back: A(box('rb', (.016, W_, H), (X(.008), c, z0 + H / 2), M['wood'], kind, bevel=0, grain=False))
    for s, on in zip((-1, 1), ends): A(box('re', (deep, t, H), (X(deep / 2), c + s * (W_ / 2 - t / 2), z0 + H / 2), w, kind, bevel=.003, grain=False)) if on else None
    step = (H - .03) / rows; inner = W_ - 2 * t
    for i in range(rows + 1): zz = z0 + (.07 if i == 0 else i * step); A(box('rs', (deep - .004, inner, t), (X(deep / 2), c, zz - (t / 2 if i else 0)), w, kind, bevel=.002, grain=False))
    A(box('rk', (.018, inner, .057), (X(deep - .020), c, z0 + .0285), w, kind, bevel=0, grain=False)); n = per or max(2, int(inner / .172))
    for i in range(rows):
        zz = z0 + (.07 + t / 2 if i == 0 else i * step) + .0006; room = (i + 1) * step - t - (zz - z0); s = min(1.12, (room - .012) / .292)
        for k in range(n):
            if q.random() < .05: continue
            a = y0 + t + inner * (k + .5) / n + q.uniform(-.006, .006); L = lantern(X(deep * .54 + q.uniform(-.02, .02)), a, zz, M, q.randrange(6), s * q.uniform(.90, 1.0), q.uniform(0, 60), kind=kind); O.extend(L)
    if name: o = join(name, O, kind, (X(deep / 2), c, 0)); o.visible_shadow = False; return o
    return O


def ladder(p, q, M, w=.40, n=11, mat='oak'):
    """A ladder from its foot to its top, leaning on something."""
    p, q = Vector(p), Vector(q); d = (q - p).normalized(); s = Vector((0, 0, 1)).cross(d); s = (Vector((1, 0, 0)) if s.length < .05 else s).normalized(); O = []
    for k in (-1, 1): O.append(beam3('ld', tuple(p + s * k * w / 2), tuple(q + s * k * w / 2 * .82), .042, .060, M[mat], up=tuple(s), bevel=.005))
    for i in range(n): t = (i + .6) / n; a = p.lerp(q, t); ww = w / 2 * (1 - .18 * t); u = s * ww; O.append(cyl('lr', .014, 2 * ww, tuple(a), M[mat], seg=10)); O[-1].rotation_mode = 'QUATERNION'; O[-1].rotation_quaternion = s.to_track_quat('Z', 'Y'); bpy.context.view_layer.update()
    return O


def pole(p, q, M):
    """A lamplighter's pole with a brass hook and a wick on the end."""
    p, q = Vector(p), Vector(q); d = (q - p).normalized(); L = (q - p).length; O = [cyl('po', .0135, L, (0, 0, L / 2), M['oak'], seg=10), cyl('pf', .018, .11, (0, 0, L - .02), M['gold'], seg=12), tube('ph', [(0, 0, L + .03), (.020, 0, L + .075), (.055, 0, L + .070), (.062, 0, L + .035)], .0065, M['gold'], seg=3), cyl('pw', .007, .08, (0, 0, L + .07), M['cream'], seg=8), sphere('pe', .016, (0, 0, L + .115), M['glow'], seg=8, scale=(1, 1, 1.4))]
    o = join('pole', O, 'static', (0, 0, 0)); o.matrix_world = Matrix.Translation(p) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4(); bpy.context.view_layer.update(); return o


def oilcan(x, y, z, M, rot=0, s=1.0, c='teal'):
    """A can with a long thin spout."""
    return place('oilcan', [lathe('ou', [(0, 0), (.075, 0), (.078, .006), (.078, .110), (.060, .150), (.022, .172), (.022, .195), (.030, .198), (.030, .212), (0, .214)], (0, 0, 0), M[c], seg=20), tube('ov', [(.060, 0, .050), (.130, 0, .090), (.185, 0, .200), (.215, 0, .225)], .0085, M['gold'], seg=4), tube('ow', [(-.045, 0, .165), (-.105, 0, .165), (-.125, 0, .110), (-.078, 0, .050)], .0070, M['gold'], seg=4), lathe('ox', [(0, 0), (.0795, 0), (.0795, .012), (0, .012)], (0, 0, .050), M['gold'], seg=20)], x, y, z, rot, s)


def roundel(x, y, z, r, M, face, glass='lb'):
    """A round attic window with leaded panes, in a wall across the room."""
    X = lambda d: x + face * d; n = 32; lathe('rw', [(r - .012, 0), (r + .085, 0), (r + .085, .030), (r + .060, .048), (r + .012, .048), (r - .012, .024), (r - .012, 0)], (x, y, z), M['wood'], seg=40, rot=(0, 90 * face, 0)); mesh('rg', [(X(.006), y + r * math.cos(2 * math.pi * i / n), z + r * math.sin(2 * math.pi * i / n)) for i in range(n)], [tuple(range(n)) if face > 0 else tuple(range(n))[::-1]], M[glass])
    for a in (-.34, 0, .34): h = math.sqrt(1 - (a * 1.0 / .99) ** 2) * r; box('rv', (.016, .022, 2 * h), (X(.015), y + a * r * 1.0, z), M['wood'], bevel=.002, grain=False); box('rh', (.015, 2 * h, .022), (X(.0152), y, z + a * r), M['wood'], bevel=.002, grain=False)


# ---------------------------------------------------------------- London, seen from the roof
SKY_AT = (-15.35, 0, 1.6); SA = (84, 366, -42, 58)
def _cut(src, p, a0, a1, e0, e1, px):
    """One piece of a big wrapped-round picture, cut out at the size it'll be used."""
    if os.path.exists(p) and os.path.getmtime(p) > os.path.getmtime(src): return p
    _I.MAX_IMAGE_PIXELS = None; im = _I.open(src).convert('RGB'); w, h = im.size; A0, A1, E0, E1 = SA; b = [(A1 - a1) / (A1 - A0) * w, (E1 - e1) / (E1 - E0) * h, (A1 - a0) / (A1 - A0) * w, (E1 - e0) / (E1 - E0) * h]; k = px / (b[2] - b[0]); im.resize((px, max(4, round((b[3] - b[1]) * k / 4) * 4)), _I.LANCZOS, box=b).save(p, quality=94); return p


def dim(p):
    """The same picture stored brighter, so that packing doesn't turn a dark sky into steps. theme.js turns it back down because the paint's name ends in _dim."""
    q = p.replace('.jpg', '_dim.jpg')
    if not os.path.exists(q) or os.path.getmtime(q) < os.path.getmtime(p): a = np.asarray(_I.open(p).convert('RGB'), 'f4') / 255; a = np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4) ** (1 / 1.7); a = np.where(a <= .0031308, a * 12.92, 1.055 * a ** (1 / 2.4) - .055); _I.fromarray((a * 255 + np.random.default_rng(1).uniform(-.5, 1.5, a.shape[:2])[..., None]).clip(0, 255).astype('u1')).save(q, quality=96)
    return q


def shell(name, pic, a0, a1, e0, e1, r, n=40, m=24, kind='dyn', at=SKY_AT, key=None):
    """A piece of a ball round the roof, with that piece of picture on its inside."""
    mat = picture(key or ('slu' + name), pic, 1); v, uv, f = [], [], []
    for j in range(m + 1):
        e = rad(e0 + (e1 - e0) * j / m)
        for i in range(n + 1): a = rad(a1 + (a0 - a1) * i / n); v.append((at[0] + r * math.cos(e) * math.cos(a), at[1] + r * math.cos(e) * math.sin(a), at[2] + r * math.sin(e))); uv.append((i / n, j / m))
    for j in range(m):
        for i in range(n): q = j * (n + 1) + i; f.append((q, q + 1, q + n + 2, q + n + 1))
    o = backcloth(name, v, f, uv, mat); o['a0'], o['a1'], o['e0'], o['e1'] = float(a0), float(a1), float(e0), float(e1); o.hide_render = name[:4] == 'lit_' and 'look' in sys.argv[0]; return o


def _east(src, p, e0, e1, w):
    """The piece behind the house, which nobody painted: each end of the big picture folded back on itself, and the two joined where the chimneys hide it."""
    if os.path.exists(p) and os.path.getmtime(p) > os.path.getmtime(src): return p
    _I.MAX_IMAGE_PIXELS = None; A0, A1, E0, E1 = SA; f = _I.open(src).convert('RGB'); k = w / 78 * (A1 - A0) / f.size[0]; f = f.resize((round(f.size[0] * k), round(f.size[1] * k)), _I.LANCZOS) if k < 1 else f; im = np.asarray(f, 'f4'); H_, W_, _ = im.shape; h = round(w / 78 * (e1 - e0) / 4) * 4; e = np.linspace(e1, e0, h); a = np.linspace(84, 6, w); row = np.clip((E1 - e) / (E1 - E0) * (H_ - 1), 0, H_ - 1).astype(int); col = lambda az: np.clip((A1 - az) / (A1 - A0) * (W_ - 1), 0, W_ - 1).astype(int); L = im[row][:, col(168 - a)]; Rr = im[row][:, col(372 - a)]; s_ = lambda q: (lambda c: c * c * (3 - 2 * c))(np.clip(q, 0, 1)); up = s_((e - 7) / 9)[:, None]; k = (s_((a - 9) / 7)[None, :] * (1 - up) + s_((a - 42) / 28)[None, :] * up)[:, :, None];      # high up, the join is wide and well clear of the moon, or there would be two of them
    _I.fromarray((L * k + Rr * (1 - k)).astype('u1')).save(p, quality=94); return p


def topsky(east):
    """The top of the sky, which fades to plain night."""
    src = f'{G}/slu_sky.jpg'; t = f'{G}/slu_vista_top.jpg'; A0, A1, E0, E1 = SA
    if os.path.exists(t) and os.path.getmtime(t) > os.path.getmtime(src): return t
    n = 1024; y, x = np.mgrid[0:n, 0:n]; x = (x + .5) / n * 2 - 1; y = 1 - (y + .5) / n * 2; r = np.hypot(x, y); az = np.degrees(np.arctan2(y, x)) % 360; az = np.where(az < 6, az + 360, az); top = np.asarray(_I.open(src).convert('RGB').resize((1410, 500), _I.LANCZOS), 'f4'); rim = top[1:4].mean(0); from_ = lambda az: rim[np.clip((A1 - az) / (A1 - A0) * 1409, 0, 1409).astype(int)]; east = np.asarray(_I.open(east).convert('RGB').resize((1024, 1312)), 'f4')[1:4].mean(0); c = np.where((az >= 84)[..., None], from_(az), east[np.clip((84 - az) / 78 * 1023, 0, 1023).astype(int)]); from PIL import ImageFilter as IF
    c = np.asarray(_I.fromarray(c.clip(0, 255).astype('u1')).filter(IF.GaussianBlur(5)), 'f4'); mean = np.median(rim, 0) * .86; k = np.clip(1 - r, 0, 1)[..., None] ** .7; c = c * (1 - k) + mean * k; q = np.random.default_rng(4); s = np.zeros((n, n), 'f4'); m = 620; sy, sx, sv = q.integers(1, n - 1, m), q.integers(1, n - 1, m), q.random(m) ** 2.5 * 200 + 16
    for dy, dx, w in ((0, 0, 1), (0, 1, .45), (0, -1, .45), (1, 0, .45), (-1, 0, .45), (1, 1, .15), (-1, 1, .15), (1, -1, .15), (-1, -1, .15)): np.add.at(s, (sy + dy, sx + dx), sv * w)
    _I.fromarray((c + s[..., None] * (.9, .95, 1)).clip(0, 255).astype('u1')).save(t, quality=94); return t


def london(r=66.0):
    """The whole view: the sky and the dark city in four pieces, its lamps in two more just inside them, and the top of the sky."""
    src = f'{G}/slu_sky.jpg'; cuts = [84, 155, 226, 297, 366]
    for i, (a, b) in enumerate(zip(cuts, cuts[1:])): shell(f'sky_{i}', dim(_cut(src, f'{G}/slu_vista_{i}.jpg', a, b, -42, 58, 2048)), a, b, -42, 58, r, 24, 30, key=f'slusky_{i}_dim')
    for i, (a, b) in enumerate(((84, 225), (225, 366))): shell(f'lit_{i}', _cut(f'{G}/slu_lit.jpg', f'{G}/slu_vista_lit{i}.jpg', a, b, -42, 22, 2048), a, b, -42, 22, r * .985, 44, 20)
    e = _east(src, f'{G}/slu_vista_east.jpg', -42, 58, 1536); shell('sky_e', dim(e), 6, 84, -42, 58, r, 24, 30, key='slusky_e_dim'); shell('lit_2', _east(f'{G}/slu_lit.jpg', f'{G}/slu_vista_lit2.jpg', -42, 22, 1024), 6, 84, -42, 22, r * .985, 24, 20); t = topsky(e); n, m, R = 48, 8, r * 1.008; v, uv, f = [(SKY_AT[0], SKY_AT[1], SKY_AT[2] + R)], [(.5, .5)], []
    for j in range(1, m + 1):
        el = rad(90 - 33.4 * j / m)
        for i in range(n): a = 2 * math.pi * i / n; v.append((SKY_AT[0] + R * math.cos(el) * math.cos(a), SKY_AT[1] + R * math.cos(el) * math.sin(a), SKY_AT[2] + R * math.sin(el))); uv.append((.5 + .498 * j / m * math.cos(a), .5 + .498 * j / m * math.sin(a)))
    for i in range(n): f.append((0, 1 + (i + 1) % n, 1 + i))
    for j in range(m - 1):
        for i in range(n): a, b = 1 + j * n + i, 1 + j * n + (i + 1) % n; f.append((a, b, b + n, a + n))
    backcloth('sky_top', v, f, uv, picture('sluvtop_dim', dim(t), 1))


def stack(x, y, z, w, d, h, M, pots=3, along='x', smoke=False):
    """A brick chimney stack with a corbelled top and a row of clay pots."""
    b = M['sootbrick']; box('cs', (w, d, h), (x, y, z + h / 2), b, bevel=.006, grain=False)
    for k, (o, t) in enumerate(((.045, .07), (.085, .07), (.040, .09))): box('ck', (w + 2 * o, d + 2 * o, t), (x, y, z + h + sum(q[1] for q in ((.045, .07), (.085, .07), (.040, .09))[:k]) + t / 2), b if k < 2 else M['stone'], bevel=.005, grain=False)
    top = z + h + .23; L = (w if along == 'x' else d) - .10
    for i in range(pots): a = (i + .5) / pots * L - L / 2; hh = .44 + .10 * ((i * 7) % 3); lathe('cp', [(0, .02), (.105, .02), (.115, 0), (.125, 0), (.125, .07), (.105, .10), (.088, hh - .09), (.110, hh - .06), (.112, hh), (.080, hh), (.072, hh - .16), (0, hh - .16)], (x + (a if along == 'x' else 0), y + (a if along == 'y' else 0), top), M['pot'], seg=18)
    return top


def telescope(x, y, rot, tilt, M):
    """A long brass telescope on a wooden tripod."""
    O = []; A = O.append; z = 1.22; c, s = math.cos(rad(tilt)), math.sin(rad(tilt)); P = lambda u, v=0: (0, -u * c - v * s, z + .09 + u * s * 1 - v * c * 0 + v * c)
    for a, b, r in ((-.52, -.44, .022), (-.44, -.16, .027), (-.16, .18, .034), (.18, .62, .042)): A(beam_cyl('tc', P(a), P(b), r, M['gold'] if r != .034 else M['wood']))
    for a, r in ((-.52, .030), (-.44, .033), (-.16, .040), (.18, .048), (.60, .052)): A(beam_cyl('tr', P(a - .012), P(a + .012), r, M['gold']))
    A(beam_cyl('tg', P(.6185), P(.6225), .037, M['dead'])); A(box('ty', (.06, .09, .10), (0, 0, z), M['gold'], bevel=.008, grain=False)); A(cyl('tx', .030, .05, (0, 0, z - .06), M['gold'], seg=16)); A(cyl('tx', .070, .030, (0, 0, z - .095), M['wood'], seg=18))
    for i in range(3): a = rad(90 + 120 * i); A(beam3('tl', (.045 * math.cos(a), .045 * math.sin(a), z - .10), (.40 * math.cos(a), .40 * math.sin(a), 0), .034, .034, M['wood'], bevel=.004)); A(beam3('ts', (.028 * math.cos(a), .028 * math.sin(a), .62), (.215 * math.cos(a), .215 * math.sin(a), .62), .012, .018, M['gold'], bevel=0))
    return place('scope', O, x, y, 0, rot)


def beam_cyl(name, a, b, r, mat, seg=22):
    a, b = Vector(a), Vector(b); d = b - a; o = cyl(name, r, d.length, tuple((a + b) / 2), mat, seg=seg); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = d.to_track_quat('Z', 'Y'); bpy.context.view_layer.update(); o.rotation_mode = 'XYZ'; return o
