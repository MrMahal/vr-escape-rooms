"""Luxury Apartment, section 3: the dressing room, with a wall of shoe boxes and the way out to the roof terrace."""
from penthouse import *
random.seed(93); reset(); M = mats(); r = random.Random(17)
X0, X1, H = -18.8, -11.9, 2.9; DW, DH = .62, 2.10; TW, TH = 1.75, 2.42          # the terrace doors: half width, height
room(X0, X1, H, M, (M['walnut'], M['navy'], None, None), floor=M['floor'])
wall('x', X1, -W3, W3, 0, H, M['plaster'], [(-DW, DW, 0, DH)], face=-1); surround(X1, -1, DW, DH, M); wall('x', X0, -W3, W3, 0, H, M['plaster'], [(-TW, TW, 0, TH)], face=1)
skirt('x', X1, -W3, W3, M, -1, [(-DW - .08, DW + .08)]); skirt('x', X0, -W3, W3, M, 1, [(-TW - .08, TW + .08)]); skirt('y', -W3, X0, X1, M, 1)
flutes('y', -W3, X0 + .02, X1 - .02, .11, H - .22, M, 1, gaps=[(-17.05, -14.75), (-14.15, -12.55)])
backdrop('nightview', 45, -26.6, 44.1, 0, 360, (-9, 0, 0), picture('pen_cityp', f'{G}/pen_city.jpg', 1), n=96); backdrop('partyview', 44.4, -26.2, 43.55, 0, 360, (-9, 0, 0), picture('pen_partyp', f'{G}/pen_party.jpg', 1), n=96)
# north: the shoe wall. Eight open cupboards; the boxes themselves come from the game
sx = -14.55; box('swb', (2.10, .02, 1.72), (sx, W3 - .010, 1.40), M['navy'], bevel=0); [box('swv', (.035, .40, 1.76), (sx + q * 1.065, W3 - .20, 1.40), M['dark'], bevel=.004, grain=False) for q in (-1, 1)]; box('swv', (.026, .385, 1.70), (sx, W3 - .19, 1.40), M['dark'], bevel=.003, grain=False)
for i in range(5): z = .54 + i * .43; box('sws', (2.10, .385, .028), (sx, W3 - .1925, z), M['dark'], bevel=.003); box('swg', (2.04, .010, .008), (sx, W3 - .37, z - .019), M['cove'], bevel=0) if i else None; box('swe', (2.10, .008, .030), (sx, W3 - .388, z), M['brass'], bevel=.002)
box('swd', (2.16, .40, .43), (sx, W3 - .20, .315), M['dark'], bevel=.006, grain=False); box('swp', (2.10, .34, .10), (sx, W3 - .17, .05), M['black'], bevel=0); [box('swf', (.68, .018, .38), (sx + (i - 1) * .70, W3 - .408, .315), M['walnut'], bevel=.005, grain=False) for i in range(3)]; [box('swh', (.24, .022, .012), (sx + (i - 1) * .70, W3 - .426, .44), M['brass'], bevel=.003) for i in range(3)]
box('swt', (2.17, .42, .05), (sx, W3 - .21, 2.305), M['dark'], bevel=.006); empty('shoes', (sx, W3 - .19, .554), (0, 0, 0)); empty('shoesign', (sx, W3 - .05, 2.50), (0, 0, 0))
# north-east and north-west: hanging rails with coats and gowns behind the same dark frames
cols = ((.52, .17, .075), (.040, .165, .175), (.72, .60, .34), (.10, .09, .12), (.55, .52, .47), (.30, .05, .09), (.06, .09, .20), (.62, .40, .34))
def rail(x0, x1, seed):
    """An open wardrobe full of clothes."""
    q = random.Random(seed); [box('rv', (.035, .56, 2.36), (x, W3 - .28, 1.18), M['dark'], bevel=.004, grain=False) for x in (x0, x1)]; box('rt', (x1 - x0 + .035, .56, .05), ((x0 + x1) / 2, W3 - .28, 2.345), M['dark'], bevel=.005); box('rb', (x1 - x0, .54, .16), ((x0 + x1) / 2, W3 - .27, .08), M['dark'], bevel=.005); box('rbk', (x1 - x0, .012, 2.2), ((x0 + x1) / 2, W3 - .008, 1.24), M['navy'], bevel=0); cyl('rr', .014, x1 - x0, ((x0 + x1) / 2, W3 - .27, 2.06), M['brass'], seg=12, rot=(0, 90, 0)); box('rg', (x1 - x0 - .06, .012, .008), ((x0 + x1) / 2, W3 - .50, 2.3165), M['cove'], bevel=0)
    n = int((x1 - x0 - .10) / .115)
    for i in range(n):
        x = x0 + .10 + (x1 - x0 - .20) * (i + .5) / n; L = q.uniform(.78, 1.42); c = q.randrange(8); m = flat(f'cloth{c}', cols[c], .85); t = q.uniform(.030, .045); a = q.uniform(-5, 5); ho = [(-.020, 0), (-.20, -.075), (-.225, -.30), (-.205 - .05 * (L > 1.1), -L), (.205 + .05 * (L > 1.1), -L), (.225, -.30), (.20, -.075), (.020, 0)]
        g = extrude('gm', ho, t * 1.6, (x, W3 - .27, 1.985), m, rot=(90, 0, 90 + a), bevel=.012); tube('hk', [(x, W3 - .27, 1.985), (x, W3 - .27, 2.030), (x, W3 - .252, 2.060), (x, W3 - .270, 2.077), (x, W3 - .286, 2.064)], .0030, M['brass'], seg=2)
rail(X1 - 1.42, X1 - .06, 3); rail(X0 + .10, X0 + 1.62, 8); rail(X0 + 1.68, sx - 1.12, 12) if sx - 1.12 - (X0 + 1.68) > .5 else None
# south: a dark velvet bay where the mobile hangs, with a little table for the crystal drops; then the dressing table with its lights
mx = -15.90; box('mbk', (2.24, .03, H - .34), (mx, -W3 + .015, (H - .34) / 2 + .11), M['teal'], bevel=.004, grain=False); [box('mbs', (.05, .10, H - .32), (mx + q * 1.145, -W3 + .05, (H - .32) / 2 + .10), M['brass'], bevel=.004, grain=False) for q in (-1, 1)]
box('mt', (1.30, .46, .04), (mx, -W3 + .33, .80), M['marble'], bevel=.008); [cyl('ml', .014, .78, (mx + a * .58, -W3 + .33 + b * .17, .39), M['brass'], seg=12) for a in (-1, 1) for b in (-1, 1)]; box('mtt', (1.12, .30, .012), (mx, -W3 + .34, .826), M['rust'], bevel=.004); empty('mobile', (mx, -W3 + .66, 2.36), (0, 0, 180)); empty('droptray', (mx, -W3 + .34, .832), (0, 0, 180)); empty('mobilesign', (mx, -W3 + .034, 1.12 if False else 1.06), (0, 0, 180)); cyl('mb', .012, H - 2.36, (mx, -W3 + .66, (H + 2.36) / 2), M['brass'], seg=12); lathe('mbc', [(0, 0), (.06, 0), (.05, -.02), (0, -.02)], (mx, -W3 + .66, H), M['brass'], seg=24)
vx = -13.35; box('vt', (1.42, .46, .05), (vx, -W3 + .24, .76), M['marble'], bevel=.008); [box('vd', (.38, .42, .56), (vx + q * .50, -W3 + .22, .455), M['walnut'], bevel=.006, grain=False) for q in (-1, 1)]; [box('vdf', (.35, .018, .16), (vx + q * .50, -W3 + .437, .27 + k * .185), M['walnut'], bevel=.004) for q in (-1, 1) for k in range(3)]; [box('vdh', (.14, .022, .010), (vx + q * .50, -W3 + .455, .31 + k * .185), M['brass'], bevel=.003) for q in (-1, 1) for k in range(3)]; [box('vl', (.36, .40, .175), (vx + q * .50, -W3 + .21, .0875), M['black'], bevel=.004, grain=False) for q in (-1, 1)]
box('vm', (1.30, .042, .98), (vx, -W3 + .02, 1.42), M['black'], bevel=.008, grain=False); box('vmg', (1.10, .010, .80), (vx, -W3 + .040, 1.42), M['mirror'], bevel=0, grain=False)
for i in range(5):
    for q in (-1, 1): sphere('vb', .028, (vx + q * .60, -W3 + .050, 1.06 + i * .18), M['glow'], seg=14)
for i in range(4): sphere('vb', .028, (vx - .36 + .24 * i, -W3 + .050, 1.865), M['glow'], seg=14)
lamp('AREA', (vx, -W3 + .16, 1.45), (1, .82, .60), 13, 1.2, (90, 0, 0), .8); lathe('vs', [(0, 0), (.17, 0), (.18, .05), (.19, .36), (.17, .44), (0, .45)], (vx, -W3 + .84, 0), M['rust'], seg=36, smooth=60); lathe('vsb', [(.181, .0), (.189, .0), (.189, .04), (.181, .04)], (vx, -W3 + .84, 0), M['brass'], seg=36)
for i, (dx, rr, hh, c) in enumerate(((-.42, .026, .09, 'crystal'), (-.34, .020, .13, 'brass'), (-.50, .030, .06, 'rust'), (.40, .034, .05, 'brass'), (.48, .022, .11, 'noir'))): lathe('pf', [(0, 0), (rr, 0), (rr, hh * .7), (rr * .35, hh * .78), (rr * .35, hh * .86), (rr * .55, hh * .88), (rr * .55, hh), (0, hh)], (vx + dx, -W3 + .16 + .05 * (i % 2), .785), M[c], seg=20)
# middle: a glass-topped chest for ties and watches; Winston has the cushion on it
gx, gy = -14.05, .20; box('ch', (1.10, .62, .80), (gx, gy, .42), M['navy'], bevel=.008, grain=False); box('cht', (1.16, .68, .04), (gx, gy, .84), M['marble'], bevel=.008); box('chk', (1.02, .54, .02), (gx, gy, .01), M['black'], bevel=0); [box('chd', (.50, .018, .22), (gx + a * .265, gy + b * .312, .17 + k * .245), M['navy'], bevel=.005) for a in (-1, 1) for b in (-1, 1) for k in range(3)]; [sphere('chh', .013, (gx + a * .265, gy + b * .330, .20 + k * .245), M['brass'], seg=12) for a in (-1, 1) for b in (-1, 1) for k in range(3)]
lathe('gc', [(0, 0), (.20, 0), (.235, .025), (.235, .05), (.20, .075), (0, .070)], (gx + .24, gy - .02, .86), M['rust'], seg=36, smooth=70); empty('guide', (gx + .24, gy - .02, .86 + .075), (0, 0, 62)); [lathe('wt', [(0, 0), (.028, 0), (.030, .008), (.026, .012), (0, .012)], (gx - .30 + .09 * i, gy + .10, .86), M['brass'], seg=24) for i in range(4)]
# west: glass doors to the terrace behind a brass shutter, and the firing desk in front of them
for q in (-1, 1): box('tj', (.10, .09, TH + .08), (X0 + .03, q * (TW + .045), (TH + .08) / 2), M['brass'], bevel=.006, grain=False)
box('tl', (.10, 2 * TW + .18, .09), (X0 + .03, 0, TH + .045), M['brass'], bevel=.006); empty('clock', (X0 + .012, 0, 2.62), (0, 0, 90)); box('tcl', (.012, 1.0, .01), (X0, 0, 2.9), M['black'], bevel=0) if False else None
for i, y in enumerate((-TW * 2 / 3, 0, TW * 2 / 3)): w = TW * 2 / 3; k = 'move' if i != 1 else 'static'; F = [box('gf', (.05, .045, TH - .02), (0, e * (w / 2 - .024), 0), M['black'], k, bevel=.004, grain=False) for e in (-1, 1)] + [box('gf', (.05, w - .05, .05), (0, 0, e * (TH / 2 - .035)), M['black'], k, bevel=.004) for e in (-1, 1)]; o = join(f'glassdoor{i}', F, k); set_origin(o, (0, 0, 0)); o.location = (X0 - .06 - (.055 if i != 1 else 0), y, TH / 2); o['open_loc'] = (0, w * (1 if i == 0 else -1) * .96, 0); o['ghost'] = 1
n = 22; S_ = [box('st', (.022, 2 * TW - .01, TH / n - .004), (0, 0, TH / n * (k + .5)), M['brass'], 'move', bevel=.006) for k in range(n)]; o = join('shutter', S_, 'move'); set_origin(o, (0, 0, 0)); o.location = (X0 - .022, 0, 0); o['open_loc'] = (0, 0, 2.46); o['ghost'] = 1; wall('x', X0 - .040, -TW - .1, TW + .1, TH + .002, 5.0, M['black'], face=-1); [box('shs', (.044, .02, 2.4), (X0 - .021, q * (TW + .09), TH + 1.25), M['black'], bevel=0, grain=False) for q in (-1, 1)]
dx = -17.92; box('dk', (.44, 1.30, .84), (dx, 0, .42), M['walnut'], bevel=.010, grain=False); box('dkt', (.54, 1.40, .04), (dx, 0, .86), M['marble'], bevel=.008); o = box('dks', (.40, 1.24, .035), (dx - .02, 0, .955), M['black'], bevel=.008, grain=False, rot=(0, 17, 0)); box('dkb', (.05, 1.20, .15), (dx - .19, 0, .93), M['black'], bevel=.004, grain=False); [box('dkh', (.022, .012, .55), (dx + .225, q * .30, .44), M['brass'], bevel=.003, grain=False) for q in (-1, 1)]; a = rad(17); empty('desk', (dx - .02 + .0185 * math.sin(a), 0, .955 + .0185 * math.cos(a)), (-73, 0, 90))
# the terrace itself: paving, a hedge that hides the drop, tubs, strings of lights, and the rockets
TX = -22.2; slab(TX, X0, -3.4, 3.4, -.02, M['terrace']); box('ob', (.42, 6.8, .78), (TX + .16, 0, .36), M['noir'], bevel=.012, grain=False); [box('oc', (3.4, .42, .78), ((TX + X0) / 2, q * 3.34, .36), M['noir'], bevel=.012) for q in (-1, 1)]; slab(TX, X0, -3.4, 3.4, -.05, M['black'], up=False)
for i in range(24): y = -3.3 + i * 6.6 / 23; sphere('oh', .20, (TX + .16 + r.uniform(-.03, .03), y, .86 + r.uniform(-.02, .05)), M['hedge'], seg=9, scale=(.95, 1.05, .95 + r.uniform(-.1, .12)))
for q in (-1, 1):
    for i in range(10): x = TX + .5 + i * .32; sphere('oh', .20, (x, q * 3.34 + r.uniform(-.03, .03), .86 + r.uniform(-.02, .05)), M['hedge'], seg=9, scale=(1.05, .95, .95 + r.uniform(-.1, .12)))
for y in (-1.10, -.55, 0, .55, 1.10): pass
box('rkb', (.36, 3.0, .10), (-20.75, 0, .03), M['dark'], bevel=.010, grain=False)
for i in range(5): y = (i - 2) * .60; empty(f'rocket{i}', (-20.75, y, .08), (0, 0, 90)); box('rks', (.14, .14, .16), (-20.75, y, .16), M['walnut'], bevel=.008, grain=False)
for q in (-1, 1): cyl('sp', .022, 2.6, (TX + .40, q * 2.9, 1.3), M['black'], seg=12); cyl('sp', .022, 2.6, (X0 - .24, q * 2.9, 1.3), M['black'], seg=12)
for q in (-1, 1):
    P = [(TX + .40 + (X0 - .24 - TX - .40) * t / 12, q * 2.9, 2.58 - .30 * math.sin(math.pi * t / 12)) for t in range(13)]; tube('sw', P, .004, M['black'], seg=1); [sphere('sl', .026, (p[0], p[1], p[2] - .027), M['glow'], seg=10) for p in P[1:-1]]
P = [(TX + .40, -2.9 + 5.8 * t / 20, 2.58 - .34 * math.sin(math.pi * t / 20)) for t in range(21)]; tube('sw', P, .004, M['black'], seg=1); [sphere('sl', .026, (p[0], p[1], p[2] - .027), M['glow'], seg=10) for p in P[1:-1]]
lamp('AREA', (-20.6, 0, 2.7), (1, .74, .44), 26, 3.0, (0, 0, 0), 5.4)
globe((-14.05, .2, H), .12, .50, M, 0); globe((-14.42, .42, H), .09, .70, M, 0); globe((-13.70, .02, H), .10, .62, M, 0); lamp('POINT', (-14.05, .2, 1.98), (1, .76, .50), 24, .26)
spots([(-15.2, 2.1), (-13.9, 2.1), (-15.9, -1.9), (-13.35, -1.7), (-16.9, .9), (-16.9, -.9)], M, H, 8)
empty('spawn', (-12.55, 0, 0), (0, 0, 90))
lamp('AREA', (-15.2, 0, H - .06), (1, .82, .60), 34, 5.4, (0, 0, 0), 4.4)
o = bpy.data.objects['shutter']; finish_room('apartment_dressing', 2048, 224)
