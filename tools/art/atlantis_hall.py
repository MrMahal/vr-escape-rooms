"""Lost City of Atlantis, section 1: the arrival hall, with a moon pool in the middle and a shell for a door."""
from atlantis import *; from atlantis import _finish
random.seed(171); reset(); X0, X1, W, H = -3.5, 3.5, WH, SPRING; M = mats(); marble, gold, bronze = M['marble'], M['gold'], M['bronze']; AW_, AT = .86, 2.40; PX_ = -.40
plane('flr', X1 - X0, 2 * W, (0, 0, 0), M['floor_hall'], rot=(-90, 0, 0))
# ---- walls: marble, a sea-green dado, a mosaic frieze, columns
WIN = [(-1.46, .60, 1.98), (1.79, .60, 2.02)]; COLS = (-2.85, -.07, 2.75)
wall('y', W, X0, X1, 0, H, marble, face=-1); extrude('wl', [(X0, 0), (X1, 0), (X1, H), (X0, H)], .02, (0, -W - .010, 0), marble, rot=(90, 0, 0), holes=[[(a + (r + .03) * math.cos(2 * math.pi * i / 48), z + (r + .03) * math.sin(2 * math.pi * i / 48)) for i in range(48)] for a, r, z in WIN], smooth=30); wall('x', X1, -W, W, 0, H, marble, face=-1); archwall(X0, 1, W, H, marble, AW_, AT, d=.12); vault(X0, X1, M); lunette(X0, 1, M); lunette(X1, -1, M)
gapc = [(c - .22, c + .22) for c in COLS]
for q in (-1, 1): dado('y', q * W, X0, X1, M, -q, gaps=gapc, cut=[(1.34 - .838, 1.34 + .838), (-1.46 - .888, -1.46 + .888)] if q > 0 else ()); border('y', q * W, X0, X1, H - .165, .24, M, -q, gaps=[(c - .17, c + .17) for c in COLS])
dado('x', X0, -W + .05, W - .05, M, 1, gaps=[(-AW_ - .20, AW_ + .20)]); dado('x', X1, -W + .05, W - .05, M, -1, gaps=[(-1.16, 1.16)]); border('x', X1, -W + .03, W - .03, H - .165, .24, M, -1); border('x', X0, -W + .03, W - .03, H - .165, .24, M, 1)
for q in (-1, 1):
    for c in COLS: column(c, q * (W - .135), H, M)
    box('cor', (X1 - X0, .10, .085), (0, q * (W - .05), H + .02), marble, bevel=.014, grain=False); box('cob', (X1 - X0, .030, .020), (0, q * (W - .100), H + .035), gold, bevel=.005, grain=False)
for x, s in ((X0, 1), (X1, -1)): box('cor', (.10, 2 * W - .18, .085), (x + s * .05, 0, H + .0205), marble, bevel=.014, grain=False); fan('bigshell', (x + s * .012, 0, H + .10), 1.10, M['pearl'], (0, 0, 90 * s), 70, 11, .07, edge=gold, m=12); archtrim_ = None
for a, r, z in WIN: seawindow('y', -W, a, z, r, M, 1, plate=False)
# ---- the shell door. Nine ribs that hang from a hinge above the arch and fold away into the wall, half to each side
archtrim(X0, 1, AW_, AT, marble, .17, .055); archtrim(X0, 1, AW_ + .17, AT + .17, gold, .022, .040); fan('key', (X0 + .050, 0, AT - .005), .22, gold, (0, 0, 90), 62, 9, .03, m=6)
for q in (-1, 1): box('pl', (.085, .215, .24), (X0 + .0425, q * (AW_ + .088), .12), marble, bevel=.008, grain=False)
HZ, R_ = 2.95, 3.12; xs = X0 - .20
for i in range(9):
    b = (i - 4) * 9.33; v, uv = [], []; n, m = 8, 16
    for j in range(m + 1):
        for k in range(n + 1):
            a = rad(b - 4.60 + 9.20 * k / n); lim = min(R_ * (1 - .02 * math.cos(math.pi * (k / n - .5) * 2) ** 2), (HZ - .004) / math.cos(a)); r = .40 + (lim - .40) * j / m; rib = math.sin(math.pi * k / n); d = .010 + .046 * rib ** .8 * (.35 + .65 * j / m); v.append((xs + d, r * math.sin(a), HZ - r * math.cos(a))); uv.append((k / n, r / R_))
    F = grid(n, m, True); o = sheet(f'rf{i}', v, F, uv, M['rib'], 50); bk = sheet(f'rb{i}', [(xs - .014 - (p[0] - xs) * .6, p[1], p[2]) for p in v], grid(n, m), uv, M['rib'], 50); join(f'rib{i}', [o, bk], 'move', (xs, 0, HZ))
# the gap in the wall where they go, black inside and closed all round
for y in (-3.20, 3.20): box('sl', (.20, .06, 3.40), (X0 - .20, y, 1.60), M['black'], bevel=0, grain=False)
box('sl', (.20, 6.4, .06), (X0 - .20, 0, 3.24), M['black'], bevel=0, grain=False); archwall(X0 - .28, 1, 3.2, 3.24, M['black'], AW_, AT, d=.02); wall('x', X0 - .1215, -3.2, 3.2, AT + .002, 3.24, M['black'], face=-1); [wall('x', X0 - .1215, *q, 0, AT + .002, M['black'], face=-1) for q in ((-3.2, -AW_ - .01), (AW_ + .01, 3.2))]
box('st', (.18, 2 * AW_ + .30, .05), (X0 - .20, 0, -.037), bronze, bevel=0, grain=False); slab(X0 - .115, X0, -AW_, AW_, 0, marble); slab(X0 - .70, X0 - .285, -AW_, AW_, 0, marble); tunnel(X0 - .70, X0 - .30, AW_, AT, marble); [box('sj', (.006, .34, .06), (X0 - e, 0, -.031), M['black'], bevel=0, grain=False) for e in (.118, .282)]
# ---- the way in: a round bronze hatch
HC = 1.13; lay = (0, -90, 0); lathe('hf', [(.92, 0), (.92, .060), (.95, .085), (1.055, .085), (1.085, .055), (1.085, 0)], (X1, 0, HC), M['verd'], seg=64, rot=lay, smooth=40); lathe('hd', [(.915, .012), (.900, .034), (.66, .060), (.62, .084), (.40, .100), (.36, .088), (0, .096)], (X1, 0, HC), bronze, seg=64, rot=lay, smooth=40); torus(.64, .018, (X1 - .070, 0, HC), gold, lay, 56, 10)
for i in range(18): t = 2 * math.pi * (i + .5) / 18; sphere('hb', .026, (X1 - .087, 1.003 * math.cos(t), HC + 1.003 * math.sin(t)), gold, seg=12)
for i in range(8): t = 2 * math.pi * i / 8; beam3('hr', (X1 - .060, .68 * math.cos(t), HC + .68 * math.sin(t)), (X1 - .034, .885 * math.cos(t), HC + .885 * math.sin(t)), .055, .030, M['verd'], bevel=.006)
torus(.27, .021, (X1 - .190, 0, HC), gold, lay, 44, 12); cyl('hx', .032, .13, (X1 - .150, 0, HC), bronze, seg=18, rot=(0, 90, 0)); sphere('hn', .052, (X1 - .200, 0, HC), gold, seg=18); [beam3('hs', (X1 - .190, .04 * math.cos(t), HC + .04 * math.sin(t)), (X1 - .190, .262 * math.cos(t), HC + .262 * math.sin(t)), .022, .022, gold, bevel=.007) for t in [math.pi * k / 3 + .2 for k in range(6)]]
# ---- pictures and notices
plane('mur', 1.60, .672, (X1 - .0300, -2.02, 1.66), M['mural'], rot=(0, 0, -90)); box('mub', (.026, 1.66, .732), (X1 - .013, -2.02, 1.66), gold, bevel=.006, grain=False)
box('stb', (.020, 1.04, 1.24), (X1 - .010, 1.82, 1.58), marble, bevel=.005, grain=False); empty('steps', (X1 - .0205, 1.82, 1.58), (0, 0, -90))
for a, n, w, h, z in ((1.34, 'mouths', 1.62, 1.62, 1.50), (-1.46, 'tangle', 1.72, 1.62, 1.50)): box('bb', (w, .050, h), (a, W - .025, z), marble, bevel=.010, grain=False); [box('be', (w + .05, .064, .032), (a, W - .032, z + q * (h / 2)), gold, bevel=.007, grain=False) for q in (-1, 1)]; [box('be', (.032, .063, h), (a + q * (w / 2 + .008), W - .0315, z), gold, bevel=.007, grain=False) for q in (-1, 1)]; empty(n, (a, W - .0505, z))
# ---- the moon pool, and a bronze whale going down into it
PR = .86; lathe('pb', [(PR, 0), (PR + .02, .02), (PR, .05), (PR - .03, .07), (PR - .03, .30), (PR, .33), (PR + .012, .36), (PR, .395), (PR - .03, .405), (PR - .16, .405), (PR - .18, .39), (PR - .18, .12), (0, .12)], (PX_, 0, 0), marble, seg=72, smooth=40); torus(PR - .012, .010, (PX_, 0, .395), gold, seg=72, n=8)
n = 48; v, uv = [], []; 
for k in range(2):
    for i in range(n + 1): a = 2 * math.pi * i / n; z = .105 if k == 0 else .285; v.append((PX_ + (PR - .0285) * math.cos(a), (PR - .0285) * math.sin(a), z)); uv.append((i / n * 2 + .02, k))
sheet('pm', v, grid(n, 1), uv, M['band'], 60)
backcloth('moonwater', [(PX_ + .70 * math.cos(2 * math.pi * i / 48), .70 * math.sin(2 * math.pi * i / 48), .330) for i in range(48)], [tuple(range(48))], [(.5 + .46 * math.cos(2 * math.pi * i / 48), .5 + .46 * math.sin(2 * math.pi * i / 48)) for i in range(48)], picture('atlwater', f'{G}/atl_water.jpg', 1))
boulder(PX_, 0, .16, .30, M, seed=4, sq=.85); model('bronze_whale_statue', (PX_, 0, .35), 62, .80, budget=12000); braincoral(PX_ + .30, -.20, .26, .11, M, seed=2); branch(PX_ - .30, .22, .28, .26, M, 'coral', 3, n=3); branch(PX_ + .10, .38, .28, .22, M, 'ochre', 5, n=3); starfish(PX_ + .16, -.28, .345, .07, M, 'pink', 20, (18, -14))
# ---- the glass dolphin's table
TX, TY, TZ = 1.79, -2.46, .76; box('tt', (1.56, .88, .060), (TX, TY, TZ - .030), marble, bevel=.016, grain=False); box('tg', (1.50, .82, .022), (TX, TY, TZ - .070), gold, bevel=.006, grain=False)
S_ = [(-.40, 0), (.40, 0), (.40, .07), (.30, .10), (.20, .22), (.19, .42), (.27, .56), (.38, .62), (.38, .68), (-.38, .68), (-.38, .62), (-.27, .56), (-.19, .42), (-.20, .22), (-.30, .10), (-.40, .07)]
for q in (-1, 1): extrude('tl', S_, .11, (TX + q * .58, TY, .0005), marble, rot=(90, 0, 90), bevel=.010); [fan('ts', (TX + q * .58 + e * .060, TY, .27), .16, gold, (0, 0, 90 * e), 62, 7, .02, m=4, k=4) for e in (-1, 1)]
empty('leaps', (TX, TY, TZ + .0005), (0, 0, 180))
# ---- the crab's perch, jars, a bust
GX, GY = -2.10, -2.62; lathe('gp', [(.0, 0), (.25, 0), (.25, .05), (.20, .085), (.165, .11), (.155, .60), (.175, .66), (.235, .72), (.25, .75), (.25, .80), (0, .80)], (GX, GY, 0), marble, seg=40, smooth=40); torus(.168, .013, (GX, GY, .655), gold, seg=36); empty('guide', (GX, GY, .801), (0, 0, 155))
jar(-3.20, -2.68, .74, M, 40); jar(3.14, 2.66, .62, M, 200); jar(-3.19, 2.68, .84, M, 300); jar(-3.16, 2.22, .46, M, 20); cyl('bp', .20, .84, (3.16, -2.64, .42), M['sea'], seg=36, bevel=.008); box('bq', (.46, .46, .05), (3.16, -2.64, .865), marble, bevel=.008, grain=False); model('marble_bust_01', (3.16, -2.64, .890), 62, 1.0, budget=9000); model('lambis_shell', (.60, -2.72, .0), 30, 1.6, budget=2500)
starfish(-3.10, 1.90, .005, .09, M, 'coral', 10)
# ---- outside the sea windows: bright sand, coral and a painted sea beyond
m0 = mark(); seabed(-14.0, 12.0, -16.0, -W - .30, -.30, M, amp=.18, seed=5.0, n=(78, 44))
for i, (x, y, s) in enumerate(((-1.60, -4.5, 1.4), (-2.9, -5.2, 1.2), (.2, -5.1, 1.3), (1.50, -4.6, 1.5), (3.0, -5.3, 1.6), (4.9, -6.0, 1.8), (-.9, -7.2, 1.7), (2.0, -8.0, 1.9), (-4.4, -6.2, 1.7), (-5.6, -8.2, 2.0), (-7.4, -9.6, 2.2))): clump(x, y, -.26, M, 3 + i, s)
for i, (x, y, s) in enumerate(((-.35, -6.1, .9), (3.9, -7.4, 1.4), (-2.9, -7.4, 1.3), (1.0, -10.0, 1.8), (6.8, -9.0, 1.9), (-5.0, -10.4, 2.0), (-8.2, -12.0, 2.4))): boulder(x, y, -.35, s, M, seed=2 + i * 4); braincoral(x - s * .2, y + s * .3, s * .22, s * .4, M, seed=i); branch(x + s * .35, y + s * .1, s * .18, .8 * s, M, ('pink', 'coral', 'ochre', 'teal', 'coral', 'plum', 'ochre')[i], 15 + i, n=4)
[kelp(x, y, -.32, h, M, 'kelp' if i % 2 else 'olive', i + 2, .15) for i, (x, y, h) in enumerate(((-2.4, -6.0, 3.9), (-1.6, -6.6, 4.6), (-.4, -7.9, 4.4), (.7, -6.4, 3.6), (3.6, -6.3, 4.0), (4.6, -7.7, 5.0), (2.3, -6.9, 4.6), (5.8, -7.0, 4.2), (-3.2, -8.6, 5.0), (1.2, -12.0, 6.0), (7.5, -11.0, 6.0), (-4.6, -7.9, 4.4), (-6.2, -9.4, 5.4), (-7.0, -11.6, 6.2)))]
garden('hallsea', m0, lambda x, y: max(0, -y - W - .3)); panorama('seaoutside', 'reefview', 1.6, -3.2, 15.0, 178, 362, -3.4, 10.4)
# ---- light
for x, y, z, s in ((-2.35, 0, 3.02, 1.0), (1.72, 1.25, 2.96, .9), (1.72, -1.10, 2.96, .9)): jelly(x, y, SPRING + RISE * math.sqrt(1 - (y / W) ** 2) + .01, z, M, s, 30)
for c in COLS[:2]: [lamp('POINT', (c, q * (W - .55), 2.30), (1, .80, .54), 7, .10) for q in (-1, 1)]
for x, w, p in ((1.34, 1.5, 32), (-1.46, 1.6, 32)): lamp('AREA', (x, W - 1.15, 2.60), (1, .93, .82), p, w, (-40, 0, 0), .25)
lamp('AREA', (TX, -W + 1.35, 2.60), (1, .93, .82), 26, 1.4, (26, 0, 0), .2); lamp('AREA', (PX_, 0, .36), (.34, .90, 1), 30, 1.2, (180, 0, 0), 1.2); lamp('AREA', (X1 - 1.1, 0, 2.60), (1, .90, .76), 26, 3.6, (0, 38, 90), .2); lamp('AREA', (X0 + 1.3, 0, 2.66), (1, .88, .74), 30, .2, (0, -42, 0), 2.0)
for a, r, z in WIN: lamp('AREA', (a, -W - .20, z), (.48, .92, 1), 24, 1.1, (90, 0, 180), 1.1)
lamp('AREA', (X0 - .50, 0, 2.20), (.60, .94, 1), 5, .8, (0, 0, 0), .3)
empty('spawn', (2.3, 0, 0)); finish_room('atlantis_hall', 2048, 192)
