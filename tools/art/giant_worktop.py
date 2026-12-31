"""Giant's Kitchen, section 1: the worktop."""
from giant import *
random.seed(83); reset(); X0, X1, W = -3.5, 3.5, W3; M = mats(); H = 7.0; FX = 9.4; FY = -8.2; PX = X0 - .70
# the worktop runs on past where you can go, to a rounded front edge with the kitchen far below
slab(X0 - .0015, FX, FY, W, 0, M['oak']); cyl('edge', .34, FX - PX, ((FX + PX) / 2, FY, -.34), M['oak'], seg=28, rot=(0, 90, 0)); wall('y', FY - .02, PX, FX, -2.4, -.34, M['dark'], face=-1); slab(PX, X0, FY, -W, 0, M['oak'], name='slab2')
tiled(PX, FX, M, H); slab(PX, FX, -.9, W, H, M['cream'], up=False); box('cbf', (FX - PX, .16, .62), ((FX + PX) / 2, -.98, H + .14), M['paint'], bevel=.02, grain=False)
box('strip', (7.4, .34, .14), (-.2, 1.1, H - .072), M['white'], bevel=.02, grain=False); s = box('stripg', (7.2, .24, .03), (-.2, 1.1, H - .150), M['glow'], bevel=0, grain=False)
lounge(); lid()
# south: a wooden ruler standing on its edge
RL = 7.6; rx = .02; box('rul', (RL, .11, .96), (rx, -W - .055, .48), M['pine'], bevel=.012); plane('rulp', RL - .03, .93, (rx, -W + .0025, .48), M['ruler'], rot=(0, 0, 180)); box('rule', (RL, .020, .030), (rx, -W - .055, .965), M['brass'], bevel=.004, grain=False)
for x in (-3.25, 3.3): cube(x, -W - .34, 0, .42, M, 11 if x < 0 else -8)
# east: tea, sugar and flour, with a card in a clothes peg
can((5.35, 1.55, 0), 1.55, 4.4, M['tin0'], M['green'], M, turn=112); can((5.50, -1.85, 0), 1.62, 4.7, M['tin1'], M['red'], M, turn=96); can((8.1, .1, 0), 1.5, 4.5, M['tin2'], M['blue'], M, turn=90)
pegcard(3.38, 1.52, -90, M)
# west: a shelf of cookbooks with a gingerbread house in the middle of them
hs = [6.3, 6.0, 6.5, 5.8, 6.35, 6.1, 6.5, 5.9]; HW = 1.18; ys = [W - .02, 2.40, 1.86, HW + .10]
for i in range(3): book(X0 - .62, X0 + (.02 * (i % 2)), ys[i + 1] + .008, ys[i], hs[i], i, M)
ys = [-HW - .10, -1.90, -2.62, -3.42, -4.28, -5.05]
for i in range(5): book(X0 - .62, X0 + .02 * (i % 2), ys[i + 1] + .008, ys[i], hs[3 + i], 3 + i, M)
box('bkend', (.62, .06, 6.7), (X0 - .33, -5.12, 3.35), M['dark'], bevel=.01); wall('x', X0 - .635, -5.15, W, 0, H, M['dark'], [(-DW, DW, 0, DH)], face=1)
# the house: walls of gingerbread, piped icing, a biscuit roof
gx = X0 + .10; eave, peak = 2.70, 4.35; F = [(-HW, 0), (-DW, 0), (-DW, DH), (DW, DH), (DW, 0), (HW, 0), (HW, eave), (0, peak), (-HW, eave)]
extrude('gb', F, .60, (gx - .30, 0, 0), M['ginger'], rot=(90, 0, 90), bevel=.02)
for q in (-1, 1):
    a = math.degrees(math.atan2(peak - eave, HW)); L = math.hypot(peak - eave, HW) + .30; o = box('rf', (.78, L, .13), (gx - .25, q * (HW / 2 + .085), (eave + peak) / 2 + .02), M['biscuit'], bevel=.03, rot=(-q * a, 0, 0), grain=False)
    ux, uz = q * HW / math.hypot(peak - eave, HW), (eave - peak) / math.hypot(peak - eave, HW)
    P = [(gx + .155, ux * t * (L - .02) + .0, peak + .05 + uz * t * (L - .02) + .05 * math.sin(t * 34)) for t in [k / 40 for k in range(41)]]; blob(P, .055, M['icing'])
    for k in range(6): t = (k + .6) / 6.4; sphere('swt', .085, (gx + .155, ux * t * L, peak + .24 + uz * t * L), (M['icepink'], M['yellow'], M['green'], M['red'], M['blue'], M['yellow'])[k], seg=18)
    blob([(gx + .012, q * (DW + .10), .05 + (DH + .02) * k / 24 + .0) for k in range(25)], .042, M['icing']); blob([(gx + .012, q * (HW - .07), .06 + (eave - .10) * k / 20) for k in range(21)], .040, M['icing'])
    for z in (.42, .92, 1.42, 1.92): sphere('drp', .062, (gx + .012, q * (DW + .29), z), (M['red'], M['yellow'], M['green'], M['icepink'])[int(z * 2) % 4], seg=16, scale=(.55, 1, 1))
blob([(gx + .012, (DW + .10) * math.cos(math.pi * k / 24), DH + .09 + .13 * math.sin(math.pi * k / 24)) for k in range(25)], .042, M['icing'])
sphere('hrt', .20, (gx + .01, 0, 3.12), M['icepink'], seg=26, scale=(.30, 1, 1)); ring_ = [(gx + .02, .30 * math.cos(2 * math.pi * k / 26), 3.12 + .30 * math.sin(2 * math.pi * k / 26)) for k in range(27)]; blob(ring_, .034, M['icing'])
for k in range(8): cube(gx + .16, (-1 if k % 2 else 1) * (HW + .02 - (k // 2) * .0), .0 + (k // 2) * .235, .23, M, (k * 37) % 9 - 4)
# the way through, and its door
passage(PX, gx - .60 + .0, M, M['ginger']); slab(gx - .601, X0, -DW, DW, 0, M['oak'], name='slab3'); dx = gx - .16; D = [box('sd', (.12, 2 * DW - .010, DH - .008), (dx, 0, DH / 2), M['biscuit'], 'move', bevel=.02, grain=False)]; fx = dx + .06
for y0, y1, z0, z1 in ((-.46, .46, .20, .86), (-.46, .46, 1.02, 1.88)):
    P = [(fx, y0, z0), (fx, (y0 + y1) / 2, z0), (fx, y1, z0), (fx, y1, (z0 + z1) / 2), (fx, y1, z1), (fx, (y0 + y1) / 2, z1), (fx, y0, z1), (fx, y0, (z0 + z1) / 2), (fx, y0, z0)]; D.append(blob(P, .026, M['icing'], 'dp', 'move', 8))
D += [sphere('dk', .075, (fx + .03, -.52, 1.0), M['red'], 'move', seg=18), sphere('dh', .13, (fx, 0, 1.45), M['icepink'], 'move', seg=22, scale=(.3, 1, 1))]; o = join('gate1', D, 'move', (dx, 0, 0)); o['open_loc'] = (0, 0, -DH - .02)
# north: a slate with a sum on it, and a big square biscuit
SX = -1.42; box('slt', (3.36, .07, 1.30), (SX, W - .20, 1.44), M['slate'], bevel=.012, grain=False, rot=(0, 0, 0)); empty('strands', (SX, W - .236, 1.44))
for x in (SX - 1.45, SX + 1.45): box('foot', (.26, .40, .80), (x, W - .235, .40), M['pine'], bevel=.02)
box('shlf', (3.36, .36, .05), (SX, W - .20, .775), M['pine'], bevel=.012)
BX = 1.78; box('bsf', (1.74, .30, .52), (BX, W - .20, .26), M['cork'], bevel=.03, grain=False); empty('icing', (BX, W - .2575, 1.42)); extrude('bsc', [(.92 * (1 + .028 * math.cos(44 * a)) * c, .90 * (1 + .028 * math.cos(44 * a)) * s) for k in range(176) for a in [2 * math.pi * k / 176] for m in [max(abs(math.cos(a)), abs(math.sin(a)))] for c, s in [(math.cos(a) / m, math.sin(a) / m)]], .10, (BX, W - .19, 1.42), M['biscuit'], rot=(90, 0, 0), bevel=.016)
# south: a pat of butter in its dish, big enough for a table
TX = -.52; box('dish', (2.62, 1.26, .07), (TX, -W + .74, .035), M['white'], bevel=.03, grain=False); box('but', (2.34, .98, .72), (TX, -W + .74, .07 + .36), M['butter'], bevel=.035, grain=False); empty('dominoes', (TX, -W + .74, .7905), (0, 0, 180))
box('wrp', (.16, .985, .725), (TX + 1.10, -W + .74, .434), M['steel'], bevel=.036, grain=False)
# a cotton reel for the guide, and a thimble
GX, GY = 2.72, -1.72; reel(GX, GY, M, M['red']); empty('guide', (GX, GY, .921), (0, 0, 240)); reel(-2.72, -2.42, M, M['blue'], h=.92, r=.32)
lathe('thm', [(.30, 0), (.32, .02), (.30, .05), (.265, .50), (.20, .60), (0, .64)], (2.74, -2.52, 0), M['steel'], seg=36)
# far things, for the size of it all
model('pot_enamel_01_2k', (-1.6, -5.6, 0), 14, 17, budget=7000); model('food_apple_01_2k', (2.55, -4.75, 0), 40, 20, budget=3000); model('food_lime_01_2k', (4.5, -4.3, .0), 0, 20, budget=2500); model('lemon_2k', (5.4, -5.9, .62), 30, 20, budget=2200, tilt=(82, 0)); model('bananas_2k', (7.4, -4.6, .62), 118, 19, budget=6000, drop=('bananas_a', 'bananas_b', 'bananas_c', 'bananas_d'))
empty('spawn', (2.3, 0, 0))
# daylight from the big windows across the room, and the strip under the cupboard
lamp('AREA', (.6, -7.4, 5.2), (1, .93, .80), 520, 7, (62, 0, 0), 3.4); lamp('AREA', (-.2, 1.1, H - .22), (1, .86, .66), 150, 7.0, (0, 0, 0), .3); lamp('AREA', (8.6, -4.2, 5.6), (1, .90, .76), 160, 3, (55, 0, 62)); lamp('POINT', (0, -.6, 3.4), (1, .88, .70), 34, .5)
finish_room('giant_worktop', 2048, 224)
