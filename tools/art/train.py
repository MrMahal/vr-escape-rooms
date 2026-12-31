"""Set pieces for the Midnight Express: carriage shells, windows, dining bays, a stove, mail racks, and the engine's fittings."""
from castle import *; from castle import mesh; from lib import _finish
from palace import backdrop
from ship import tube
import trainart; trainart.make(); G = f'{ASSETS}/gen'
WD, SP, RS = 2.45, 2.12, .74        # half width, where the roof starts, how far it rises


def mats():
    """Finishes shared by the three carriages."""
    return dict(cherry=tex('lacquered_cherry_wood', 1.3, tint=(.33, .125, .062), key='traincherry', nor=.4), dark=tex('fine_grained_wood', 1.3, tint=(.155, .066, .038), key='traindark', nor=.4), maple=tex('fine_grained_wood', 1.1, tint=(.62, .42, .22), key='trainmaple', nor=.35), floor=tex('herringbone_parquet', 1.7, tint=(.36, .22, .13), key='trainfloor', nor=.6), plank=tex('wooden_planks', 1.5, tint=(.40, .27, .16), key='trainplank', nor=.9),
        green=tex('velour_velvet', .7, tint=(.045, .20, .14), key='trainvelvet', nor=.6), cream=flat('traincream', (.80, .73, .58), .5), mail=tex('wooden_planks', 1.4, tint=(.085, .20, .15), key='trainmail', nor=.7), mailc=tex('wooden_planks', 1.4, tint=(.66, .60, .46), key='trainmailc', nor=.7), steelp=tex('metal_plate', 1.3, tint=(.20, .215, .225), key='trainplate', nor=.8), linen=flat('linen', (.84, .81, .74), .8),
        brass=flat('brass', (.80, .52, .18), .22, 1.0), iron=flat('iron', (.045, .047, .052), .42, .8), black=flat('enamelblack', (.012, .013, .016), .24), engine=flat('enginegreen', (.020, .105, .070), .22), red=flat('trainred', (.42, .045, .03), .32), copper=flat('copper', (.80, .36, .20), .26, 1.0), snow=flat('snow', (.80, .86, .95), .85), glow=flat('lampglow', (1, .82, .54), .3, 0, (1, .66, .32), 3.0), sack=tex('hessian_230', .55, tint=(.56, .47, .33), key='trainsack', nor=.9), paper=flat('paper', (.72, .62, .44), .85), kraft=flat('kraft', (.42, .27, .14), .85), coal=flat('coalblack', (.022, .022, .025), .30, .1), glass=flat('paneglass', (.8, .9, 1), .05))


def shell(x0, x1, M, low, high, floor, wins=((), ()), wz=(.95, 1.86), roof=None, ribs=(), rail=.86):
    """One carriage: floor, two sides with windows, and a barrel roof. wins is (north, south): each a list of (centre, width)."""
    slab(x0, x1, -WD, WD, 0, floor); roof = roof or M['cream']; vault('roof', x0, x1, WD, SP, RS, roof, 28)
    for s, W in ((1, wins[0]), (-1, wins[1])):
        H = [(c - w / 2, c + w / 2, *wz) for c, w in W]; wall('y', s * WD, x0, x1, 0, rail, low, face=-s); wall('y', s * WD, x0, x1, rail, SP + .01, high, H, face=-s)
        run('y', s * WD, x0, x1, .07, .14, .035, M['dark'], -s, bevel=.008); run('y', s * WD, x0, x1, rail, .06, .040, M['dark'], -s, bevel=.010); run('y', s * WD, x0, x1, SP - .02, .10, .07, M['dark'], -s, bevel=.014); run('y', s * WD, x0, x1, SP - .085, .018, .055, M['brass'], -s, bevel=.003)
        for c, w in W: window(c, s, w, wz, M)
    for x in ribs: rib(x, WD, SP, RS, .11, .055, M['dark'], 20, foot=0)


def window(c, s, w, wz, M, d=.13):
    """Varnished frame, brass rail, sill with snow on the outside ledge. The game hangs frost on the pane."""
    y = s * WD; z0, z1 = wz; zc, h = (z0 + z1) / 2, z1 - z0
    for q in (-1, 1): box('wj', (.035, d, h), (c + q * (w / 2 + .012), y + s * d / 2, zc), M['dark'], bevel=.004, grain=False); box('wf', (.065, .035, h + .13), (c + q * (w / 2 + .03), y - s * .012, zc), M['cherry'], bevel=.010, grain=False)
    box('wjh', (w + .05, d, .035), (c, y + s * d / 2, z1 + .012), M['dark'], bevel=.004); box('wfh', (w + .13, .035, .065), (c, y - s * .012, z1 + .03), M['cherry'], bevel=.010); box('wsl', (w + .17, .11 + d, .035), (c, y + s * (d / 2 - .055), z0 - .012), M['cherry'], bevel=.010); cyl('wr', .009, w, (c, y + s * .018, z1 - .22), M['brass'], seg=10, rot=(0, 90, 0))
    q = random.Random(int(c * 91 + s * 7)); n = 14; v = []; f = [];
    for i in range(n + 1): x = c - w / 2 + w * i / n; hh = .045 + .035 * q.random() + .03 * math.cos(i / n * math.pi * 2); v += [(x, y + s * (d - .012), z0 + .004), (x, y + s * (d - .02), z0 + hh), (x, y + s * (d + .16), z0 + hh * .7), (x, y + s * (d + .20), z0 - .02)]
    for i in range(n): f += [(i * 4 + j, i * 4 + j + 1, i * 4 + j + 5, i * 4 + j + 4) if s > 0 else (i * 4 + j + 4, i * 4 + j + 5, i * 4 + j + 1, i * 4 + j) for j in range(3)]
    mesh('wsnow', v, f, M['snow'], smooth=60)


def end(x, face, M, mat, hole=None, trim=True):
    """The end of a carriage, with a doorway (half width, height) if there is one."""
    endwall('endw', x, WD, SP, RS, mat, face, holes=[[(-hole[0], 0), (hole[0], 0), (hole[0], hole[1]), (-hole[0], hole[1])][::-1]] if hole else (), n=28)
    if hole and trim:
        w, h = hole
        for q in (-1, 1): box('dj', (.09, .11, h + .02), (x + face * .04, q * (w + .05), h / 2 + .01), M['dark'], bevel=.012, grain=False)
        box('dl', (.11, 2 * w + .28, .13), (x + face * .05, 0, h + .065), M['dark'], bevel=.014); box('dlb', (.115, 2 * w + .02, .014), (x + face * .052, 0, h + .001), M['brass'], bevel=.003)


def link(x0, x1, w, h, M, floor, mat):
    """The covered way between two carriages."""
    slab(x0, x1, -w, w, 0, floor); slab(x0, x1, -w, w, h, M['black'], up=False); wall('y', w, x0, x1, 0, h, mat, face=-1); wall('y', -w, x0, x1, 0, h, mat, face=1); box('lkp', (x1 - x0 - .10, 2 * w - .06, .008), ((x0 + x1) / 2, 0, .004), M['brass'], bevel=.002)


def panels(x0, x1, s, M, z0=.16, z1=.80, step=.62, mat=None):
    """Raised panels along the lower part of a side."""
    n = max(1, round((x1 - x0) / step)); w = (x1 - x0) / n
    for i in range(n): x = x0 + w * (i + .5); box('pn', (w - .10, .016, z1 - z0), (x, s * (WD - .006), (z0 + z1) / 2), mat or M['cherry'], bevel=.007, grain=False); box('pni', (w - .20, .012, z1 - z0 - .10), (x, s * (WD - .016), (z0 + z1) / 2), M['maple'], bevel=.005, grain=False)


def rack(x0, x1, s, M, z=2.02, d=.34):
    """A brass luggage rack over the windows."""
    n = 5; [cyl('rk', .007, x1 - x0, ((x0 + x1) / 2, s * (WD - .05 - d * i / (n - 1)), z), M['brass'], seg=8, rot=(0, 90, 0)) for i in range(n)]; cyl('rkf', .010, x1 - x0, ((x0 + x1) / 2, s * (WD - .05 - d), z + .075), M['brass'], seg=8, rot=(0, 90, 0))
    for x in [x0 + .04, x1 - .04]: tube('rkb', [(x, s * WD, z - .16), (x, s * (WD - .10), z - .06), (x, s * (WD - d - .04), z), (x, s * (WD - d - .05), z + .08)], .008, M['brass'], seg=2); 


def settle(x, s, face, M, L=.98, y0=None):
    """A buttoned velvet dining seat with its back across the carriage. face is +1 if you sit looking east."""
    y = s * (WD - .03 - L / 2); P = [box('st', (.50, L, .12), (x + face * .05, y, .40), M['green'], bevel=.045, grain=False), box('sb', (.52, L - .02, .30), (x + face * .03, y, .19), M['dark'], bevel=.01, grain=False), box('sk', (.13, L, .56), (x - face * .20, y, .72), M['green'], bevel=.05, rot=(0, -face * 5, 0), grain=False)]
    for q in (-1, 1): extrude('se', [(-.31, .02), (.28, .02), (.28, .50), (.14, .60), (-.12, .66), (-.16, 1.03), (-.24, 1.09), (-.34, 1.05)], .035, (x, y + q * (L / 2 + (.024 if q * s > 0 else .016)), 0), M['cherry'], rot=(90, 0, 0 if face > 0 else 180), bevel=.008)
    box('sr', (.085, L + .06, .05), (x - face * .240, y, 1.045), M['cherry'], bevel=.018)
    for i in range(3):
        for j in range(2 + i % 2): sphere('bt', .011, (x - face * (.128 - .006 * i), y + (j - (1 + i % 2) / 2) * .30, .60 + i * .13), M['green'], seg=8)


def table(x, s, M, L=.92, w=.62, lampat=.80, cloth=True, z=.76):
    """A window table on one leg, with a white cloth and a little lamp."""
    y = s * (WD - .02 - L / 2); box('tt', (w, L, .035), (x, y, z - .018), M['cherry'], bevel=.010, grain=False)
    if cloth: box('tc', (w + .02, L - .06, .006), (x, y - s * .02, z + .003), M['linen'], bevel=.002, grain=False); [box('tcf', (.006, L - .06, .15), (x + q * (w / 2 + .012), y - s * .02, z - .072), M['linen'], bevel=.002, grain=False) for q in (-1, 1)]; box('tcf', (w + .024, .006, .15), (x, y - s * (L / 2 - .008), z - .072), M['linen'], bevel=.002)
    lathe('tl', [(0, 0), (.15, 0), (.15, .02), (.05, .05), (.034, .12), (.034, z - .12), (.07, z - .04), (0, z - .04)], (x, y - s * .10, 0), M['brass'], seg=20)
    if lampat: tablelamp((x, s * (WD - .02 - L) + s * lampat, z + .006), M)
    return y


def tablelamp(at, M, h=.30):
    lathe('la', [(0, 0), (.062, 0), (.062, .010), (.018, .030), (.011, .06), (.016, .10), (.009, .15), (.009, h * .66), (0, h * .66)], at, M['brass'], seg=20); lathe('ls', [(.080, h * .52), (.040, h)], at, M['shade'], seg=24, smooth=60); lathe('ls2', [(.082, h * .52), (.082, h * .52 + .010), (.079, h * .52 + .010)], at, M['brass'], seg=24); lamp('POINT', (at[0], at[1], at[2] + h * .72), (1, .70, .40), 4.2, .04)


def dome(x, y, M, r=.17, power=34):
    """A round ceiling lamp in the crown of the roof."""
    z = SP + RS * math.sqrt(max(0, 1 - (y / WD) ** 2)); lathe('dl', [(r + .03, 0), (r + .03, -.03), (r, -.05), (r - .01, -.03)], (x, y, z), M['brass'], seg=32); lathe('dg', [(r, -.035), (r * .86, -.085), (r * .5, -.120), (0, -.13)], (x, y, z), M['glow'], seg=28); lamp('POINT', (x, y, z - .22), (1, .76, .48), power, .12)


def sconce(x, s, z, M, power=9):
    """A brass bracket with two tulip shades."""
    y = s * WD; lathe('sc', [(0, 0), (.05, 0), (.045, .012), (.015, .02), (0, .03)], (x, y, z), M['brass'], seg=18, rot=(90 * s, 0, 0))
    for q in (-1, 1): tube('sca', [(x, y - s * .02, z), (x + q * .05, y - s * .09, z - .03), (x + q * .10, y - s * .10, z + .02)], .007, M['brass'], seg=2); lathe('scg', [(.012, 0), (.030, .02), (.036, .05), (.050, .085)], (x + q * .10, y - s * .10, z + .02), M['glow'], seg=16, smooth=70)
    lamp('POINT', (x, y - s * .16, z + .10), (1, .74, .44), power, .05)


def stove(x, y, M, rot=0):
    """A round iron stove with a glowing door, a flat top for the kettle and a pipe to the roof."""
    P = [lathe('sv', [(0, .10), (.20, .10), (.22, .14), (.185, .18), (.19, .56), (.225, .60), (.235, .64), (.225, .665), (0, .665)], (0, 0, 0), M['iron'], seg=30), box('svd', (.02, .19, .17), (.188, 0, .36), M['iron'], bevel=.01, grain=False), box('svg', (.012, .13, .11), (.196, 0, .36), M['glow'], bevel=0, grain=False), cyl('svk', .010, .05, (.215, .075, .36), M['brass'], seg=10, rot=(0, 90, 0))]
    for i in range(3): P.append(box('svb', (.014, .012, .12), (.204, (i - 1) * .035, .36), M['iron'], bevel=.002, grain=False))
    for i in range(4): a = i * math.pi / 2 + .78; P.append(tube('svl', [(.17 * math.cos(a), .17 * math.sin(a), .13), (.23 * math.cos(a), .23 * math.sin(a), .07), (.22 * math.cos(a), .22 * math.sin(a), 0)], .015, M['iron'], seg=2))
    P.append(lathe('svr', [(.228, .652), (.245, .652), (.245, .672), (.228, .672)], (0, 0, 0), M['brass'], seg=30)); o = join('stove', P, 'static'); o.location = (x, y, 0); o.rotation_euler = (0, 0, rad(rot)); lathe('svp', [(0, 0), (.055, 0), (.055, 2.2), (0, 2.2)], (x - .12 * math.cos(rad(rot)), y - .12 * math.sin(rad(rot)), .66), M['iron'], seg=18)
    a = rad(rot); lamp('POINT', (x + .32 * math.cos(a), y + .32 * math.sin(a), .36), (1, .42, .12), 9, .08)


def pigeon(name, y0, y1, z0, z1, nx, nz, M, at, d=.30, seed=1, kind='static', fill=.75, x=0):
    """A rack of pigeonholes with letters poking out. It stands across the carriage with its front toward +x."""
    q = random.Random(seed); w, h = (y1 - y0) / nx, (z1 - z0) / nz; P = [box('pb', (.02, y1 - y0, z1 - z0), (-d + .01, (y0 + y1) / 2, (z0 + z1) / 2), M['dark'], kind, bevel=0, grain=False)]
    for i in range(nx + 1): P.append(box('pv', (d, .018, z1 - z0 + .018), (-d / 2, y0 + w * i, (z0 + z1) / 2), M['maple'], kind, bevel=.003, grain=False))
    for j in range(nz + 1): P.append(box('ph', (d, y1 - y0, .018), (-d / 2, (y0 + y1) / 2, z0 + h * j), M['maple'], kind, bevel=.003, grain=False))
    C = [M['paper'], M['linen'], M['paper'], M['blue'], M['pink']]
    for i in range(nx):
        for j in range(nz):
            if q.random() > fill: continue
            n = q.randint(1, 5); a = q.uniform(-14, 14); zz = z0 + h * j + .010
            if q.random() < .6: [P.append(box('lt', (.17, .004, min(h - .04, q.uniform(.085, .125))), (-d * .5 + q.uniform(-.01, .06), y0 + w * (i + .5) + (k - n / 2) * .011, zz + .05), q.choice(C), kind, bevel=0, rot=(a, 0, 0), grain=False)) for k in range(n)]
            else: [P.append(box('lt', (.18, min(w - .05, .15), .006), (-d * .5 + q.uniform(-.01, .05), y0 + w * (i + .5), zz + .004 + k * .0065), q.choice(C), kind, bevel=0, rot=(0, 0, q.uniform(-6, 6)), grain=False)) for k in range(n + 2)]
    o = join(name, P, kind); set_origin(o, (0, 0, 0)); o.location = at; return o


def parcel(at, size, M, rot=0, seed=1):
    """A brown paper parcel tied with string."""
    w, d, h = size; P = [box('pc', size, (0, 0, h / 2), M['kraft'], bevel=.008, grain=False), box('ps', (w + .004, .008, h + .004), (0, 0, h / 2), M['red'], bevel=0, grain=False), box('ps', (.008, d + .004, h + .004), (w * .08, 0, h / 2), M['red'], bevel=0, grain=False)]
    for q in (-1, 1): P.append(tube('pb', [(w * .08, 0, h + .004), (w * .08 + q * .03, .02, h + .022), (w * .08 + q * .045, 0, h + .010), (w * .08, 0, h + .004)], .0035, M['red'], seg=1))
    o = join('parcel', P, 'static'); o.location = at; o.rotation_euler = (0, 0, rad(rot)); return o
