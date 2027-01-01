"""Set pieces for the Viking Ice Hall: a raftered hall with carved posts and a long fire, walls of blue ice, and a longship."""
from airship import *; from airship import _finish; from lib import box_uv
import vikart, re; vikart.make(); from PIL import Image as _I
from ship import cask, sack, coil, tube
W3 = 3.0; EAVE, RIDGE = 2.62, 4.40; SKY = (78, 282, -36, 62); SEA = -1.0
OUT = eval(re.search(r'DRAGON = (\[\[.*?\]\])', open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../src/rooms/viking/logic.js')).read()).group(1))


def backcloth(name, v, f, uv, mat):
    me = bpy.data.meshes.new(name); me.from_pydata(v, [], f); l = me.uv_layers.new(name='UV0')
    for i, q in enumerate(me.loops): l.data[i].uv = uv[q.vertex_index]
    o = obj(name, me); me.materials.append(mat); o['kind'] = 'dyn'; o['unlit'] = 1; o['nobake'] = 1; o.visible_shadow = o.visible_diffuse = o.visible_glossy = False; return o


def heavens(name, a0, a1, e0, e1, r=60.0, at=(-19.5, 0, 1.6), px=4096, n=48, m=18):
    """A piece of the fjord under the northern lights, from a0 to a1 degrees round from +x. Cut from the big picture so it stays sharp."""
    src = f'{G}/vik_sky.jpg'; p = f'{G}/vik_vista_{name}.jpg'; _I.MAX_IMAGE_PIXELS = None; A0, A1, E0, E1 = SKY
    if not os.path.exists(p) or os.path.getmtime(p) < os.path.getmtime(src): im = _I.open(src); w, h = im.size; k = lambda a: round((A1 - a) / (A1 - A0) * w); q = im.crop((k(a1), round((E1 - e1) / (E1 - E0) * h), k(a0), round((E1 - e0) / (E1 - E0) * h))).convert('RGB'); q.resize((px, round(px * q.height / q.width / 4) * 4), _I.LANCZOS).save(p, quality=94)
    mat = picture('vikvista_' + name, p, 1); v = []; f = []; uv = []
    for j in range(m + 1):
        e = rad(e0 + (e1 - e0) * j / m)
        for i in range(n + 1): a = rad(a1 + (a0 - a1) * i / n); v.append((at[0] + r * math.cos(e) * math.cos(a), at[1] + r * math.cos(e) * math.sin(a), at[2] + r * math.sin(e))); uv.append((i / n, j / m))
    for j in range(m):
        for i in range(n): k = j * (n + 1) + i; f.append((k, k + 1, k + n + 2, k + n + 1))
    return backcloth('sky_' + name, v, f, uv, mat)


def mats():
    M = dict(wood=tex('fine_grained_wood', 1.3, tint=(.34, .212, .128), key='vikwood', nor=.55), pale=tex('fine_grained_wood', 1.2, tint=(.60, .425, .260), key='vikpale', nor=.5), stave=tex('weathered_planks', 1.9, tint=(.54, .385, .252), key='vikstave', nor=.8), roof=tex('weathered_planks', 2.0, tint=(.40, .275, .178), key='vikroof', nor=.7), floor=tex('old_wooden_floor_02', 2.2, tint=(.49, .348, .232), key='vikfloor', nor=.7), hull=tex('fine_grained_wood', 1.6, tint=(.46, .295, .172), key='vikhull', nor=.6), stone=tex('stone_wall_04', 1.5, tint=(.50, .475, .44), key='vikstone', nor=.9), rock=tex('rock_wall_10', 1.1, tint=(.47, .455, .44), key='vikrock', nor=.8), bark=tex('bark_willow', .6, tint=(.40, .29, .20), key='vikbark'), leather=tex('brown_leather', .7, tint=(.42, .215, .105), key='vikleather'), wool=tex('wool_boucle', .6, tint=(.50, .060, .038), key='vikwool'), blue=tex('wool_boucle', .6, tint=(.060, .165, .290), key='vikblue'), linen=tex('rough_linen', .6, tint=(.80, .72, .57), key='viklinen'), slab=tex('white_plaster_02', .9, tint=(.40, .41, .42), key='vikslab', nor=1.6), snow=tex('white_plaster_02', 1.7, tint=(.84, .90, .97), key='viksnow', nor=.5), rope=tex('rough_linen', .12, tint=(.62, .48, .28), key='vikrope'),
        gold=flat('vikgold', (.93, .63, .22), .28, 1.0), iron=flat('vikiron', (.085, .082, .080), .46, .85), steel=flat('viksteel', (.58, .58, .58), .30, 1.0), red=flat('vikred', (.42, .040, .022), .5), teal=flat('vikteal', (.060, .270, .245), .45), cream=flat('vikcream', (.80, .70, .50), .6), black=flat('vikblack', (.030, .024, .020), .5), horn=flat('vikhorn', (.66, .50, .30), .34), ash=flat('vikash', (.075, .066, .060), .98), ember=flat('vikember', (1, .30, .06), .8, 0, (1, .22, .03), 7.0), char=flat('vikchar', (.040, .032, .028), .9), wax=flat('vikwax', (.88, .80, .62), .5), clay=flat('vikclay', (.50, .315, .20), .85), bread=flat('vikbread', (.62, .365, .145), .8), icy=flat('vikicy', (.62, .86, .95), .10), crystal=flat('vikcrystal', (.34, .78, .90), .08, 0, (.10, .55, .70), .30), glow=flat('vikglow', (1, .78, .45), .6, 0, (1, .62, .25), 6.0))
    for k, n, t, r_ in (('ice', 'ice', 2.4, .16), ('fur', 'fur', .9, .98)): M[k] = picture('vik' + k, f'{G}/vik_{n}.jpg', r_); M[k]['tile'] = t
    for k in ('knot', 'tree', 'ships', 'feast', 'sail', 'shields'): M[k] = picture('vik' + k, f'{G}/vik_{k}.jpg', .62 if k in ('knot', 'tree', 'shields') else .95)
    M['brass'] = M['gold']; M['spar'] = M['pale']; M['sack'] = tex('hessian_230', .5, tint=(.62, .50, .33), key='viksack'); return M


def frieze(axis, pos, a0, a1, z, h, M, face, d=.045, gaps=()):
    """A carved and painted plait along a board."""
    for s0, s1 in runs(a0, a1, gaps):
        L = s1 - s0; c = (s0 + s1) / 2; box('fz', SZ(axis, d - .002, L, h + .05), AX(axis, pos, face, (d - .002) / 2, c, z), M['wood'], bevel=.006, grain=False); k = L / (h * 4); rot = {('y', -1): 0, ('x', 1): 90, ('y', 1): 180, ('x', -1): -90}[(axis, face)]; plane('fzp', L - .004, h, AX(axis, pos, face, d, c, z), M['knot'], rot=(0, 0, rot), uv=(0, 0, k, 1))


def staves(axis, pos, a0, a1, H, M, face, gaps=(), posts=(), top=.24, sill=.20):
    """A wall of upright boards between a heavy sill and a carved plait. Gaps are (from, to, height)."""
    wall(axis, pos, a0, a1, 0, H, M['stave'], [(g0, g1, 0, h) for g0, g1, h in gaps], face=face); G_ = [g[:2] for g in gaps]
    for s0, s1 in runs(a0, a1, G_): box('sl', SZ(axis, .085, s1 - s0, sill), AX(axis, pos, face, .0425, (s0 + s1) / 2, sill / 2), M['wood'], bevel=.012)
    frieze(axis, pos, a0, a1, H - top / 2 - .035, top, M, face, gaps=[g[:2] for g in gaps if g[2] > H - top - .1]); i = 0; a = a0 + .30
    while a < a1 - .05:        # a thin batten over each join
        if all(abs(a - p) > .13 for p in posts) and not any(g0 - .06 < a < g1 + .06 for g0, g1, h in gaps): box('bt', SZ(axis, .016, .035, H - sill - top - .07), AX(axis, pos, face, .008, a, sill + (H - sill - top - .07) / 2), M['stave'], bevel=.003, grain=False)
        a += .30


def gable(x, M, face, W=W3, z0=EAVE, z1=RIDGE, mat='stave'):
    """The three-cornered top of an end wall, in upright boards."""
    mesh('gab', [(x, -W, z0), (x, W, z0), (x, 0, z1)], [(0, 1, 2) if face > 0 else (2, 1, 0)], M[mat]); n = 19
    for i in range(1, n): y = -W + 2 * W * i / n; h = (z1 - z0) * (1 - abs(y) / W) - .06; box('gbt', (.016, .035, h), (x + face * .008, y, z0 + h / 2), M[mat], bevel=.003, grain=False) if h > .1 else None


def rafters(x0, x1, M, W=W3, z0=EAVE, z1=RIDGE, n=6, ties=(), hole=None):
    """A steep boarded roof on rafters. `hole` is (x0, x1, half width): a gap at the ridge that lets the smoke out and the stars in."""
    s = (z1 - z0) / W; Z = lambda y: z1 - abs(y) * s
    for q in (-1, 1):
        def sheet(a, b, y0, y1): v = [(a, q * y0, Z(y0)), (b, q * y0, Z(y0)), (b, q * y1, Z(y1)), (a, q * y1, Z(y1))]; mesh('rf', v, [(3, 2, 1, 0) if q > 0 else (0, 1, 2, 3)], M['roof'])  # facing down into the room, or it's lit by the sky and looks black from inside
        if hole: h0, h1, hw = hole; sheet(x0, h0, 0, W); sheet(h1, x1, 0, W); sheet(h0, h1, hw, W)
        else: sheet(x0, x1, 0, W)
        for i in range(n + 1): x = x0 + .09 + (x1 - x0 - .18) * i / n; beam3('raf', (x, q * W, Z(W) - .065), (x, 0, Z(0) - .065), .085, .125, M['wood'], up=(1, 0, 0), bevel=.008)
        for t in (.36, .70): y = W * (1 - t); beam3('pur', (x0, q * y, Z(y) - .030), (x1, q * y, Z(y) - .030), .10, .07, M['wood'], up=(0, q * s, 1), bevel=.008)
    if hole:
        h0, h1, hw = hole; [box('hk', (.07, 2 * hw + .10, .17), (x, 0, Z(hw) + .02), M['wood'], bevel=.008) for x in (h0, h1)]; [box('hl', (h1 - h0, .06, .17), ((h0 + h1) / 2, q * hw, Z(hw) + .02), M['wood'], bevel=.008) for q in (-1, 1)]; beam3('rdg', (x0, 0, z1 - .15), (h0, 0, z1 - .15), .13, .13, M['wood'], up=(0, 0, 1)); beam3('rdg', (h1, 0, z1 - .15), (x1, 0, z1 - .15), .13, .13, M['wood'], up=(0, 0, 1))
    else: beam3('rdg', (x0, 0, z1 - .15), (x1, 0, z1 - .15), .13, .13, M['wood'], up=(0, 0, 1))
    for x in ties:
        box('tie', (.17, 2 * W, .22), (x, 0, z0 + .12), M['wood'], bevel=.014)
        if hole and hole[0] < x < hole[1]: continue
        cyl('kp', .060, z1 - z0 - .36, (x, 0, z0 + .23 + (z1 - z0 - .36) / 2), M['wood'], seg=12); [beam3('kb', (x, q * .85, z0 + .22), (x, q * .05, z0 + .95), .075, .10, M['wood'], up=(1, 0, 0)) for q in (-1, 1)]


def beast(name, x, y, z, rot, s, M, kind='static', col='red', edge='gold', t=.17, neck=True):
    """A dragon's head carved in the round, looking along +x before it's turned. z is the bottom of its neck and s is how tall it is."""
    k = s / 1.15; r_ = t * .36; P = [((a - .36) * k, (1.15 - b) * k) for a, b in OUT]; cu = bpy.data.curves.new('bst', 'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'; cu.extrude = t * s / 2 - r_ * s; cu.bevel_depth = r_ * s * .9; cu.bevel_resolution = 4; cu.offset = -r_ * s * .55; sp = cu.splines.new('POLY'); sp.points.add(len(P) - 1); sp.use_cyclic_u = True
    for p, q in zip(sp.points, P): p.co = (*q, 0, 1)
    o = obj('bst_c', cu); bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); b = obj('bst', me); b.rotation_euler = (rad(90), 0, 0); O = [_finish(b, M[col], kind, 0, 'box', 50)]; U = lambda a, b_, d: ((a - .36) * k, -d, (1.15 - b_) * k); h = t * s / 2
    for q in (-1, 1):
        O.append(sphere('eye', .034 * s, U(.655, .300, q * h * .80), M['cream'], kind, seg=14, scale=(1.15, .7, 1))); O.append(sphere('pup', .017 * s, U(.668, .302, q * (h * .80 + .019 * s)), M['black'], kind, seg=10)); O.append(tube('brw', [U(.59, .285, q * h * .9), U(.64, .245, q * h * 1.0), (U(.73, .265, q * h * .95))], .014 * s, M[edge], kind, seg=2)); O.append(sphere('nos', .016 * s, U(.935, .315, q * h * .62), M['black'], kind, seg=10))
        O.append(tube('spi', [U(.395 + .105 * (1 - u) * math.cos(a), .43 + .105 * (1 - u) * math.sin(a), q * h * .98) for u, a in [(i / 22, i / 22 * 10.5 + .6) for i in range(21)]], .012 * s, M[edge], kind, seg=2))
        for i, (a, c) in enumerate(((.70, .425), (.77, .415), (.84, .412), (.90, .408))): O.append(cyl('tth', .011 * s, .046 * s, U(a, c + .012, q * h * .55), M['cream'], kind, seg=6, rot=(180, 0, 0), r2=.001))
        for j, v in enumerate((.74, .84, .94, 1.04)): O.append(tube('nck', [U(.225 + .10 * (v - .7), v, q * h * .99), U(.36, v + .035, q * h * 1.03), U(.50 + .09 * (v - .7), v, q * h * .99)], .010 * s, M[edge], kind, seg=2))
    o = join(name, O, kind, (0, 0, 0)); o.location = (x, y, z); o.rotation_euler = (0, 0, rad(rot)); bpy.context.view_layer.update(); return o


def pillar(x, y, H, M, r=.105, look=0, head=True):
    """A turned and carved post with a rope twist cut round it, and a dragon looking out at the top."""
    lathe('pl', [(0, 0), (r * 1.45, 0), (r * 1.45, .16), (r * 1.15, .22), (r, .30), (r, H - .34), (r * 1.25, H - .26), (r * 1.25, H - .16), (r * 1.05, H - .10), (r * 1.05, H), (0, H)], (x, y, 0), M['wood'], seg=24, smooth=50)
    for k, c in ((0, 'gold'), (math.pi, 'red')): tube('tw', [(x + (r + .001) * math.cos(a + k), y + (r + .001) * math.sin(a + k), .36 + (H - .78) * i / 60) for i, a in [(i, i / 60 * 2 * math.pi * 4.2) for i in range(61)]], .017, M[c], seg=1)
    for z in (.33, H - .36): lathe('pr', [(r, -.018), (r + .016, -.010), (r + .016, .010), (r, .018)], (x, y, z), M['gold'], seg=24)
    if head: beast('bh', x + .10 * math.cos(rad(look)), y + .10 * math.sin(rad(look)), H - .50, look, .46, M)


def roundel(name, i, at, rot, r, M, kind='static', bulge=.045, back=True):
    """A round shield. `i` picks which one out of the picture. It faces -y before it's turned."""
    n, m = 36, 5; u0, v0 = (i % 4) / 4, 1 - (i // 4 + 1) / 2; v = [(0, -bulge, 0)]; uv = [(u0 + .125, v0 + .25)]; f = []
    for j in range(1, m + 1):
        t = j / m
        for k in range(n): a = 2 * math.pi * k / n; v.append((r * t * math.cos(a), -bulge * (1 - t * t), r * t * math.sin(a))); uv.append((u0 + .125 + .1245 * t * math.cos(a), v0 + .25 + .249 * t * math.sin(a)))
    for k in range(n): f.append((0, 1 + k, 1 + (k + 1) % n))
    for j in range(m - 1):
        for k in range(n): a, b = 1 + j * n + k, 1 + j * n + (k + 1) % n; f.append((a, a + n, b + n, b))
    me = bpy.data.meshes.new('shd'); me.from_pydata(v, [], f); l = me.uv_layers.new(name='UV0')
    for q, lp in enumerate(me.loops): l.data[q].uv = uv[lp.vertex_index]
    O = [_finish(obj('shd', me), M['shields'], kind, 0, None, 60), lathe('shr', [(r - .012, -.012), (r + .008, -.012), (r + .008, .010), (r - .012, .010)], (0, 0, 0), M['leather'], kind, seg=n, rot=(90, 0, 0)), lathe('shb', [(0, .075), (r * .12, .066), (r * .20, .035), (r * .205, .006), (r * .29, .004), (r * .29, -.004)], (0, -bulge * .93, 0), M['steel'], kind, seg=24, rot=(90, 0, 0), smooth=40)]
    if back: O.append(cyl('shk', r - .006, .010, (0, .010, 0), M['stave'], kind, seg=n, rot=(90, 0, 0)))
    for k in range(4): a = math.pi / 4 + k * math.pi / 2; O.append(sphere('shn', .009, (r * .25 * math.cos(a), -bulge * .93 - .004, r * .25 * math.sin(a)), M['gold'], kind, seg=8))
    o = join(name, O, kind, (0, 0, 0)); o.location = at; o.rotation_euler = [rad(q) for q in rot]; bpy.context.view_layer.update(); return o


def hang(pic, axis, pos, a, z, w, h, M, face, uv=(0, 0, 1, 1)):
    """A needlework hanging on a wooden rod, with a little wave in it. z is its middle."""
    n = max(8, int(w * 14)); rot = {('y', -1): 0, ('x', 1): 90, ('y', 1): 180, ('x', -1): -90}[(axis, face)]; v = []; f = []; U = []
    for j in range(5):
        t = j / 4
        for i in range(n + 1): u = i / n; d = .038 + .012 * math.sin(u * w * 9.5 + .6) * (1 - .55 * t) + .004 * math.sin(u * w * 23); v.append(((u - .5) * w, -d, (t - .5) * h)); U.append((uv[0] + (uv[2] - uv[0]) * u, uv[1] + (uv[3] - uv[1]) * t))
    for j in range(4):
        for i in range(n): k = j * (n + 1) + i; f.append((k, k + 1, k + n + 2, k + n + 1))
    me = bpy.data.meshes.new('hng'); me.from_pydata(v, [], f); l = me.uv_layers.new(name='UV0')
    for q, lp in enumerate(me.loops): l.data[q].uv = U[lp.vertex_index]
    O = [_finish(obj('hng', me), M[pic], 'static', 0, None, 80), cyl('hr', .016, w + .16, (0, -.034, h / 2 + .012), M['wood'], seg=12, rot=(0, 90, 0))] + [sphere('he', .030, (q * (w / 2 + .09), -.034, h / 2 + .012), M['gold'], seg=12) for q in (-1, 1)] + [lathe('hk', [(0, -.01), (.022, -.01), (.012, .034), (0, .034)], (q * w * .42, -.002, h / 2 + .012), M['iron'], seg=8, rot=(90, 0, 0)) for q in (-1, 1)]
    for i in range(int(w / .05)): x = -w / 2 + .025 + i * .05; d = .038 + .012 * math.sin((x / w + .5) * w * 9.5 + .6); O.append(cyl('ht', .0042, .055, (x, -d, -h / 2 - .026), M['rope'], seg=5))
    o = join('hang', O, 'static', (0, 0, 0)); o.location = AX(axis, pos, face, 0, a, z); o.rotation_euler = (0, 0, rad(rot)); bpy.context.view_layer.update(); return o


TORCH = []
def torch(axis, pos, a, z, M, face, power=34, d=.20):
    """An iron fire basket on a bracket. The flame is drawn by the game at `torchN`."""
    c = AX(axis, pos, face, d, a, z); box('tp', SZ(axis, .012, .07, .22), AX(axis, pos, face, .006, a, z - .12), M['iron'], bevel=.003, grain=False); tube('tb', [AX(axis, pos, face, .012, a, z - .19), AX(axis, pos, face, d * .6, a, z - .21), (c[0], c[1], z - .13)], .011, M['iron'], seg=2)
    lathe('tc', [(0, -.13), (.030, -.13), (.058, -.045), (.076, .030), (.068, .030), (.050, -.045), (0, -.075)], c, M['iron'], seg=8, smooth=10); [cyl('ti', .005, .085, (c[0] + .074 * math.cos(k * 1.0472), c[1] + .074 * math.sin(k * 1.0472), z + .055), M['iron'], seg=6) for k in range(6)]; lathe('th', [(.070, .090), (.080, .090), (.080, .100), (.070, .100)], c, M['iron'], seg=12)
    for k in range(6): q = k * 1.05; sphere('te', .024, (c[0] + .030 * math.cos(q), c[1] + .030 * math.sin(q), z + .012), M['ember'], seg=8)
    empty(f'torch{len(TORCH)}', (c[0], c[1], z + .02)); TORCH.append(c); lamp('POINT', (c[0], c[1], z + .19), (1, .79, .56), power, .05)


def firewood(x, y, rot, M, n=(5, 4, 3), L=.62, r=.055, seed=2):
    q = random.Random(seed); O = []; z = 0
    for j, c in enumerate(n):
        for i in range(c): k = r * q.uniform(.86, 1.0); u = (i - (c - 1) / 2) * r * 2.04; O.append(cyl('fw', k, L * q.uniform(.92, 1.04), (u, 0, r + j * r * 1.74), M['bark'], seg=10, rot=(90, 0, 0))); [O.append(cyl('fe', k * .84, .004, (u, e * L * .522, r + j * r * 1.74), M['pale'], seg=10, rot=(90, 0, 0))) for e in (-1, 1)]
    o = join('wood', O, 'static', (0, 0, 0)); o.location = (x, y, 0); o.rotation_euler = (0, 0, rad(rot)); return o


def hearth(x0, x1, y, hw, M, h=.30, seed=4):
    """The long fire down the middle of the hall: a kerb of rough stones, a bed of ash and embers, and logs. Flames go at `fireN`."""
    q = random.Random(seed); t = .17
    def stones(a0, a1, axis, c):
        a = a0
        while a < a1 - .03: L = min(q.uniform(.20, .34), a1 - a); L = a1 - a if a1 - a - L < .12 else L; hh = h * q.uniform(.86, 1.06); s = (L - .008, t * q.uniform(.92, 1.06), hh) if axis == 'x' else (t * q.uniform(.92, 1.06), L - .008, hh); p = (a + L / 2, c, hh / 2 - .004) if axis == 'x' else (c, a + L / 2, hh / 2 - .004); box('ks', s, p, M['rock'], bevel=.030, rot=(q.uniform(-2, 2), q.uniform(-2, 2), q.uniform(-2.5, 2.5)), grain=False); a += L
    stones(x0, x1, 'x', y - hw + t / 2); stones(x0, x1, 'x', y + hw - t / 2); stones(y - hw + t, y + hw - t, 'y', x0 + t / 2); stones(y - hw + t, y + hw - t, 'y', x1 - t / 2); slab(x0 + .06, x1 - .06, y - hw + .06, y + hw - .06, h * .52, M['ash'])
    for _ in range(95): a, b = q.uniform(x0 + t + .12, x1 - t - .12), y + q.gauss(0, .085); k = q.uniform(.014, .034); sphere('em', k, (a, b, h * .52 + k * .35), M['ember' if q.random() < .62 else 'char'], seg=7, scale=(1.3, 1, .7))
    n = 3
    for i in range(n):
        cx = x0 + (x1 - x0) * (i + .5) / n
        for k in range(3): a = rad(q.uniform(-18, 18) + k * 62); L = .25; e = (cx + L * math.cos(a), y + L * .78 * math.sin(a)), (cx - L * math.cos(a), y - L * .78 * math.sin(a)); beam3('lg', (*e[0], h * .52 + .035), (*e[1], h * .52 + .085 + .035 * k), .070, .070, M['char'], bevel=.022)
        empty(f'fire{i}', (cx, y, h * .52 + .06))
    lamp('AREA', ((x0 + x1) / 2, y, h + .34), (1, .62, .32), 95, x1 - x0 - .5, (180, 0, 0), .34); lamp('POINT', ((x0 + x1) / 2, y, h + .62), (1, .66, .36), 50, .16)


def cauldron(x, y, z, top, M, r=.20):
    """An iron pot of stew on a chain."""
    lathe('cd', [(0, -r * .86), (r * .55, -r * .80), (r * .95, -r * .40), (r, 0), (r * .90, r * .32), (r * .84, r * .40), (r * .98, r * .50), (r * .98, r * .56), (r * .80, r * .50), (r * .78, r * .18)], (x, y, z), M['iron'], seg=28, smooth=40); cyl('cs', r * .80, .008, (x, y, z + r * .20), M['bread'], seg=24); tube('ch', [(x + r * .96 * math.cos(a), y, z + r * .48 + r * 1.05 * math.sin(a)) for a in np.linspace(0, math.pi, 13)], .008, M['iron'], seg=2); k = z + r * 1.53
    while k < top - .04: lathe('cl', [(.016 + .0052 * math.cos(t), .0052 * math.sin(t)) for t in [i * math.pi / 3 for i in range(7)]], (x, y, k + .016), M['iron'], seg=10, rot=(90, 0, 0 if round((k - z) / .030) % 2 else 90)); k += .030


def trestle(x, y, rot, w, d, h, M, m='pale'):
    P = [box('tt', (w, d / 3 - .004, .045), (0, (i - 1) * d / 3, h - .0225), M[m], bevel=.007) for i in range(3)]
    for q in (-1, 1): X = q * (w / 2 - .22); P += [box('tc', (.085, d - .08, .060), (X, 0, h - .075), M['wood'], bevel=.008), box('tf', (.10, d - .02, .065), (X, 0, .0325), M['wood'], bevel=.010), box('tl', (.060, d * .46, h - .165), (X, 0, .060 + (h - .165) / 2), M['wood'], bevel=.008)]
    P += [box('ts', (w - .36, .055, .095), (0, 0, .30), M['wood'], bevel=.008)]; o = join('trestle', P, 'static', (0, 0, 0)); o.location = (x, y, 0); o.rotation_euler = (0, 0, rad(rot)); bpy.context.view_layer.update(); return o


def bench(x, y, rot, w, M, fur=True, d=.32, h=.44, seed=1):
    P = [box('bs', (w, d, .050), (0, 0, h - .025), M['pale'], bevel=.008)] + [box('bl', (.055, d - .05, h - .050), (q * (w / 2 - .14), 0, (h - .050) / 2), M['wood'], bevel=.006) for q in (-1, 1)] + [box('br', (w - .30, .04, .08), (0, 0, .22), M['wood'], bevel=.005)]
    if fur: P.append(pelt(0, 0, h, 0, min(w * .72, .95), d + .24, M, seed=seed, drop=d / 2))
    o = join('bench', P, 'static', (0, 0, 0)); o.location = (x, y, 0); o.rotation_euler = (0, 0, rad(rot)); bpy.context.view_layer.update(); return o


def pelt(x, y, z, rot, w, d, M, seed=1, drop=None, mat='fur', th=.022):
    """A sheepskin with a ragged edge. With `drop`, it hangs down past that distance from the middle."""
    q = random.Random(seed); n, m = 26, 20; v = []; f = []; F = [q.uniform(0, 6.28) for _ in range(5)]
    def at(u, t):
        a = math.atan2(t, u); r = max(abs(u), abs(t)); e = 1 - .07 * (1 + math.sin(a * 7 + F[0])) * r ** 3 - .05 * (1 + math.sin(a * 13 + F[1])) * r ** 3; X, Y = u * w / 2 * e * (1 - .10 * abs(t) ** 2), t * d / 2 * e; Z = th * (1 - r ** 6) + .007 * math.sin(X * 31 + F[2]) * math.sin(Y * 27 + F[3]) * (1 - r ** 4) + .003
        if drop and abs(Y) > drop: k = abs(Y) - drop; s = 1 if Y > 0 else -1; b = min(k, .05); Y = s * (drop + .05 * math.sin(b / .05 * math.pi / 2) * .8 + Z * .9); Z = Z * .2 - max(0, k - .012)
        return X, Y, Z
    for j in range(m + 1):
        for i in range(n + 1): v.append(at(i / n * 2 - 1, j / m * 2 - 1))
    for j in range(m):
        for i in range(n): k = j * (n + 1) + i; f.append((k, k + 1, k + n + 2, k + n + 1))
    o = mesh('pelt', v, f, M[mat], smooth=70); o.location = (x, y, z); o.rotation_euler = (0, 0, rad(rot)); bpy.context.view_layer.update(); return o


def highseat(x, y, rot, M, w=.98):
    """The jarl's chair: dragon posts, a carved back, and a white fleece. Faces -y before it's turned."""
    P = [box('hs', (w - .16, .52, .07), (0, -.05, .43), M['wood'], bevel=.010), box('hf', (w - .16, .05, .36), (0, -.29, .22), M['pale'], bevel=.006), box('hb', (w - .14, .055, 1.02), (0, .21, .94), M['pale'], bevel=.008), box('hc', (w - .02, .085, .10), (0, .21, 1.46), M['wood'], bevel=.012)]; L = w - .18
    P.append(plane('hk', L, L / 4, (0, .1808, 1.25), M['knot'], uv=(0, 0, 1, 1))); P.append(plane('hk', L, L / 4 * .9, (0, -.3170, .24), M['knot'], uv=(0, .05, 1, .95))); P.append(roundel('hr', 4, (0, .172, .84), (0, 0, 0), .20, M, back=False))
    for q in (-1, 1):
        P += [box('hp', (.095, .095, 1.55), (q * (w / 2 - .035), .21, .775), M['wood'], bevel=.014), box('ha', (.085, .085, .70), (q * (w / 2 - .035), -.28, .35), M['wood'], bevel=.012), box('hm', (.100, .56, .060), (q * (w / 2 - .035), -.045, .725), M['wood'], bevel=.012), box('hi', (.045, .42, .22), (q * (w / 2 - .035), -.035, .575), M['pale'], bevel=.005)]
        b = beast('hd', q * (w / 2 - .035), .19, 1.52, -90, .42, M); P.append(b); P.append(sphere('hg', .050, (q * (w / 2 - .035), -.315, .745), M['gold'], seg=14))
    fl = pelt(0, -.06, .466, 90, .62, w - .22, M, seed=8); P.append(fl); o = join('seat', P, 'static', (0, 0, 0)); o.location = (x, y, 0); o.rotation_euler = (0, 0, rad(rot)); bpy.context.view_layer.update(); return o


def horn(x, y, z, rot, M, s=1.0, lie=True):
    """A drinking horn with a gold rim, in a little stand."""
    N = 14; C = [(.15 * math.cos(a), .15 * math.sin(a) + .02) for a in np.linspace(rad(200), rad(330), N + 1)]; v = []; f = []; m = 12
    for i, (a, b) in enumerate(C):
        r = .005 + .033 * (i / N) ** .85; j = min(i, N - 1); dx, dz = C[j + 1][0] - C[j][0], C[j + 1][1] - C[j][1]; L = math.hypot(dx, dz); nx, nz = -dz / L, dx / L
        for k in range(m): t = 2 * math.pi * k / m; v.append((a + nx * r * math.cos(t), r * math.sin(t), b + nz * r * math.cos(t)))
    for i in range(N):
        for k in range(m): a, b = i * m + k, i * m + (k + 1) % m; f.append((a, a + m, b + m, b))
    o = mesh('horn', v, f, M['horn'], smooth=70); i = N - 1; a0 = math.degrees(math.atan2(C[N][1] - C[i][1], C[N][0] - C[i][0])); P = [o, lathe('hrm', [(.030, -.014), (.042, -.014), (.042, .006), (.030, .006)], (C[N][0], 0, C[N][1]), M['gold'], seg=18, rot=(0, 90 - a0, 0)), cyl('hrf', .034, .002, (C[N][0], 0, C[N][1]), M['black'], seg=16, rot=(0, 90 - a0, 0)), sphere('hrt', .012, (C[0][0], 0, C[0][1]), M['gold'], seg=10)]
    for q in (-1, 1): P.append(tube('hst', [(q * .060, -.040, -.160), (q * .040, 0, -.105), (q * .060, .040, -.160)], .006, M['iron'], seg=2))
    o = join('hornset', P, 'static', (0, 0, 0)); o.scale = (s, s, s); o.location = (x, y, z + .166 * s); o.rotation_euler = (0, 0, rad(rot)); bpy.context.view_layer.update(); return o


def candle(x, y, z, M, h=.13, r=.022, n=[0], light=3.0):
    lathe('cdd', [(0, 0), (.048, 0), (.055, .012), (.050, .014), (.030, .006), (0, .006)], (x, y, z), M['iron'], seg=18); cyl('cdw', r, h, (x, y, z + .006 + h / 2), M['wax'], seg=14); cyl('cdk', .002, .014, (x, y, z + h + .013), M['black'], seg=5); empty(f'flame_{n[0]}', (x, y, z + h + .020)); n[0] += 1
    if light: lamp('POINT', (x, y, z + h + .05), (1, .66, .32), light, .02)


def loaf(x, y, z, M, s=1.0): lathe('lf', [(0, 0), (.085, 0), (.098, .020), (.088, .052), (.050, .072), (0, .078)], (x, y, z), M['bread'], seg=20, smooth=70).scale = (s * 1.15, s, s); [box('ls', (.110 * s, .006, .004), (x, y + k * .030 * s, z + .0745 * s - abs(k) * .006), M['cream'], bevel=.001, grain=False) for k in (-1, 0, 1)]


# ---------------------------------------------------------------- ice
from mathutils import noise as _nz
def rough(x, y, z, s=1.0, o=4): return .5 + .5 * max(-1, min(1, 1.35 * _nz.fractal(Vector((x * s, y * s, z * s)), 1.0, 2.1, o, noise_basis='PERLIN_ORIGINAL')))
def prof(a, W, H): c, s = math.cos(a), math.sin(a); return W * math.copysign(abs(c) ** .42, c), H * max(0, s) ** .72


def icecave(x0, x1, W, H, M, calm=(), hole=None, amp=.42, nx=92, na=84, seed=3.0):
    """A tunnel of old blue ice. `calm` lists (x, side, half width): places kept flat enough to stand something against. `hole` is (x, radius) for a gap in the roof."""
    def pt(x, a):
        y, z = prof(a, W, H); ny, nz = -math.cos(a), -math.sin(a) * .8; big = rough(x, y, z + seed * 7, .55, 2); d = amp * (.30 * big + .70 * rough(x, y + seed, z, 1.5) ** 1.6) * (.35 + .65 * min(1, z / .5 + .3))
        for cx, sd, hw in calm:
            if sd * y > 0: k = min(1, max(0, (abs(x - cx) - hw) / .35)); k = max(k, min(1, max(0, (z - 2.30) / .3))); d = d * k + min(d, .10) * (1 - k)
        return (x, y + ny * d, max(z + nz * d, 0 if a in (0, math.pi) else .0))
    A = [math.pi * i / na for i in range(na + 1)]; X = [x0 + (x1 - x0) * i / nx for i in range(nx + 1)]; v = [pt(x, a) for x in X for a in A]; f = []; m = na + 1
    for i in range(nx):
        for j in range(na):
            c = np.mean([v[i * m + j], v[(i + 1) * m + j + 1]], 0)
            if hole and c[2] > H * .6 and math.hypot(c[0] - hole[0], c[1]) < hole[1] * (.86 + .25 * rough(c[0] * 3, c[1] * 3, 4, 1)): continue
            f.append((i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1))
    o = mesh('cave', v, f, M['ice'], smooth=75); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm, geom=[q for q in bm.verts if not q.link_faces], context='VERTS')
    if hole:      # the shaft up to the sky grows out of the edge of the gap, so nothing shows between them
        hx, hr = hole; E_ = [e for e in bm.edges if e.is_boundary and all(math.hypot(w.co.x - hx, w.co.y) < hr * 1.7 and w.co.z > H * .5 for w in e.verts)]; top = H + 1.6; steps = 8; base = {}
        for k in range(steps):
            g = bmesh.ops.extrude_edge_only(bm, edges=E_)['geom']; nv = [q for q in g if isinstance(q, bmesh.types.BMVert)]; E_ = [q for q in g if isinstance(q, bmesh.types.BMEdge)]
            for w in nv: a = math.atan2(w.co.y, w.co.x - hx); rr = math.hypot(w.co.x - hx, w.co.y); want = hr * (1.12 - .34 * rough(math.cos(a) * 1.2, math.sin(a) * 1.2, k * .5 + 9, 1.4)); rr += (want - rr) * .5; z = w.co.z + (top - w.co.z) / (steps - k); w.co = (hx + rr * math.cos(a), rr * math.sin(a), z)
    bm.to_mesh(o.data); bm.free(); me = o.data; l = me.uv_layers[0]; me.update()
    for p_ in me.polygons:      # one unbroken sheet of ice: along the cave one way, and round it the other
        up = hole and all(math.hypot(me.vertices[i].co.x - hole[0], me.vertices[i].co.y) < hole[1] * 1.7 and me.vertices[i].co.z > H * .5 for i in p_.vertices) and abs(p_.normal.z) < .7; a0 = None
        for k in p_.loop_indices:
            c = me.vertices[me.loops[k].vertex_index].co
            if up: a = math.atan2(c.y, c.x - hole[0]); a0 = a if a0 is None else a0; a += 2 * math.pi * round((a0 - a) / (2 * math.pi)); l.data[k].uv = (a * hole[1] / 2.4, c.z / 2.4)
            else: l.data[k].uv = (c.x / 2.4, math.atan2(c.z, c.y) * 2.9 / 2.4)
    return pt


def icewall(x, face, W, H, M, gap, amp=.30, seed=5.0, n=64, m=40):
    """The end of a cave, with an opening (half width, height) in it."""
    gw, gh = gap; Y = sorted({*np.round(np.linspace(-W, W, n + 1), 4).tolist(), -gw, gw}); Z = sorted({*np.round(np.linspace(0, H, m + 1), 4).tolist(), gh}); Y = [y for y in Y if y in (-gw, gw) or min(abs(y - gw), abs(y + gw)) > .025]; Z = [z for z in Z if z == gh or abs(z - gh) > .025]; v = []
    for z in Z:
        for y in Y: k = max(abs(y) - gw, z - gh); q = min(1, max(0, k) / .75) ** 1.4; v.append((x + face * q * amp * (.25 * rough(x, y, z + seed, .6, 2) + .75 * rough(x + seed, y, z, 1.6) ** 1.5 + .12), y, z))
    w = len(Y); f = []
    for j in range(len(Z) - 1):
        for i in range(w - 1):
            if abs((Y[i] + Y[i + 1]) / 2) < gw and (Z[j] + Z[j + 1]) / 2 < gh: continue
            k = j * w + i; f.append((k, k + 1, k + w + 1, k + w) if face > 0 else (k + w, k + w + 1, k + 1, k))
    o = mesh('icewall', v, f, M['ice'], smooth=75); l = o.data.uv_layers[0]; [setattr(l.data[i], 'uv', (v[q.vertex_index][1] / 2.4, v[q.vertex_index][2] / 2.4)) for i, q in enumerate(o.data.loops)]; return o


def drifts(x0, x1, W, M, gaps=(), d=.80, h=.34, seed=2.0):
    """Snow blown up against both walls. Gaps are (x, side, half width) to leave clear."""
    for s in (-1, 1):
        nx, ny = 70, 10; v = []; f = []
        for i in range(nx + 1):
            x = x0 + (x1 - x0) * i / nx; g = 1
            for cx, sd, hw in gaps:
                if sd == s: g = min(g, max(.12, min(1, (abs(x - cx) - hw) / .4)))
            e = d * (.55 + .75 * rough(x, s * 3, seed, .9, 2)) * (.45 + .55 * g); hh = h * (.35 + 1.1 * rough(x, s * 5, seed + 4, .8, 3)) * g
            for j in range(ny + 1): t = j / ny; v.append((x, s * (W + .02 - e * t), hh * (1 - t) ** 1.7 + (.010 * (rough(x * 4, t * 3, s, 1) - .5) if 0 < t < 1 else 0) - (.004 if j == ny else 0)))
        for i in range(nx):
            for j in range(ny): k = i * (ny + 1) + j; q = (k, k + ny + 1, k + ny + 2, k + 1); f.append(q if s > 0 else q[::-1])
        o = mesh('drift', v, [q[::-1] for q in f], M['snow'], smooth=70)


def icicles(pt, x0, x1, M, n=150, seed=3, keep=(), low=2.05, boards=()):
    """Hanging from the roof, longest by the walls, and never low enough to walk into. Joined up so they cost almost nothing to draw."""
    q = random.Random(seed); O = []
    for _ in range(n * 4):
        if len(O) >= n: break
        x = q.uniform(x0 + .1, x1 - .1); a = q.choice((q.uniform(.30, .95), math.pi - q.uniform(.30, .95), q.uniform(.95, 2.2))); p = pt(x, a); L = q.uniform(.10, .30) * (2.0 if q.random() < .22 else 1); near = abs(p[1]) > 2.25
        if p[2] < 1.9 or p[2] - L < (1.75 if near else low) or any(math.hypot(x - cx, p[1]) < r for cx, r in keep) or any(abs(x - cx) < hw and sd * p[1] > 1.2 and p[2] - L < 2.5 for cx, sd, hw in boards): continue
        r = .014 + L * .075; O.append(cyl('ic', r, L + .05, (p[0], p[1], p[2] - L / 2 + .035), M['icy'], seg=7, rot=(180, 0, 0), r2=.0015))
    return join('icicles', O, 'static')


def crystals(x, y, z, M, n=9, s=1.0, seed=1, lean=(0, 0), spread=.30):
    """A cluster of six-sided ice crystals growing out of the floor."""
    q = random.Random(seed); O = []
    for i in range(n):
        L = s * q.uniform(.22, .78) * (1.25 if i == 0 else 1); r = L * q.uniform(.095, .150); tx, ty = (0, 0) if i == 0 else (q.uniform(-34, 34), q.uniform(-34, 34)); px, py = x + math.sin(rad(ty)) * spread * s * .6 + lean[0] * i * .01, y - math.sin(rad(tx)) * spread * s * .6; O.append(lathe('cr', [(0, 0), (r * .86, 0), (r, L * .12), (r * .94, L * .76), (0, L)], (px, py, z - .05), M['crystal'], seg=6, rot=(tx, ty, q.uniform(0, 60)), smooth=5))
    return join('crystals', O, 'static')


def icefall(x, y, z1, M, w=1.0, n=15, seed=6, out=.16, side=1):
    """A waterfall that froze on its way down."""
    q = random.Random(seed); O = []; Y = lambda z: y - side * (W3 - W3 * max(0, 1 - (z / 3.55) ** 2.78) ** .21)
    for i in range(n):
        u = (i + .5) / n - .5; X = x + u * w + q.uniform(-.03, .03); r = q.uniform(.038, .085); dy = -side * (out * (1 - (2 * u) ** 2) + q.uniform(0, .07)); P = [(X, Y(z1) + side * .12, z1), (X, Y(z1 - .25) + dy * .8, z1 - .30), (X + q.uniform(-.03, .03), Y(z1 * .62) + dy, z1 * .62), (X + q.uniform(-.04, .04), y + dy * 1.05, z1 * .30), (X + q.uniform(-.06, .06), y + dy * 1.25, -.02)]; O.append(tube('if', P, r, M['ice'], seg=2)); [O.append(sphere('ib', r * q.uniform(1.05, 1.5), (X + q.uniform(-.02, .02), y + dy * (.95 + .3 * (1 - k)), z1 * k), M['ice'], seg=10, scale=(1, .8, 1.5))) for k in (q.uniform(.1, .3), q.uniform(.35, .6))]
    for i in range(9): O.append(sphere('is', q.uniform(.10, .19), (x + q.uniform(-.55, .55) * w, y - side * q.uniform(.10, .34), .01), M['ice'], seg=12, scale=(1.3, 1, .55)))
    return join('icefall', O, 'static')


def sledge(x, y, rot, M, L=1.55, w=.62):
    """A loaded sledge: food and furs for the feast."""
    P = []
    for q in (-1, 1): P.append(tube('sr', [(-L / 2, q * w / 2, .03), (0, q * w / 2, .022), (L * .36, q * w / 2, .03), (L * .52, q * w / 2, .12), (L * .56, q * w / 2, .30), (L * .47, q * w / 2, .38)], .024, M['pale'], seg=2)); P += [box('su', (.045, .045, .22), (k, q * w / 2, .145), M['wood'], bevel=.005) for k in (-.55, 0, .48)]; P.append(box('sb', (1.28, .05, .045), (-.04, q * w / 2, .268), M['wood'], bevel=.006))
    P += [box('sc', (.085, w + .10, .025), (-.58 + i * .135, 0, .303), M['pale'], bevel=.004) for i in range(9)]; P.append(cyl('sh', .018, w + .06, (L * .47, 0, .38), M['pale'], seg=10, rot=(90, 0, 0)))
    for i, (a, b, c) in enumerate(((-.44, -.13, .30), (-.44, .15, .28))): k = sack((0, 0, 0), M, c * 1.25, .155, 4 + i); k.location = (a, b, .316); P.append(k)
    c = cask((0, 0, 0), M, .15, .36, (90, 0, 0)); c.location = (.02, .18, .316 + .15); P.append(c); P.append(pelt(.36, 0, .318, 20, .48, .54, M, seed=3)); P.append(pelt(.36, .02, .342, -12, .44, .50, M, seed=7)); P.append(coil((.34, .02, .366), .11, M, 4, 2, .012))
    o = join('sledge', P, 'static', (0, 0, 0)); o.location = (x, y, 0); o.rotation_euler = (0, 0, rad(rot)); bpy.context.view_layer.update(); return o


def runestone(x, y, rot, M, w=1.34, h=1.86, d=.24, seed=2):
    """A standing stone with a serpent carved round its edge. Its flat face looks along -y before it's turned."""
    q = random.Random(seed); O = []; n = 44; pts = []
    for i in range(n): t = i / n; a = 2 * math.pi * t; c, s = math.cos(a), math.sin(a); k = 1 + .035 * math.sin(3 * a + 1) + .020 * math.sin(7 * a + 2); pts.append((w / 2 * math.copysign(abs(c) ** .45, c) * k * (1 - .10 * max(0, s)), h / 2 + h / 2 * math.copysign(abs(s) ** .55, s) * k))
    pts = [(a, max(b, -.04)) for a, b in pts]; O.append(extrude('rs', pts, d, (0, 0, 0), M['slab'], rot=(90, 0, 0), bevel=.022, smooth=40)); inn = [(a * .895, h / 2 + (b - h / 2) * .915) for a, b in pts]; path = [(a, -d / 2 - .020, b) for a, b in inn[35:] + inn[:28]]
    O.append(tube('rt', path, .032, M['red'], seg=2)); O.append(tube('rg', [(a * .955, b - .012, h / 2 + (c - h / 2) * .965) for a, b, c in path], .009, M['gold'], seg=1)); o = join('stone', O, 'static', (0, 0, 0)); o.location = (x, y, 0); o.rotation_euler = (0, 0, rad(rot)); bpy.context.view_layer.update(); return o


def glance(name, v, M, u0, v0, u1, v1, flip=False): return backcloth(name, v, [(0, 1, 2, 3) if not flip else (3, 2, 1, 0)], [(u0, v0), (u1, v0), (u1, v1), (u0, v1)], picture('vikglimpse', f'{G}/vik_sky.jpg', 1))


# ---------------------------------------------------------------- the boathouse
def floes(M, at=(-19.5, 0, 1.6), x0=-18.8, r1=58.0):
    """The ice outside, laid flat with the painted picture on it, so that it has depth. Right underfoot it's a second picture."""
    A0, A1, E0, E1 = SKY; h = at[2] - SEA
    def ring(name, E, pic, e0, e1, m, a0=94, a1=266, n=90):
        v, uv, f = [], [], []
        for j in range(m + 1):
            r = h / math.tan(rad(-e0)) * ((h / math.tan(rad(-e1))) / (h / math.tan(rad(-e0)))) ** (j / m); e = -math.degrees(math.atan2(h, r))
            for i in range(n + 1): a = a1 + (a0 - a1) * i / n; x, y = at[0] + r * math.cos(rad(a)), at[1] + r * math.sin(rad(a)); v.append((x, y, SEA)); uv.append(((A1 - a) / (A1 - A0), (e - E[0]) / (E[1] - E[0])))
        for j in range(m):
            for i in range(n): k = j * (n + 1) + i; f.append((k, k + 1, k + n + 2, k + n + 1))
        return backcloth(name, v, f, uv, pic)
    ring('floe', (E0, E1), picture('vikvista_floe', f'{G}/vik_sky.jpg', 1), -35.2, -math.degrees(math.atan2(h, r1)), 24); foot = picture('vikvista_foot', f'{G}/vik_foot.jpg', 1); ring('foot', (-89, -35), foot, -88, -35.2, 12, 80, 280)
    # plain dark water from the doors to where the painted water starts
    X0, X1, Y0, Y1 = -20.6, x0 + .10, -8.0, 6.0; backcloth('brim', [(X0, Y0, SEA - .012), (X1, Y0, SEA - .012), (X1, Y1, SEA - .012), (X0, Y1, SEA - .012)], [(0, 1, 2, 3)], [(.04, .10), (.05, .10), (.05, .12), (.04, .12)], foot)


def longship(x0, x1, cy, M, B=.95, sheer=-.22, seed=3):
    """A small longship lying with her prow at x1. Overlapping planks, benches, a mast, shields along the side and a dragon at the front."""
    L = x1 - x0; N = 46; K = 8; O = []; beam_ = lambda t: B * max(0, math.sin(math.pi * (.03 + .94 * t))) ** .58 * (.94 + .06 * math.sin(math.pi * t)) if 0 < t < 1 else .03; gz = lambda t: sheer + .95 * abs(2 * t - 1) ** 3.2; kz = lambda t: SEA - .36 + (1.05 * max(0, abs(2 * t - 1) - .55) ** 1.35 / .45 ** 1.35 * .72)
    def sec(t, u, off=0): b, g, k = beam_(t), gz(t), min(kz(t), gz(t) - .12); a = u * math.pi / 2; return max(.0, b * math.sin(a) ** .72 + off), k + (g - k) * (1 - math.cos(a) ** 1.15)
    T = [i / N for i in range(N + 1)]
    for q in (-1, 1):
        for s in range(K):      # each plank laps over the one below it
            u0, u1 = s / K, min(1, (s + 1.22) / K); v = []; f = []
            for t in T:
                for u, o in ((u0, .020), (u1, .004)): y, z = sec(t, u, o if beam_(t) > .06 else .002); v.append((x0 + L * t, cy + q * y, z))
            for i in range(N): a = 2 * i; fc = (a, a + 2, a + 3, a + 1); f.append(fc if (q > 0) == (L < 0) else fc[::-1])
            n = len(v); v += [(x, y + 0, z - .010) if i % 2 == 0 else (x, y, z) for i, (x, y, z) in enumerate(v)]; O.append(mesh('hp', v[:n], f, M['hull'], smooth=40))
            e = []; ev = []
            for t in T: y, z = sec(t, u0, .020 if beam_(t) > .06 else .002); y2, z2 = sec(t, u0, 0); ev += [(x0 + L * t, cy + q * y, z), (x0 + L * t, cy + q * y2, z + .002)]
            for i in range(N): a = 2 * i; fc = (a, a + 1, a + 3, a + 2); e.append(fc if (q > 0) == (L < 0) else fc[::-1])
            O.append(mesh('he', ev, e, M['wood'], smooth=40))
        v = []; f = []; m = 9
        for t in T:
            for j in range(m + 1): y, z = sec(t, j / m, -.028 if beam_(t) > .09 else -.004); v.append((x0 + L * t, cy + q * y, z + .012))
        for i in range(N):
            for j in range(m): k = i * (m + 1) + j; fc = (k, k + 1, k + m + 2, k + m + 1); f.append(fc if (q > 0) == (L < 0) else fc[::-1])
        O.append(mesh('hi', v, f, M['hull'], smooth=60))
        P = [(x0 + L * t, cy + q * (sec(t, 1)[0] - .006), gz(t) + .006) for t in T[1:-1]]; O.append(tube('gw', P, .032, M['wood'], seg=2))
        for i in range(7):      # ribs
            t = .17 + .66 * i / 6; O.append(tube('rb', [(x0 + L * t, cy + q * sec(t, j / 7, -.045)[0], sec(t, j / 7, 0)[1] + .03) for j in range(8)], .022, M['wood'], seg=1))
    # keel and stems: one long curve, rising into the dragon at the front and a curl at the back
    st = [(x0 + L * t, cy, min(kz(t), gz(t) - .12) - .02) for t in np.linspace(.05, .95, 20)]; d = 1 if L > 0 else -1; front = [(x1 - d * .02, cy, .25), (x1 + d * .13, cy, .62), (x1 + d * .17, cy, 1.02)]; back = [(x0 - d * .15, cy, 1.10), (x0 - d * .13, cy, .66), (x0 + d * .02, cy, .25)]; O.append(tube('kl', back + st + front, .052, M['wood'], seg=3))
    cz = [(x0 - d * .15 + d * (.20 - .20 * (1 - k) * math.cos(a)) , cy, 1.20 + .20 * (1 - k) * math.sin(a) + .06) for k, a in [(i / 20 * .86, i / 20 * 8.6) for i in range(21)]]; O.append(tube('cu', [(x0 - d * .15, cy, 1.05)] + cz, .048, M['wood'], seg=3)); O.append(sphere('cb', .062, cz[-1], M['gold'], seg=14))
    for t in np.linspace(.20, .84, 6):      # benches
        b = sec(t, .86)[0] - .02; O.append(box('th', (.20, 2 * b, .036), (x0 + L * t, cy, gz(t) - .24), M['pale'], bevel=.006))
    dk = [t for t in T if .10 <= t <= .90]
    for j in range(7): w = .15; y = (j - 3) * w; ts = [t for t in dk if sec(t, .52)[0] > abs(y) + w / 2]; O.append(box('dk', (abs(L) * (ts[-1] - ts[0]), w - .006, .022), (x0 + L * (ts[0] + ts[-1]) / 2, cy + y, SEA + .20), M['floor'], bevel=.003)) if len(ts) > 2 else None
    join('ship', O, 'static'); e = []
    for q in (-1, 1):
        for i in range(7): t = .17 + .655 * i / 6; roundel('ss', (i * 3 + (q > 0)) % 8, (x0 + L * t, cy + q * (sec(t, .97, .02)[0] + .035), gz(t) - .15), (-7 * q if q > 0 else 7, 0, 180 if q > 0 else 0), .255, M)
    beast('prow', x1 + d * .19, cy, .98, 180 if d < 0 else 0, 1.06, M, 'static', 'red', 'gold', t=.19); return sec, gz


def sailrig(x, y, M, top=3.52, yaw=18, w=2.55, h=2.25, foot=SEA + .2):
    """Mast, yard and sail. The rolled-up sail is `furl`, and the open one is `sail`, hung from its top edge."""
    lathe('ms', [(0, 0), (.085, 0), (.080, .8), (.058, top - foot + .20), (0, top - foot + .24)], (x, y, foot), M['pale'], seg=18); sphere('mt', .075, (x, y, top + .28), M['gold'], seg=14); box('mf', (.42, .30, .16), (x, y, foot + .08), M['wood'], bevel=.02); c, s = math.cos(rad(yaw)), math.sin(rad(yaw)); Y_ = y + .12 * c; X_ = x - .12 * s; yd = cyl('yd', .040, w + .26, (X_, Y_, top - .02), M['pale'], seg=14, rot=(0, 90, yaw)); lathe('yr', [(.075, -.03), (.10, -.03), (.10, .03), (.075, .03)], (x, y, top - .02), M['rope'], seg=14)
    F = [tube('fu', [(-w / 2 + .05 + (w - .1) * i / 14, .01 * math.sin(i * 2.1), -.115 + .012 * math.sin(i * 1.7)) for i in range(15)], .088, M['linen'], 'move', seg=3)] + [lathe('ft', [(.086, -.014), (.100, 0), (.086, .014)], (-w / 2 + .18 + (w - .36) * i / 6, 0, -.113), M['rope'], 'move', seg=16, rot=(0, 90, 0)) for i in range(7)]; f = join('furl', F, 'move', (0, 0, 0)); f.location = (X_, Y_, top - .02); f.rotation_euler = (0, 0, rad(yaw))
    n, m = 22, 16; G_ = []
    for side in (0, 1):
        v = []; fc = []; uv = []
        for j in range(m + 1):
            t = j / m
            for i in range(n + 1): u = i / n * 2 - 1; bl = .30 * (1 - u * u * .85) * math.sin(math.pi * (.10 + .80 * t)) ; v.append((u * w / 2 * (1 - .05 * math.sin(math.pi * t)), bl + (.004 if side else 0), -.05 - h * t + .05 * (1 - u * u) * t)); uv.append(((1 - i / n) if True else i / n, 1 - t))
        for j in range(m):
            for i in range(n): k = j * (n + 1) + i; q = (k, k + 1, k + n + 2, k + n + 1); fc.append(q if side else q[::-1])
        me = bpy.data.meshes.new('sl'); me.from_pydata(v, [], fc); l = me.uv_layers.new(name='UV0')
        for i, q in enumerate(me.loops): l.data[i].uv = uv[q.vertex_index]
        G_.append(_finish(obj('sl', me), M['sail'], 'move', 0, None, 80))
    G_ += [tube('sb', [(u * w / 2, .006, -.05), (u * w / 2 * .95, .03, -.05 - h * .5), (u * w / 2, .012, -.05 - h)], .012, M['rope'], 'move', seg=1) for u in (-1, 1)]; o = join('sail', G_, 'move', (0, 0, 0)); o.location = (X_, Y_, top - .02); o.rotation_euler = (0, 0, rad(yaw)); bpy.context.view_layer.update(); return X_, Y_


def line(p, q, M, r=.009, sag=.08): return tube('ln', [tuple(np.array(p) * (1 - t) + np.array(q) * t - np.array((0, 0, sag * 4 * t * (1 - t)))) for t in np.linspace(0, 1, 7)], r, M['rope'], seg=1)
def bollard(x, y, M, h=.42): lathe('bo', [(0, 0), (.10, 0), (.095, h * .6), (.115, h * .72), (.120, h * .92), (.09, h), (0, h)], (x, y, 0), M['wood'], seg=18); tube('br', [(x + .108 * math.cos(a), y + .108 * math.sin(a), .14 + a * .0085) for a in np.linspace(0, 6.28 * 3, 50)], .016, M['rope'], seg=1)
