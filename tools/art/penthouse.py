"""Set pieces for the Luxury Apartment: tall windows over the city, fluted walnut, a marble island, a piano, a wall of wine and a wall of shoes."""
from palace import *; from palace import _finish
from castle import mesh
from ship import tube
import penart; penart.make(); G = f'{ASSETS}/gen'
W3 = 3.0                                                    # half the width of every room
AX = lambda axis, pos, face, d, a, z: (pos + face * d, a, z) if axis == 'x' else (a, pos + face * d, z)
SZ = lambda axis, d, w, h: (d, w, h) if axis == 'x' else (w, d, h)
ROT = lambda axis, face: (0, 0, {('y', -1): 0, ('y', 1): 180, ('x', 1): 90, ('x', -1): -90}[(axis, face)])


def mats():
    """Finishes shared by the three rooms."""
    return dict(walnut=tex('black_walnut_veneer_01', 1.1, tint=(.40, .235, .135), key='penwalnut', nor=.4), dark=tex('black_walnut_veneer_01', 1.1, tint=(.165, .105, .070), key='pendark', nor=.4), oak=tex('white_oak_veneer', 1.2, tint=(.62, .48, .33), key='penoak', nor=.4), floor=tex('herringbone_parquet', 1.9, tint=(.42, .29, .185), key='penfloor', nor=.45), marble=tex('genmarble', 2.2, tint=(.90, .88, .85), key='penmarble', nor=0), noir=flat('pennoir', (.016, .030, .028), .10), plaster=flat('penplaster', (.66, .60, .52), .85), drape=flat('pendrape', (.70, .64, .55), .9), ceil=flat('penceil', (.80, .76, .70), .9),
        boucle=tex('wool_boucle', .5, tint=(.80, .75, .66), key='penboucle', nor=.9), teal=tex('velour_velvet', .7, tint=(.040, .165, .175), key='penvelvet', nor=.6), rust=tex('velour_velvet', .7, tint=(.52, .17, .075), key='penrust', nor=.6), navy=flat('pennavy', (.022, .036, .070), .75), leather=tex('brown_leather', .6, tint=(.40, .20, .10), key='penleather', nor=.8), terrace=tex('large_floor_tiles_02', 1.6, tint=(.40, .39, .38), key='penterrace', nor=.7) if os.path.exists(f'{ASSETS}/tex/large_floor_tiles_02_diff.jpg') else flat('penterrace', (.20, .19, .19), .7),
        brass=flat('brass', (.80, .54, .22), .20, 1.0), steel=flat('pensteel', (.60, .61, .63), .24, 1.0), black=flat('penblack', (.014, .014, .016), .28), iron=flat('iron', (.040, .040, .044), .40, .7), copper=flat('copper', (.82, .38, .21), .20, 1.0), lacquer=flat('lacquer', (.085, .083, .095), .14, .9), ivory=flat('ivory', (.86, .83, .75), .25), glow=flat('lampglow', (1, .84, .60), .3, 0, (1, .72, .42), 3.2), cove=flat('coveglow', (1, .80, .54), .4, 0, (1, .70, .40), 2.2), shade=flat('penshade', (.90, .80, .62), .8, 0, (1, .72, .44), .9), mirror=flat('mirror', (.90, .91, .92), .03, 1.0), glass=flat('paneglass', (.8, .9, 1), .05), hedge=tex('moss_ground', .7, tint=(.10, .20, .085), key='penhedge', nor=1.0) if os.path.exists(f'{ASSETS}/tex/moss_ground_diff.jpg') else flat('penhedge', (.028, .070, .030), .9), paper=flat('paper', (.80, .76, .66), .85), crystal=flat('crystal', (.78, .88, .98), .04, .0))


def room(x0, x1, H, M, walls, floor=None, wins=(), wz=(.44, 2.62)):
    """Floor, ceiling with a glowing recess, and four walls. walls gives the finish for (north, south, east, west); None leaves it out. wins are the (centre, width) of windows in the south wall."""
    n, s, e, w = walls; slab(x0, x1, -W3, W3, 0, floor or M['floor']); slab(x0, x1, -W3, W3, H, M['ceil'], up=False)
    holes = [(c - k / 2, c + k / 2, *wz) for c, k in wins]
    if n: wall('y', W3, x0, x1, 0, H, n, face=-1)
    if s: wall('y', -W3, x0, x1, 0, H, s, holes, face=1)
    if e: wall('x', x1, -W3, W3, 0, H, e, face=-1)
    if w: wall('x', x0, -W3, W3, 0, H, w, face=1)
    # a dropped edge all round with light washing up behind it
    d, z = .30, H - .17
    for q in (-1, 1): box('cv', (x1 - x0, d, .10), ((x0 + x1) / 2, q * (W3 - d / 2), z), M['ceil'], bevel=.006); box('cv', (d, 2 * W3 - 2 * d, .10), ((x0 if q < 0 else x1) - q * d / 2, 0, z), M['ceil'], bevel=.006, grain=False)
    for q in (-1, 1): box('cg', (x1 - x0 - 2 * d - .04, .02, .018), ((x0 + x1) / 2, q * (W3 - d - .012), z + .055), M['cove'], bevel=0); box('cg', (.02, 2 * W3 - 2 * d - .04, .018), ((x0 if q < 0 else x1) - q * (d + .012), 0, z + .055), M['cove'], bevel=0, grain=False)
    for c, k in wins: window(c, k, wz, M)


def skirt(axis, pos, a0, a1, M, face, gaps=(), mat=None): run(axis, pos, a0, a1, .05, .10, .018, mat or M['dark'], face, .004, gaps); run(axis, pos, a0, a1, .106, .010, .020, M['brass'], face, .002, gaps)


def window(c, w, wz, M, n=None):
    """A floor-to-ceiling window in slim black metal, with a marble ledge you'd sit on, so nobody ends up with their toes at the edge."""
    z0, z1 = wz; n = n or max(1, round(w / 1.15)); y = -W3; h = z1 - z0; zc = (z0 + z1) / 2
    for q in (-1, 1): box('wj', (.05, .16, h + .10), (c + q * (w / 2 + .012), y - .05, zc), M['black'], bevel=.004, grain=False); box('wj', (w + .10, .16, .05), (c, y - .05, zc + q * (h / 2 + .012)), M['black'], bevel=.004)
    for i in range(1, n): box('wm', (.032, .07, h), (c - w / 2 + w * i / n, y - .05, zc), M['black'], bevel=.004, grain=False)
    box('wl', (w + .30, .42, .06), (c, y + .20, z0 - .06), M['marble'], bevel=.010); box('wlb', (w + .22, .36, z0 - .09), (c, y + .18, (z0 - .09) / 2), M['walnut'], bevel=.006); box('wlg', (w + .22, .012, .012), (c, y + .366, z0 - .12), M['brass'], bevel=.002)
    for q in (-1, 1):
        k = 9; [cyl('cu', .030, H_CUR(z1), (c + q * (w / 2 + .10 - .038 * i), y + .075 + .014 * (i % 2), H_CUR(z1) / 2 + .02), M['drape'], seg=10) for i in range(k)]


def H_CUR(z1): return z1 + .06


def balcony(x0, x1, M, d=1.7):
    """The balcony outside the south windows. Its hedge hides the drop."""
    slab(x0, x1, -W3 - d, -W3, -.04, M['terrace']); box('bp', (x1 - x0, .42, .74), ((x0 + x1) / 2, -W3 - d + .05, .33), M['noir'], bevel=.012); r = random.Random(int(x0 * 7)); n = int((x1 - x0) / .30)
    for i in range(n): x = x0 + (i + .5) * (x1 - x0) / n; sphere('bh', .20, (x + r.uniform(-.03, .03), -W3 - d + .05 + r.uniform(-.03, .03), .80 + r.uniform(-.02, .05)), M['hedge'], seg=9, scale=(1.05, .95, .92 + r.uniform(-.1, .12)))
    for i in range(max(2, n // 6)): x = x0 + (i + .5) * (x1 - x0) / max(2, n // 6); box('bg', (.30, .02, .02), (x, -W3 - d + .27, .62), M['cove'], bevel=0)


def flutes(axis, pos, a0, a1, z0, z1, M, face, mat=None, step=.075, gaps=()):
    """Fluted panelling: a row of slim half-round staves."""
    mat = mat or M['walnut']; n = max(1, round((a1 - a0) / step)); s = (a1 - a0) / n
    P = [(.5 * s * .92 * math.sin(t), .5 * s * .62 * math.cos(t)) for t in [math.pi * (k / 6 - .5) for k in range(7)]]
    for i in range(n):
        a = a0 + (i + .5) * s
        if any(g0 - s * .4 < a < g1 + s * .4 for g0, g1 in gaps): continue
        o = [(a + u, pos + face * w) if axis == 'y' else (pos + face * w, a + u) for u, w in P]
        v = [(x, y, z0) for x, y in o] + [(x, y, z1) for x, y in o]; k = len(P); f = [(j, j + 1, k + j + 1, k + j) for j in range(k - 1)]
        if (axis == 'y') == (face > 0): f = [q[::-1] for q in f]
        mesh('fl', v, f, mat, smooth=60)


def link(x0, x1, w, h, M):
    """The short way through between two rooms."""
    slab(x0, x1, -w, w, 0, M['noir']); slab(x0, x1, -w, w, h, M['black'], up=False); wall('y', w, x0, x1, 0, h, M['walnut'], face=-1); wall('y', -w, x0, x1, 0, h, M['walnut'], face=1); box('lkg', (x1 - x0 - .06, .014, .014), ((x0 + x1) / 2, w - .010, h - .16), M['cove'], bevel=0); box('lkg', (x1 - x0 - .06, .014, .014), ((x0 + x1) / 2, -w + .010, h - .16), M['cove'], bevel=0)


def surround(x, face, w, h, M, mat=None):
    """The lining of a doorway in an x wall."""
    for q in (-1, 1): box('dj', (.06, .07, h + .07), (x + face * .02, q * (w + .034), (h + .07) / 2), mat or M['brass'], bevel=.006, grain=False)
    box('dl', (.06, 2 * w + .14, .07), (x + face * .02, 0, h + .034), mat or M['brass'], bevel=.006)


def canvas(axis, pos, a, z, w, h, mat, M, face, light=0):
    """A big canvas in a thin black tray frame."""
    for q in (-1, 1): box('cf', SZ(axis, .045, .018, h + .036), AX(axis, pos, face, .0225, a + q * (w / 2 + .009), z), M['black'], bevel=.003, grain=False); box('cf', SZ(axis, .045, w, .018), AX(axis, pos, face, .0225, a, z + q * (h / 2 + .009)), M['black'], bevel=.003)
    box('cb', SZ(axis, .028, w, h), AX(axis, pos, face, .014, a, z), M['black'], bevel=0, grain=False); plane('art', w, h, AX(axis, pos, face, .0295, a, z), mat, rot=ROT(axis, face))
    if light: cyl('pl', .014, w * .55, AX(axis, pos, face, .17, a, z + h / 2 + .13), M['brass'], seg=12, rot=(90, 0, 0) if axis == 'x' else (0, 90, 0)); tube('plb', [AX(axis, pos, face, 0, a, z + h / 2 + .06), AX(axis, pos, face, .10, a, z + h / 2 + .13), AX(axis, pos, face, .17, a, z + h / 2 + .13)], .006, M['brass'], seg=2); lamp('AREA', AX(axis, pos, face, .20, a, z + h / 2 + .10), (1, .82, .58), light, w * .8, (24 * -face, 0, 0) if axis == 'y' else (0, 24 * face, 0), .06)


def globe(at, r, L, M, power=5, col=(1, .74, .46)):
    """A glowing glass ball on a brass stem from the ceiling."""
    x, y, z = at; cyl('gs', .007, L, (x, y, z - L / 2), M['brass'], seg=8); lathe('gc', [(0, 0), (.055, 0), (.055, -.018), (0, -.018)], (x, y, z), M['brass'], seg=20); zz = z - L; lathe('gk', [(.0, .0), (.022, 0), (.030, -.05), (.0, -.05)], (x, y, zz + .02), M['brass'], seg=16); sphere('gg', r, (x, y, zz - r - .02), M['glow'], seg=22)
    if power: lamp('POINT', (x, y, zz - r * 2 - .12), col, power, r)


def spots(P, M, z, power=6):
    """Little recessed ceiling lights."""
    for x, y in P: lathe('sp', [(.034, -.001), (.050, -.001), (.050, -.007), (.034, -.007)], (x, y, z), M['brass'], seg=20); lathe('spg', [(0, -.003), (.034, -.003)], (x, y, z), M['glow'], seg=16); lamp('AREA', (x, y, z - .02), (1, .80, .56), power, .10, (0, 0, 0))


def piano(at, rot, M):
    """A baby grand, lid up, keys out."""
    T = Matrix.Translation(at) @ Matrix.Rotation(rad(rot), 4, 'Z'); P = []
    C = [(-.74, 0), (.74, 0), (.74, .62), (.71, .86), (.60, 1.02), (.42, 1.12), (.26, 1.22), (.12, 1.38), (-.04, 1.52), (-.24, 1.60), (-.46, 1.60), (-.63, 1.52), (-.72, 1.38), (-.74, 1.2)]
    P.append(extrude('pb', C, .26, (0, 0, .70 + .13), M['lacquer'], bevel=.010)); inn = [(x * .93, .06 + y * .92) for x, y in C if y > .01]; inn = [(-.69, .30), (.69, .30)] + [p for p in inn if p[1] > .34]; P.append(extrude('pi', inn, .012, (0, 0, .966), M['brass'], bevel=0))
    for i in range(26): x = -.60 + i * .044; y1 = next((1.44 - max(0, x + .30) * 1.15 for _ in (0,))); P.append(cyl('ps', .0022, max(.1, y1 - .42), (x, .40 + (y1 - .42) / 2, .982), M['steel'], seg=5, rot=(90, 0, 0)))
    P.append(box('pk', (1.36, .20, .05), (0, -.10, .70), M['lacquer'], bevel=.008)); P.append(box('pkf', (1.24, .15, .012), (0, -.105, .733), M['ivory'], bevel=.002, grain=False)); [P.append(box('pkc', (.10, .20, .10), (q * .69, -.10, .75), M['lacquer'], bevel=.014, grain=False)) for q in (-1, 1)]
    for i in range(1, 52): P.append(box('pkg', (.0016, .15, .0135), (-.62 + i * 1.24 / 52, -.105, .733), M['black'], bevel=0, grain=False))
    for i in range(51):
        if (i + 2) % 7 in (0, 1, 3, 4, 5): P.append(box('pkb', (.012, .092, .016), (-.62 + (i + 1) * 1.24 / 52, -.076, .746), M['black'], bevel=.003, grain=False))
    P.append(box('pd', (1.0, .02, .24), (0, .14, 1.10), M['lacquer'], bevel=.006, rot=(-14, 0, 0))); L = extrude('pl', C, .018, (0, 0, 0), M['lacquer'], bevel=.004); L.matrix_world = Matrix.Translation((-.74, 0, .975)) @ Matrix.Rotation(rad(-38), 4, 'Y') @ Matrix.Translation((.74, 0, 0)) @ L.matrix_world; P.append(L); P.append(cyl('pr', .008, .70, (.44, .52, 1.29), M['brass'], seg=8, rot=(0, -8, 0)))
    for x, y in ((-.60, .12), (.60, .12), (-.36, 1.34)): P.append(lathe('pg', [(0, .03), (.026, .03), (.030, .10), (.052, .56), (.062, .64), (.062, .71), (0, .71)], (x, y, 0), M['lacquer'], seg=16)); P.append(lathe('pw', [(0, 0), (.028, 0), (.028, .045), (0, .045)], (x, y, 0), M['brass'], seg=14))
    P.append(box('py', (.20, .03, .50), (0, .16, .46), M['lacquer'], bevel=.006, grain=False)); [P.append(box('pp', (.026, .10, .010), (q * .055, .08, .055), M['brass'], bevel=.003, grain=False)) for q in (-1, 0, 1)]; P.append(box('ppb', (.22, .05, .16), (0, .15, .14), M['lacquer'], bevel=.006, grain=False))
    o = join('piano', P); o.matrix_world = T @ o.matrix_world; B = [box('bs', (.74, .34, .09), (0, -.62, .46), M['teal'], bevel=.024, grain=False), box('bf', (.72, .32, .05), (0, -.62, .40), M['lacquer'], bevel=.006)] + [box('bl', (.05, .05, .38), (q * .31, -.62 + e * .12, .19), M['lacquer'], bevel=.005, grain=False) for q in (-1, 1) for e in (-1, 1)]; b = join('stool', B); b.matrix_world = T @ b.matrix_world; return o


def bottle(at, rot, mat, cap, s=1.0, kind='static'): return [lathe('bo', [(0, 0), (.037 * s, 0), (.038 * s, .004), (.038 * s, .19 * s), (.030 * s, .215 * s), (.0145 * s, .235 * s), (.0145 * s, .285 * s), (0, .285 * s)], at, mat, kind, seg=12, rot=rot, smooth=50), lathe('bc', [(.0152 * s, .245 * s), (.0158 * s, .247 * s), (.0158 * s, .290 * s), (0, .290 * s)], at, cap, kind, seg=10, rot=rot, smooth=50)]


def winerack(x, a0, a1, z0, z1, M, face, kind='static', seed=1, sx=.125, sz=.125):
    """A wall of bottles lying neck out, resting in brass-edged pigeonholes. x is the back of the rack."""
    r = random.Random(seed); d = .20; n = max(1, round((a1 - a0) / sx)); m = max(1, round((z1 - z0) / sz)); u, w = (a1 - a0) / n, (z1 - z0) / m; P = [box('wb', (.02, a1 - a0, z1 - z0), (x + face * .01, (a0 + a1) / 2, (z0 + z1) / 2), M['dark'], kind, bevel=0, grain=False)]
    for i in range(n + 1): P.append(box('wv', (d, .014, z1 - z0), (x + face * d / 2, a0 + i * u, (z0 + z1) / 2), M['walnut'], kind, bevel=.002, grain=False))
    for j in range(m + 1): P.append(box('wh', (d, a1 - a0, .014), (x + face * d / 2, (a0 + a1) / 2, z0 + j * w), M['walnut'], kind, bevel=.002, grain=False)); P.append(box('wt', (.006, a1 - a0, .016), (x + face * (d + .002), (a0 + a1) / 2, z0 + j * w), M['brass'], kind, bevel=0))
    G_ = [flat('winegreen', (.010, .045, .020), .10), flat('winered', (.055, .006, .010), .10), flat('wineamber', (.16, .070, .010), .10)]; C_ = [M['brass'], flat('capred', (.40, .02, .03), .35), M['black'], flat('capwhite', (.72, .70, .66), .4)]
    for i in range(n):
        for j in range(m):
            if r.random() < .10: continue
            P += bottle((x + face * .022, a0 + (i + .5) * u, z0 + j * w + .007 + .0385), (0, 90 * face, 0), G_[r.choice((0, 0, 1, 1, 2))], C_[r.randrange(4)], .98, kind)
    return P


def shelfbox(x0, x1, y, z0, z1, d, M, n, mat=None):
    """A lit set of open shelves standing against the north wall."""
    mat = mat or M['walnut']; [box('sv', (.03, d, z1 - z0), (x, y - d / 2, (z0 + z1) / 2), mat, bevel=.003, grain=False) for x in (x0, x1)]; box('sbk', (x1 - x0, .014, z1 - z0), ((x0 + x1) / 2, y - .007, (z0 + z1) / 2), M['navy'], bevel=0)
    for i in range(n + 1): z = z0 + (z1 - z0) * i / n; box('ss', (x1 - x0 - .03, d - .004, .026), ((x0 + x1) / 2, y - d / 2, z), mat, bevel=.003); 
    for i in range(1, n + 1): z = z0 + (z1 - z0) * i / n; box('sg', (x1 - x0 - .08, .010, .008), ((x0 + x1) / 2, y - d + .02, z - .018), M['cove'], bevel=0)
