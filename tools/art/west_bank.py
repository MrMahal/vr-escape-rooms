"""Wild West Bank, section 1: Miss Hart's banking hall, with the town at sundown outside and wild horses painted across a pair of doors."""
from west import *
random.seed(141); reset(); X0, X1, W, H = -3.5, 3.5, W3, 3.05; M = mats(); wood, oak, gold = M['wood'], M['oak'], M['gold']; OW, OH, PW = .62, 2.36, .69
slab(X0, X1, -W, W, 0, M['floor']); tinned(X0, X1, W, H, M)
box('rgb', (1.66, 2.48, .008), (-.72, .12, .004), M['cloth'], bevel=.002, grain=False); plane('rg', 1.64, 2.46, (-.72, .12, .0100), M['rug'], rot=(-90, 0, 0))
# south: two tall windows on the street
WZ = (.95, 2.35); WX = ((.55, 1.55), (1.75, 2.75)); papered('y', -W, X0, X1, H, M, 1, holes=[(a, b, *WZ) for a, b in WX])
for a, b in WX: sash(a, b, *WZ, -W, M, 1)
box('wt', (7.4, .42, .05), (0, -W - .212, .92), M['block'], bevel=.006); slab(X0 - .2, X1 + .8, -4.95, -W - .16, -.10, M['plank']); box('bwe', (8.2, .05, .22), (.1, -4.97, -.215), M['plank'], bevel=.006)
for x in (-.6, 2.15, 4.2): cyl('hp', .050, 1.10, (x, -4.72, .43), M['plank'], seg=12); sphere('hq', .058, (x, -4.72, .99), M['plank'], seg=12)
cyl('hr', .042, 5.4, (1.9, -4.72, .78), M['plank'], seg=12, rot=(0, 90, 0))
board('y', -W, -1.35, 1.60, 1.48, 1.48, M, 1); empty('corral', (-1.35, -W + .0625, 1.60), (0, 0, 180))
# north: the tally board, then the counter and its cage
papered('y', W, X0, X1, H, M, -1); board('y', W, -1.25, 1.60, 1.80, 1.18, M, -1); empty('brands', (-1.25, W - .0625, 1.60)); wallclock('y', W, -2.95, 1.98, M, -1, .19)
CX0, CY0, CY1, CZ = .36, 1.99, 2.46, 1.06; box('ct', (X1 - CX0 + .03, CY1 - CY0 + .08, .050), ((X1 + CX0 - .03) / 2, (CY0 + CY1) / 2, CZ - .025), oak, bevel=.012); box('cb', (X1 - CX0 - .04, CY1 - CY0 - .06, CZ - .05), ((X1 + CX0 + .04) / 2, (CY0 + CY1) / 2, (CZ - .05) / 2), wood, bevel=.004)
CF = CY0 + .03; run('y', CF, CX0 + .04, X1, .07, .14, .030, wood, -1, .008); run('y', CF, CX0 + .04, X1, CZ - .085, .07, .026, wood, -1, .008)
for i in range(5): x = CX0 + .04 + (X1 - CX0 - .04) * (i + .5) / 5; w = (X1 - CX0 - .04) / 5; box('cp', (w - .13, .018, .62), (x, CF - .009, .54), oak, bevel=.006, grain=False); box('cq', (w - .25, .018, .50), (x, CF - .024, .54), wood, bevel=.010, grain=False)
for i in range(6): x = CX0 + .07 + (X1 - CX0 - .14) * i / 5; box('cs', (.075, .034, CZ - .05), (x, CF - .017, (CZ - .05) / 2), wood, bevel=.006, grain=False)
cyl('cr', .019, X1 - CX0 - .10, ((X1 + CX0) / 2, CF - .135, .165), gold, seg=14, rot=(0, 90, 0)); [(cyl('cr', .010, .12, (CX0 + .25 + i * .88, CF - .075, .165), gold, seg=10, rot=(90, 0, 0)), sphere('cr', .026, (CX0 + .25 + i * .88, CF - .135, .165), gold, seg=14)) for i in range(4)]; sphere('cr', .028, (CX0 + .04, CF - .135, .165), gold, seg=14)
GY, GT = CY0 + .17, 2.02; WN = ((.92, 1.42), (2.16, 2.66))      # the brass cage, with two little arches to be served through
def bar(x, a, b, r=.0062): cyl('gb', r, b - a, (x, GY, (a + b) / 2), gold, seg=8)
for i in range(38):
    x = CX0 + .07 + i * (X1 - CX0 - .10) / 37.5; q = next((k for k in WN if k[0] - .02 < x < k[1] + .02), None)
    if q is None: bar(x, CZ, GT)
    else: m_ = (q[0] + q[1]) / 2; bar(x, CZ + .34 + .25 * math.sqrt(max(0, 1 - ((x - m_) / .262) ** 2)), GT)
for a, b in WN: m_ = (a + b) / 2; tube('ga', [(m_ + .25 * math.cos(t) * 1.02, GY, CZ + (.34 + .25 * math.sin(t))) for t in np.linspace(0, math.pi, 13)], .010, gold, seg=3); [bar(x, CZ, CZ + .345, .010) for x in (m_ - .255, m_ + .255)]; box('gs', (.40, .024, .10), (m_, GY - .014, CZ + .715), wood, bevel=.005, grain=False); box('gp', (.34, .004, .060), (m_, GY - .028, CZ + .715), gold, bevel=.001, grain=False); lathe('gd', [(0, .006), (.085, .010), (.100, .016), (.104, .012), (.085, .004), (0, 0)][::-1], (m_, CY0 + .10, CZ + .0005), gold, seg=30)
for z, r in ((CZ + .012, .012), (GT - .13, .008), (GT, .012)):
    for a, b in ([(CX0 + .05, X1)] if z > CZ + .1 else [(CX0 + .05, WN[0][0]), (WN[0][1], WN[1][0]), (WN[1][1], X1)]): cyl('gh', r, b - a, ((a + b) / 2, GY, z), gold, seg=10, rot=(0, 90, 0))
n_ = 30
for i in range(n_): x = CX0 + .09 + (X1 - CX0 - .16) * i / (n_ - 1); lathe('gr', [(.030, -.004), (.040, -.004), (.040, .004), (.030, .004), (.030, -.004)], (x, GY, GT - .065), gold, seg=14, rot=(90, 0, 0))
for x in (CX0 + .05, 1.79, X1 - .04): box('gt', (.070, .070, GT - CZ + .03), (x, GY, (GT + CZ) / 2 + .015), wood, bevel=.008, grain=False); lathe('gk', [(0, 0), (.034, 0), (.022, .016), (.036, .040), (.030, .066), (0, .078)], (x, GY, GT + .125), gold, seg=18)
box('gc', (X1 - CX0 + .01, .095, .085), ((X1 + CX0) / 2, GY, GT + .060), wood, bevel=.012, grain=False); run('y', GY - .047, CX0, X1, GT + .085, .026, .022, gold, -1, .004)
box('sb', (.05, W - CY1 + .02, .92), (CX0 + .065, (W + CY1) / 2, .50), wood, bevel=.006); box('sc', (.075, W - CY1 + .02, .05), (CX0 + .065, (W + CY1) / 2, .98), oak, bevel=.010)      # the clerk's little gate
# behind the cage: pigeonholes stuffed with paper, the till, money
PX0, PX1, PZ0, PZ1, PD = 1.92, 3.42, 1.30, 2.44, .24; PY = W - PD; nx, nz = 9, 6; box('pb', (PX1 - PX0, .014, PZ1 - PZ0), ((PX0 + PX1) / 2, W - .010, (PZ0 + PZ1) / 2), wood, bevel=0, grain=False); box('pt', (PX1 - PX0 + .06, PD + .04, .035), ((PX0 + PX1) / 2, W - PD / 2 - .02, PZ1 + .018), oak, bevel=.008)
for i in range(nx + 1): box('pv', (.016, PD, PZ1 - PZ0), (PX0 + (PX1 - PX0) * i / nx, W - PD / 2, (PZ0 + PZ1) / 2), oak, bevel=.002, grain=False)
for j in range(nz + 1): box('ph', (PX1 - PX0 + .016, PD - .004, .016), ((PX0 + PX1) / 2, W - PD / 2, PZ0 + (PZ1 - PZ0) * j / nz), oak, bevel=.002, grain=False)
r = random.Random(7); tones = [flat('wespap%d' % i, c, .9) for i, c in enumerate(((.80, .68, .46), (.86, .78, .60), (.62, .47, .28), (.46, .15, .09)))]
for i in range(nx):
    for j in range(nz):
        x, z = PX0 + (PX1 - PX0) * (i + .5) / nx, PZ0 + (PZ1 - PZ0) * j / nz + .0085; k = r.random()
        if k < .42: [cyl('pr', .020, .20, (x + u, W - .135 + r.uniform(-.02, .01), z + .0205 + v), tones[r.randrange(3)], seg=12, rot=(90, 0, 0)) for u, v in ((-.040, 0), (.002, 0), (.044, 0), (-.019, .036), (.023, .036))[:r.randrange(2, 6)]]
        elif k < .86: h_ = r.uniform(.02, .11); [box('pe', (.118, .18, h_ / 3 - .002), (x + r.uniform(-.006, .006), W - .125, z + h_ * (q + .5) / 3), tones[r.randrange(4)], bevel=0, rot=(0, 0, r.uniform(-3, 3)), grain=False) for q in range(3)]
box('bt', (2.94, .42, .035), (2.02, W - .22, .80), oak, bevel=.008); box('bb', (2.90, .36, .78), (2.02, W - .19, .39), wood, bevel=.004); [box('bd', (.62, .014, .28), (.96 + i * .71, W - .376, .58), oak, bevel=.005, grain=False) for i in range(4)]; [sphere('bk', .015, (.96 + i * .71, W - .392, .58), gold, seg=12) for i in range(4)]
register(1.14, W - .27, .8175, 0, M); bars(1.72, W - .22, .8175, 90, 1, 1, 4, M, 2)
for i, (x, y, s) in enumerate(((2.10, W - .24, 1.0), (2.36, W - .20, .86), (2.28, W - .36, .70), (3.12, W - .24, .95))): sack((x, y, .8175), M, .34 * s, .135 * s, 3 + i)
notice(3, 'y', W, 1.14, 1.90, M, -1, .44)
# north-west corner: the old safe, with a cactus on top
strongbox(-3.05, W - .42, 0, M); cactus(-3.12, W - .40, 1.16, M, .78); coil((-2.80, W - .52, 1.16), .11, M, 4, 2, .012)
# west: the mural, whose middle is a pair of doors
papered('x', X0, -W, W, H, M, 1, gaps=[(-PW, PW, OH)], bare=[(-1.82, 1.82)]); MX = X0 + .030; MW, MH0, MH1 = 1.72, .16, 2.36; uv = lambda a: (a + MW) / (2 * MW)
def painted(name, a, b, kind='static', x0=X0 + .001):
    g = [box(name + 'b', (MX - x0, b - a, MH1 - .006), ((x0 + MX) / 2, (a + b) / 2, MH1 / 2 + .001), M['plank'], kind, bevel=.0015, grain=False), plane(name, b - a - .002, MH1 - MH0 - .006, (MX + .0020, (a + b) / 2, (MH0 + MH1) / 2), M['mural'], kind, rot=(0, 0, 90), uv=(uv(a + .001), 0, uv(b - .001), 1)), box(name + 's', (.020, b - a, MH0 - .008), (MX + .010, (a + b) / 2, MH0 / 2), wood, kind, bevel=.004, grain=False)]; return g
painted('mu', -MW, -OW - .0015); painted('mu', OW + .0015, MW)
for k, q in ((0, 1), (1, -1)):
    a, b = sorted((q * .0015, q * (OW - .0015))); D = painted('lf', a, b, 'move', X0 - .020); D += [box('lh', (.030, .010, .10), (X0 - .006, q * (OW - .006), z), gold, 'move', bevel=.002, grain=False) for z in (.34, 1.20, 2.06)]; o = join(f'leaf{k}', D, 'move', (X0, q * OW, 0))
for q in (-1, 1): box('mf', (.060, .11, MH1 + .002), (X0 + .030, q * (MW + .055), MH1 / 2), wood, bevel=.010); box('mg', (.066, .016, MH1 - MH0), (X0 + .033, q * (MW + .006), (MH0 + MH1) / 2), gold, bevel=.003, grain=False)
box('mt', (.066, 2 * MW + .28, .13), (X0 + .033, 0, MH1 + .066), wood, bevel=.012); box('mu2', (.085, 2 * MW + .36, .030), (X0 + .042, 0, MH1 + .142), wood, bevel=.008); box('mg', (.071, 2 * MW, .014), (X0 + .0355, 0, MH1 + .0062), gold, bevel=.003, grain=False)
for q in (-1, 1): wall('y', q * PW, X0 - .70, X0, 0, OH, M['paper'], face=-q); run('y', q * PW, X0 - .70, X0 - .03, .07, .14, .016, wood, -q, .004)
slab(X0 - .70, X0, -PW, PW, OH, M['plaster'], up=False); slab(X0 - .70, X0, -PW, PW, 0, M['floor']); box('ps', (.10, 2 * OW, .008), (X0 - .02, 0, .004), gold, bevel=.003, grain=False)
# east: the front door, with the evening behind its glass
papered('x', X1, -W, W, H, M, -1, bare=[(-.75, .75)]); dusk = flat('wesdusk', (.9, .42, .22), .5, 0, (1, .46, .20), 1.15)
box('df', (.060, 1.52, 2.34), (X1 - .030, 0, 1.17), wood, bevel=.012); box('dh', (.10, 1.66, .07), (X1 - .050, 0, 2.375), wood, bevel=.012)
for q in (-1, 1):
    y = q * .325; box('dl', (.034, .640, 2.14), (X1 - .075, y, 1.08), oak, bevel=.006); box('dp', (.014, .46, .62), (X1 - .098, y, .46), wood, bevel=.012, grain=False); box('dp', (.012, .34, .48), (X1 - .110, y, .46), oak, bevel=.010, grain=False); plane('dg', .44, .98, (X1 - .0935, y, 1.46), dusk, rot=(0, 0, -90))
    for a in (-.235, .235): box('dm', (.022, .030, 1.04), (X1 - .100, y + a, 1.46), wood, bevel=.004, grain=False)
    for z in (.955, 1.60, 1.965): box('dm', (.022, .48, .028), (X1 - .100, y, z), wood, bevel=.004, grain=False)
    box('dn', (.008, .050, .24), (X1 - .096, q * .055, 1.0), gold, bevel=.003, grain=False); lathe('do', [(0, 0), (.022, 0), (.012, .014), (.012, .034), (.030, .050), (.030, .062), (0, .074)], (X1 - .100, q * .055, 1.02), gold, seg=20, rot=(0, -90, 0))
box('dmb', (.60, .96, .014), (X1 - .46, 0, .007), M['straw'], bevel=.004, grain=False); plane('dmt', .94, .585, (X1 - .46, 0, .0150), M['mat'], rot=(-90, 0, -90))
tube('bl', [(X1 - .01, .34, 2.62), (X1 - .14, .34, 2.66), (X1 - .22, .34, 2.60), (X1 - .20, .34, 2.52)], .006, gold, seg=2); lathe('bm', [(0, .075), (.018, .072), (.030, .050), (.040, .012), (.056, -.010), (.050, -.010), (.034, .012), (0, .05)][::-1], (X1 - .20, .34, 2.45), gold, seg=24)
# between the door and the counter: a bench, the rules, hats on pegs
box('be', (.38, .98, .045), (X1 - .20, 1.29, .46), oak, bevel=.010); box('bf', (.030, .98, .40), (X1 - .045, 1.29, .74), oak, bevel=.010); [box('bg', (.34, .045, .44), (X1 - .20, 1.29 + q * .42, .22), oak, bevel=.008) for q in (-1, 1)]; box('bh', (.030, .80, .09), (X1 - .20, 1.29, .18), oak, bevel=.005)
notice(2, 'x', X1, 1.02, 1.55, M, -1, .50); box('hp', (.030, .62, .10), (X1 - .015, 1.58, 1.86), oak, bevel=.006)
for i in (-1, 1): y = 1.58 + i * .16; cyl('hq', .011, .12, (X1 - .08, y, 1.87), gold, seg=12, rot=(0, 75, 0)); sphere('hq', .017, (X1 - .138, y, 1.886), gold, seg=12)
hat(X1 - .125, 1.42, 1.80, 90, M, 'leather', 1.0, (0, -74)); hat(X1 - .125, 1.74, 1.80, 90, M, 'black', 1.0, (0, -74))
lathe('sp', [(0, .01), (.085, .01), (.09, 0), (.105, .04), (.120, .09), (.095, .14), (.060, .165), (.070, .18), (.120, .205), (.118, .210), (.060, .188), (.050, .16), (0, .15)], (X1 - .30, .84, 0), gold, seg=32)
# south-east corner: barrels and crates under the list of jobs
cask((3.14, -2.62, 0), M, .32, .86); cask((3.16, -2.00, 0), M, .27, .70); sack((2.94, -2.30, 0), M, .50, .20, 9); hat(3.14, -2.60, .862, 200, M, 'cloth', 1.0, band='red')
empty('steps', (X1 - .0015, -1.72, 1.74), (0, 0, -90)); notice(1, 'x', X1, -2.60, 1.66, M, -1, .44)
# south-west corner: Biscuit's barrel
cask((-3.06, -2.56, 0), M, .31, .88); empty('guide', (-3.06, -2.55, .8605), (0, 0, 135)); notice(0, 'y', -W, -2.66, 1.62, M, 1, .42)
# the card table, and somewhere to sit
TX, TY, TZ = 1.60, -1.73, .78; box('tt', (1.86, 1.28, .045), (TX, TY, TZ - .0225), oak, bevel=.018); box('tu', (1.70, 1.12, .09), (TX, TY, TZ - .090), wood, bevel=.006)
for i in (-1, 1):
    for j in (-1, 1): lathe('tl', [(0, 0), (.030, 0), (.034, .03), (.026, .06), (.040, .16), (.046, .30), (.032, .42), (.028, .50), (.046, .54), (.046, .62), (0, .62)], (TX + i * .80, TY + j * .51, 0), wood, seg=20); box('tm', (.085, .085, .10), (TX + i * .80, TY + j * .51, .655), wood, bevel=.008, grain=False)
empty('cards', (TX, TY, TZ + .0005), (0, 0, 180)); hat(TX - .76, TY - .44, TZ, 30, M, 'green', .86)
rr = random.Random(4); chip = [M['red'], M['navy'], M['bone'], M['green']]
for k, (x, y, n) in enumerate(((.72, -.46, 7), (.79, -.47, 4), (.75, -.39, 9), (.83, -.40, 3))): [lathe('ch', [(0, 0), (.0195, 0), (.020, .0008), (.020, .0030), (.0195, .0038), (0, .0038)], (TX + x + rr.uniform(-.001, .001), TY + y + rr.uniform(-.001, .001), TZ + .0005 + i * .0039), chip[(k + i // 3) % 4], seg=20) for i in range(n)]
chair(.50, -2.20, 128, M); chair(2.52, -2.62, 200, M)
empty('spawn', (2.3, 0, 0))
for x, y in ((-1.9, 0), (1.5, .25)): lampglobe(x, y, H, M, .52, .10, 33, 3)
for a in (-1.15, .0, 1.15): pass
# the evening: town, sky and a low sun
import weststreet as ws
heavens('south', 182, 361, -8, 56, 60.0, (1.65, -2.55, 1.62), 4096, 44, 14); street(M); sundown(6.0, 1.2); lamp('AREA', (1.65, -W - .34, 1.66), (1, .70, .56), 46, 2.3, (82, 0, 0), 1.3)
lamp('AREA', (-1.25, W - .95, 2.84), (1, .82, .56), 25, 1.6, (-32, 0, 0), .15); lamp('AREA', (-1.35, -W + .95, 2.84), (1, .82, .56), 25, 1.4, (32, 0, 0), .15); lamp('AREA', (X0 + 1.15, 0, 2.86), (1, .84, .60), 46, .15, (0, 34, 0), 3.0); lamp('AREA', (2.0, 2.62, 2.9), (1, .80, .52), 19, 2.6, (0, 0, 0), .12)
finish_room('west_bank', 2048, 192)
