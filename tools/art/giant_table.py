"""Giant's Kitchen, section 2: the breakfast table."""
from giant import *
random.seed(84); reset(); X0, X1, W = -11.2, -4.2, W3; CX = -7.7; M = mats(); H = 7.8; FY = -8.6; PX = X0 - .70
# a gingham cloth that runs on to the edge of the table and hangs over it
slab(X0, X1, FY, W, 0, M['ging']); slab(X1, X1 + .12, DW, W, 0, M['ging'], name='slab3'); slab(X1, X1 + .12, -5.2, -DW, 0, M['ging'], name='slab4'); slab(PX, X0, FY, -W, 0, M['ging'], name='slab2')
v = []; f = []; n = 60
for i in range(n + 1): x = PX + (X1 - PX) * i / n; w = .10 * math.sin(i * 1.05); v += [(x, FY, 0), (x, FY - .12, -.05), (x, FY - .20 + w * .4, -.6), (x, FY - .20 + w, -2.6)]
for i in range(n):
    for j in range(3): k = i * 4 + j; f.append((k, k + 1, k + 5, k + 4))
mesh('hang', v, f, M['ging'], smooth=70)
tiled(PX, X1, M, H); box('shf', (X1 - PX, 1.30, .16), ((X1 + PX) / 2, W - .66, H + .06), M['pine'], bevel=.03); lounge(); lid(True)
for x in (-10.4, -5.4): extrude('brk', [(0, 0), (-1.0, 0), (-.72, -.14), (-.22, -.42), (-.12, -.95), (0, -1.0)], .16, (x, W - .012, H - .022), M['pine'], rot=(90, 0, 90), bevel=.01)
# south: a wall of sugar cubes
s = .43; x = X0 + .24; k = 0
while x < X1 - .1:
    cube(x, -W - s / 2, 0, s, M, random.uniform(-3, 3)); cube(x + random.uniform(-.03, .03), -W - s / 2, s + .001, s, M, random.uniform(-7, 7)); x += s + .018; k += 1
for x, r in ((-10.2, 24), (-6.0, -18), (-5.55, 12)): cube(x, -W - s / 2, 2 * s + .002, s, M, r)
# east: the back of the gingerbread house and the edges of all those pages
HW = 1.18; eave, peak = 2.70, 4.35; gx = X1 - .06
extrude('gb', [(-HW, 0), (-DW, 0), (-DW, DH), (DW, DH), (DW, 0), (HW, 0), (HW, eave), (0, peak), (-HW, eave)], .20, (gx + .10, 0, 0), M['ginger'], rot=(90, 0, 90), bevel=.02)
for q in (-1, 1):
    L = math.hypot(peak - eave, HW); P = [(gx - .012, q * HW * t * 1.12, peak + .06 + (eave - peak) * t * 1.12 + .05 * math.sin(t * 34)) for t in [k / 40 for k in range(41)]]; blob(P, .075, M['icing']); blob([(gx - .012, q * (DW + .10), .05 + (DH + .02) * k / 24) for k in range(25)], .042, M['icing']); blob([(gx - .012, q * (HW - .07), .06 + (eave - .10) * k / 20) for k in range(21)], .040, M['icing'])
blob([(gx - .012, (DW + .10) * math.cos(math.pi * k / 24), DH + .09 + .13 * math.sin(math.pi * k / 24)) for k in range(25)], .042, M['icing']); sphere('win', .30, (gx - .005, 0, 3.12), M['icepink'], seg=26, scale=(.12, 1, 1)); blob([(gx - .02, .32 * math.cos(2 * math.pi * k / 26), 3.12 + .32 * math.sin(2 * math.pi * k / 26)) for k in range(27)], .036, M['icing'])
wall('x', X1 + .12, FY + 3.0, W, 0, H, M['dark'], [(-HW + .05, HW - .05, 0, eave)], face=-1)
for (a, b), h, c in (((2.40, W - .02), 6.3, 0), ((1.86, 2.39), 6.0, 1), ((HW + .10, 1.85), 6.5, 2), ((-1.90, -HW - .10), 5.8, 3), ((-2.62, -1.91), 6.35, 4), ((-3.42, -2.63), 6.1, 5), ((-4.28, -3.43), 6.5, 6), ((-5.05, -4.29), 5.9, 7)):
    cl = flat(f'gikcloth{c}', ((.36, .034, .050), (.034, .155, .175), (.52, .275, .050), (.18, .060, .20), (.44, .105, .030), (.060, .175, .055), (.030, .070, .24), (.47, .165, .20))[c], .7); plane('pgs', b - a - .10, h - .16, (X1 + .030, (a + b) / 2, h / 2), M['pages'], rot=(0, 0, -90), uv=(0, 0, (b - a) / 1.2, 1))
    for y in (a + .025, b - .025): box('cvr', (.16, .05, h), (X1 + .06, y, h / 2), cl, bevel=.012, grain=False)
# west: an enamel bread bin with a slice of toast for a door
bw, bh, bx = 2.93, 4.9, X0 + .02; O = [(-bw, .10), (bw, .10), (bw, bh - .7)] + [(bw - .7 + .7 * math.cos(a), bh - .7 + .7 * math.sin(a)) for a in [math.pi / 2 * k / 10 for k in range(1, 11)]] + [(-bw + .7 - .7 * math.sin(a), bh - .7 + .7 * math.cos(a)) for a in [math.pi / 2 * k / 10 for k in range(0, 10)]] + [(-bw, bh - .7)]
extrude('bin', [(-bw, 0), (-DW, 0), (-DW, DH), (DW, DH), (DW, 0), (bw, 0)] + O[2:], .62, (bx - .31, 0, 0), M['cream'], rot=(90, 0, 90), bevel=.03)
for z in (.13, 4.05): run('x', bx + .03, -bw + .06, bw - .06, z, .07, .022, M['red'], 1, .006, [(-DW - .34, DW + .34)] if z < 1 else ())
wall('x', X0 - .655, -5.2, W, 0, H, M['dark'], [(-DW, DW, 0, DH)], face=1); box('binlid', (.50, 1.3, .16), (bx - .25, 0, bh + .10), M['red'], bevel=.06, grain=False)
box('brp', (.03, 2.3, .86), (bx + .045, 0, 3.36), M['red'], bevel=.012, grain=False); plane('brt', 2.18, .74, (bx + .0625, 0, 3.36), picture('gikbread', f'{G}/gik_bread.png', .3), rot=(0, 0, 90))
# the crust round the doorway and the slice that shuts it
R = slice_of_toast(DW + .22, DH + .26); out_ = [(-DW - .20, 0), (-DW, 0), (-DW, DH), (DW, DH), (DW, 0), (DW + .20, 0)] + R[2:]
extrude('cru', out_, .13, (bx + .060, 0, 0), M['crust'], rot=(90, 0, 90), bevel=.02)
passage(PX, bx - .0, M, M['cream']); dx = bx - .12; TO = [(-DW + .006, .004), (DW - .006, .004), (DW - .006, DH - .006), (-DW + .006, DH - .006)]
D = [extrude('td', TO, .12, (dx, 0, 0), M['toast'], 'move', rot=(90, 0, 90), bevel=.004), box('tb', (.05, .50, .42), (dx + .085, .06, 1.42), M['butter'], 'move', bevel=.022, rot=(12, 0, 0), grain=False)]
D += [blob([(dx + .062, y, z) for y, z in ((-.28, 1.22), (-.33, .98), (-.30, .84))], .045, M['butter'], 'td1', 'move'), blob([(dx + .062, y, z) for y, z in ((.10, 1.20), (.14, .80), (.12, .62))], .040, M['butter'], 'td2', 'move')]
o = join('gate2', D, 'move', (dx, 0, 0)); o['open_loc'] = (0, 0, -DH - .02)
# north: a cereal packet with a puzzle on the back, and a baking tray of magnets
PXC = -6.05; pw, ph, pd = 2.70, 3.60, .82; yb = W - .16 - pd; box('pk', (pw, pd, ph), (PXC, yb + pd / 2, ph / 2), M['yellow'], bevel=.012, grain=False); plane('pkf', pw - .02, ph - .02, (PXC, yb - .0025, ph / 2), M['packet']); plane('pks', pd - .02, ph - .02, (PXC - pw / 2 - .0025, yb + pd / 2, ph / 2), M['packside'], rot=(0, 0, -90)); plane('pks2', pd - .02, ph - .02, (PXC + pw / 2 + .0025, yb + pd / 2, ph / 2), M['packside'], rot=(0, 0, 90))
zc = ph / 2 + (.5 - (590 + 1590) / 2 / 2048) * (ph - .02); empty('soup', (PXC, yb - .006, zc))
TX = -9.45; tw, th = 2.72, 1.96; ty = W - .24; box('tr', (tw, .035, th), (TX, ty, 1.40), M['tray'], bevel=.014, grain=False)
for q in (-1, 1): box('tre', (.05, .11, th), (TX + q * (tw / 2 - .02), ty - .035, 1.40), M['tray'], bevel=.018, grain=False); box('trf', (tw, .11, .05), (TX, ty - .035, 1.40 + q * (th / 2 - .02)), M['tray'], bevel=.018, grain=False)
box('trs', (2.5, .34, .435), (TX, W - .26, .2175), M['pine'], bevel=.03); empty('magnets', (TX, ty - .0185, 1.40))
# south: a tin of mustard for a table, with the board for the big die on it
MX = -7.55; can((MX, -1.86, 0), .98, .74, M['mustard'], M['red'], M, turn=0, seg=64, knob=False); empty('dice', (MX, -1.86, .7745), (0, 0, 180))
# breakfast itself, far too big to eat
model('croissant_2k', (-9.4, -5.1, .02), -18, 22, budget=2000); model('tea_set_01_2k', (-6.1 - .153 * 22, -4.95 + .048 * 22, -.04 + .016 * 22 * 0), 0, 22, budget=5200, drop=('cup_small_02', 'plate', 'saucer', 'sugar', 'teapot'))
model('food_kiwi_01_2k', (-10.6, -7.0, .60), 0, 20, budget=2000, tilt=(86, 0)); model('metal_jug_2k', (-5.0, -7.4, 0), 40, 14, budget=2600)
# a cork for the guide
GX, GY = -4.95, -2.35; lathe('ck', [(0, 0), (.27, 0), (.29, .03), (.33, .86), (.31, .90), (0, .90)], (GX, GY, 0), M['cork'], seg=40); empty('guide', (GX, GY, .901), (0, 0, 240)); lathe('pep', [(.36, 0), (.38, .03), (.34, .9), (.30, 1.20)], (X0 + .62, -2.42, 0), M['white'], seg=40); lathe('pep2', [(.31, 1.18), (.33, 1.21), (.30, 1.42), (.16, 1.58), (0, 1.62)], (X0 + .62, -2.42, 0), M['steel'], seg=40)
box('crd', (.018, 1.02, 1.22), (bx + .040, 1.92, 1.56), M['card'], bevel=.004, grain=False); empty('steps', (bx + .0495, 1.92, 1.56), (0, 0, 90)); empty('spawn', (-4.9, 0, 0))
lamp('AREA', (CX, -7.6, 5.4), (1, .93, .80), 540, 7, (62, 0, 0), 3.4); lamp('AREA', (CX, -.6, 7.4), (1, .88, .68), 150, 3.2, (0, 0, 0)); lamp('POINT', (CX - 1.5, -.4, 3.6), (1, .88, .70), 26, .5); lamp('POINT', (CX + 1.6, -.4, 3.6), (1, .88, .70), 26, .5)
finish_room('giant_table', 2048, 224)
