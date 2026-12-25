"""Lost Temple, section 2: the Hall of the Sun."""
from jungle import *; import art2d
random.seed(8); reset(); G = f'{ASSETS}/gen'
X0, X1, Y0, Y1, H = -11.2, -4.2, -3.2, 3.2, 4.4; CX = (X0 + X1) / 2
wallm = tex('sandstone_blocks_05', 2.4, tint=(.64, .51, .35), key='hallwall', nor=1.0); floor = tex('slab_tiles', 2.2, tint=(.50, .39, .25), key='hallfloor', nor=.8); trim = tex('rock_pitted_mossy', 1.5, tint=(0.62, 0.50, 0.35), key='halltrim', nor=.9); plain = tex('rock_pitted_mossy', 1.9, tint=(0.57, 0.46, 0.31), key='hallplain', nor=.8); mossy = tex('mossy_rock', 1.3, key='mossrock', nor=.8)
bronze = flat('bronze', (.42, .27, .11), .38, 1.0); gold = flat('gold', (.95, .64, .20), .25, 1.0); coal = flat('coal', (.02, .018, .016), .9); dark = flat('darkhole', (.012, .012, .010), 1); red = flat('redpaint', (.36, .055, .03), .8); teal = flat('tealpaint', (.02, .20, .19), .75); bark = tex('bark_willow', .7, tint=(.40, .31, .20), key='vinebark', nor=1.0)
if not os.path.exists(f'{G}/daysky.png'): art2d.daysky(f'{G}/daysky.png')
DW, DH, PX = .62, 2.25, -11.9; HX0, HX1, HY0, HY1 = -8.55, -7.05, -.65, .65
slab(X0, X1, Y0, Y1, 0, floor, holes=[])
for a, b, c, d in ((X0, HX0, Y0, Y1), (HX1, X1, Y0, Y1), (HX0, HX1, Y0, HY0), (HX0, HX1, HY1, Y1)): slab(a, b, c, d, H, plain, up=False, name='ceil')
SX, BZ = -5.4, 1.35                                             # where the sunbeam comes in, and its height
NX, NZ = -9.75, 1.42                                            # niche for the second mirror
wall('x', X1, Y0, Y1, 0, H, wallm, [(-DW, DW, 0, DH)], face=-1); wall('x', X0, Y0, Y1, 0, H, wallm, [(-DW, DW, 0, DH)], face=1)
wall('y', Y1, X0, X1, 0, H, wallm, [(SX - .07, SX + .07, BZ - .32, BZ + .32)], face=-1); wall('y', Y0, X0, X1, 0, H, wallm, [(NX - .24, NX + .24, NZ - .24, NZ + .24)], face=1)
for ax, p, a0, a1, f in (('y', HY0, HX0, HX1, 1), ('y', HY1, HX0, HX1, -1), ('x', HX0, HY0, HY1, 1), ('x', HX1, HY0, HY1, -1)): wall(ax, p, a0, a1, H, H + 1.1, plain, face=f); run(ax, p, a0 - (.12 if ax == 'y' else 0), a1 + (.12 if ax == 'y' else 0), H - .13, .16, .12, trim, -f, bevel=.014)
s = plane('sky', 16, 16, (CX, 0, 9), picture('daysky', f'{G}/daysky.png', 1), 'dyn', rot=(90, 0, 0)); s['unlit'] = 1; s['nobake'] = 1
# slit the sun comes through
for q in (-1, 1): wall('x', SX + q * .07, Y1, Y1 + .4, BZ - .32, BZ + .32, plain, face=-q)
slab(SX - .07, SX + .07, Y1, Y1 + .4, BZ - .32, plain); slab(SX - .07, SX + .07, Y1, Y1 + .4, BZ + .32, plain, up=False); o = box('slit', (.14, .02, .64), (SX, Y1 + .41, BZ), flat('sunglow', (1, .86, .55), 1, emit=(1, .80, .46), strength=6), 'dyn', bevel=0); o['unlit'] = 1; o['nobake'] = 1; empty('slitpos', (SX, Y1, BZ))
for q in (-1, 1): box('sj', (.12, .10, .92), (SX + q * .135, Y1 - .04, BZ), trim, bevel=.014, grain=False); box('sh', (.38, .12, .12), (SX, Y1 - .05, BZ + q * .40), trim, bevel=.014)
# the eye door, west
slab(PX, X0, -DW, DW, 0, floor); slab(PX, X0, -DW, DW, DH, plain, up=False); wall('y', DW, PX, X0, 0, DH, plain, face=-1); wall('y', -DW, PX, X0, 0, DH, plain, face=1)
dx = X0 - .12; D = [box('ed', (.16, 2 * DW + .10, DH + .06), (dx, 0, DH / 2 + .02), plain, 'move', bevel=.01, grain=False), lathe('edr', [(.40, 0), (.44, 0), (.44, .022), (.40, .022)], (dx + .078, 0, BZ), gold, 'move', 48, (0, 90, 0)), lathe('edd', [(0, 0), (.27, 0), (.27, .018), (.22, .028), (.10, .030), (0, .024)], (dx + .078, 0, BZ), gold, 'move', 40, (0, 90, 0)), sphere('edi', .055, (dx + .096, 0, BZ), red, 'move', 20, (.5, 1, 1))]
for i in range(16): a = i * math.pi / 8; D.append(extrude('edy', [(-.028, .29), (.028, .29), (0, .39 if i % 2 else .37)], .018, (dx + .088, 0, BZ), gold, 'move', rot=(90, 0, 90)) if 0 else box('edy', (.016, .034, .085), (dx + .086, .335 * math.sin(a), BZ + .335 * math.cos(a)), gold, 'move', bevel=.004, rot=(-math.degrees(a), 0, 0), grain=False))
for z in (.30, 2.02): D.append(box('edb', (.02, 2 * DW - .2, .09), (dx + .086, 0, z), trim, 'move', bevel=.006, grain=False))
o = join('eyedoor', D, 'move', (dx, 0, 0)); o['open_loc'] = (0, 0, DH + .08); empty('eye', (dx + .11, 0, BZ))
for xx, f in ((X0, 1), (X1, -1)):
    for q in (-1, 1): box('dj', (.22, .30, DH + .02), (xx + f * .10, q * (DW + .14), DH / 2 + .01), trim, bevel=.022, grain=False)
    box('dl', (.28, 2 * DW + .86, .34), (xx + f * .13, 0, DH + .17), trim, bevel=.026); box('dl2', (.20, 2 * DW + .56, .16), (xx + f * .09, 0, DH + .42), trim, bevel=.02); lathe('dsun', [(0, 0), (.20, 0), (.20, .03), (.14, .05), (0, .055)], (xx + f * .185, 0, DH + .50), gold, seg=32, rot=(0, 90 * f, 0)) if 0 else None
# pilasters, plinth, painted frieze, cornice
gx = [(-DW - .30, DW + .30)]
for z, h, d, m, nm in ((0, .28, .10, trim, 'pl'), (3.18, .12, .10, trim, 'f1'), (3.82, .12, .10, trim, 'f2'), (H - .26, .26, .20, trim, 'co')):
    lo = nm == 'pl'
    for ax, p, a0, a1, f, sd in (('x', X0, Y0, Y1, 1, 31), ('x', X1, Y0, Y1, -1, 32), ('y', Y0, X0, X1, 1, 33), ('y', Y1, X0, X1, -1, 34)): blocks(nm, ax, p, a0, a1, z, h, d, m, f, sd, .7, 1.2, skip=gx if lo and ax == 'x' else (), corner=True)
def key(ax, p, a0, a1, f, z):                                    # stepped fret in red and teal
    n = int((a1 - a0) / .52); w = (a1 - a0) / n
    for i in range(n):
        c = a0 + (i + .5) * w; m = red if i % 2 else teal
        for k, (dw, dz, ww, hh) in enumerate(((0, 0, .36, .10), (0, .12, .24, .10), (0, .24, .12, .10))): zz = z + (dz if i % 2 else .24 - dz); s = (ww, .03, hh) if ax == 'y' else (.03, ww, hh); box('fret', s, ((c, p + f * .012, zz) if ax == 'y' else (p + f * .012, c, zz)), m, bevel=.004, grain=False)
for ax, p, a0, a1, f in (('y', Y0, X0 + .2, X1 - .2, 1), ('y', Y1, X0 + .2, X1 - .2, -1), ('x', X0, Y0 + .2, Y1 - .2, 1), ('x', X1, Y0 + .2, Y1 - .2, -1)): key(ax, p, a0, a1, f, 3.45)
for x in (X0 + .26, -8.98, -6.62, X1 - .26):
    for y, f in ((Y0, 1), (Y1, -1)): box('pi', (.40, .20, 2.9), (x, y + f * .09, .28 + 1.45), plain, bevel=.02, grain=False); box('pb', (.52, .28, .30), (x, y + f * .13, .15), trim, bevel=.022, grain=False); box('pc', (.50, .27, .14), (x, y + f * .125, 3.10), trim, bevel=.02)
# pool in the middle
PCX, PCY, PW, PD, RH = CX - .1, .25, 2.1, 1.5, .40
for q in (-1, 1): box('pr', (PW + .36, .20, RH), (PCX, PCY + q * (PD / 2 + .08), RH / 2), trim, bevel=.022); box('pr', (.20, PD - .04, RH), (PCX + q * (PW / 2 + .08), PCY, RH / 2), trim, bevel=.022)
slab(PCX - PW / 2, PCX + PW / 2, PCY - PD / 2, PCY + PD / 2, .03, tex('mossy_sandstone', 1.2, key='poolbed', nor=.8), name='bed'); empty('pool', (PCX, PCY, .03), w=PW - .04, d=PD - .04); empty('float', (PCX + .30, PCY + .20, .30))
# the water table on the north wall
TX, TW, TD, TZ = -7.8, 1.24, .92, .92; TY = Y1 - TD / 2
box('wt', (TW, TD, TZ - .16), (TX, TY, (TZ - .16) / 2), plain, bevel=.018, grain=False); box('wt2', (TW + .14, TD + .10, .10), (TX, TY - .04, TZ - .115), trim, bevel=.02)
for q in (-1, 1): box('wr', (.10, TD + .06, .16), (TX + q * (TW / 2 + .01), TY - .03, TZ + .012), trim, bevel=.014)
box('wrf1', (1.0, .07, .13), (TX - .13, Y1 - TD - .012, TZ - .005), trim, bevel=.012); box('wrf2', (.17, .07, .13), (TX + .585, Y1 - TD - .012, TZ - .005), trim, bevel=.012, grain=False)
empty('grid', (TX, TY, TZ - .062))
for n, x, y in (('ch_s', -.5, 0), ('ch_c', 0, 0), ('ch_t', .5, 0)):  # one of each channel stone, copied by the game
    B = [box(n, (.270, .270, .020), (TX + x, TY, .60), plain, 'dyn', bevel=.003, grain=False)]; g = .046; w = (.270 - 2 * g) / 2; e = .135 - w / 2
    def bl(cx, cy, sx, sy): B.append(box(n, (sx, sy, .036), (TX + x + cx, TY + cy, .628), trim, 'dyn', bevel=.005, grain=False))
    if n == 'ch_s': bl(-e, 0, w, .270); bl(e, 0, w, .270)
    if n == 'ch_c': bl(-e, 0, w, .270); bl(w / 2 - g + .046 - .0, -e, .270 - w, w); bl(e, e, w, w)
    if n == 'ch_t': bl(-e, 0, w, .270); bl(e, -e, w, w); bl(e, e, w, w)
    join(n, B, 'dyn', (TX + x, TY, .60))
# spout and outlet either end of the grid
model('lion_head', (TX - .435, Y1 - .10, 1.24), 0, .8, budget=5000) if 0 else None
box('sp', (.30, .24, .26), (TX - .435, Y1 - .12, 1.16), trim, bevel=.03, grain=False); cyl('sp2', .035, .10, (TX - .435, Y1 - .27, 1.13), bronze, seg=20, rot=(90, 0, 0)); empty('spout', (TX - .435, Y1 - .30, 1.12)); box('lip', (.16, .16, .05), (TX + .435, Y1 - TD - .10, TZ - .06), trim, bevel=.01); empty('lip', (TX + .435, Y1 - TD - .19, TZ - .02))
for q in (-1, 1): box('gut', (.05, .92, .035), (TX + .435 + q * .075, (Y1 - TD - .07 + PCY + PD / 2 + .19) / 2, .0165), trim, bevel=.008)
empty('gutter', (TX + .435, (Y1 - TD - .07 + PCY + PD / 2 + .19) / 2, .016))
# shadow wall: brazier, twisted bronze, pale panel
LX, LY = -7.8, -1.02; brazier('shfire', LX, LY, trim, bronze, coal); box('shp', (1.96, .05, 1.96), (LX, Y0 + .02, 1.62), tex('sandstone_blocks_08', 4, tint=(.80, .66, .45), key='palewall', nor=.3), bevel=0)
for q in (-1, 1): box('shj', (.14, .13, 2.24), (LX + q * 1.04, Y0 + .06, 1.62), trim, bevel=.016, grain=False); box('shh', (1.94, .13, .14), (LX, Y0 + .06, 1.62 + q * 1.05), trim, bevel=.016)
empty('shadow', (LX, Y0 + .047, 1.62)); SY = -1.90; lathe('sb', [(0, 0), (.30, 0), (.30, .08), (.20, .13), (.16, .22), (.16, .62), (.24, .72), (.27, .74), (.27, .78), (0, .78)], (LX, SY, 0), trim, seg=8, smooth=20)
join('ring_out', [lathe('ro', [(.185, 0), (.262, 0), (.262, .035), (.185, .035)], (LX, SY, .782), bronze, 'dyn', 48)] + [sphere('rk', .016, (LX + .275 * math.cos(k * math.pi / 4), SY + .275 * math.sin(k * math.pi / 4), .80), gold, 'dyn', 12) for k in range(8)], 'dyn', (LX, SY, .782)); join('ring_in', [lathe('ri', [(0, 0), (.178, 0), (.178, .050), (.165, .058), (0, .058)], (LX, SY, .782), gold, 'dyn', 48)], 'dyn', (LX, SY, .782))
# niche with a sliding stone
wall('x', NX + .24, Y0 - .34, Y0, NZ - .24, NZ + .24, plain, face=-1); wall('x', NX - .24, Y0 - .34, Y0, NZ - .24, NZ + .24, plain, face=1); slab(NX - .24, NX + .24, Y0 - .34, Y0, NZ - .24, plain); slab(NX - .24, NX + .24, Y0 - .34, Y0, NZ + .24, plain, up=False); wall('y', Y0 - .34, NX - .24, NX + .24, NZ - .24, NZ + .24, plain, face=1)
o = join('nichedoor2', [box('nd', (.53, .07, .53), (NX, Y0 - .082, NZ), trim, 'move', bevel=.008, grain=False), lathe('ndb', [(0, 0), (.13, 0), (.13, .02), (.10, .035), (0, .035)], (NX, Y0 - .048, NZ), gold, 'move', 32, (-90, 0, 0))], 'move', (NX, Y0 - .082, NZ)); o['open_loc'] = (0, 0, .56)
for q in (-1, 1): box('nj', (.10, .07, .62), (NX + q * .30, Y0 + .03, NZ), trim, bevel=.012, grain=False)
box('nl', (.76, .09, .11), (NX, Y0 + .04, NZ + .31), trim, bevel=.014); box('ns', (.76, .14, .08), (NX, Y0 + .06, NZ - .31), trim, bevel=.014); empty('niche2', (NX, Y0 - .17, NZ - .235))
# three mirror stands
for i, (x, y) in enumerate(((-5.4, -1.9), (-9.9, 1.75), (-9.9, -1.75))):
    lathe('ms', [(0, 0), (.24, 0), (.24, .06), (.15, .12), (.10, .20), (.075, .55), (.10, .86), (.15, .92), (.15, .96), (0, .96)], (x, y, 0), trim, seg=8, smooth=20); lathe('msr', [(0, .962), (.14, .962), (.14, .985), (0, .985)], (x, y, 0), bronze, seg=36)
    P = [cyl('mt', .022, .10, (x, y, 1.035), bronze, 'dyn', 18), lathe('mtb', [(0, 0), (.115, 0), (.105, .022), (0, .026)], (x, y, .985), bronze, 'dyn', 36)]
    for a in range(-6, 7): t = -90 + a * 13; P.append(sphere('mc', .014, (x + .205 * math.cos(math.radians(t)), y, BZ + .02 + .262 * math.sin(math.radians(t)) + .0), gold, 'dyn', 10)) if 0 else None
    P.append(box('mcr', (.12, .05, .03), (x, y, 1.09), bronze, 'dyn', bevel=.006)); join(f'turn{i}', P, 'dyn', (x, y, .985))
# greenery and bits
plants([('cala', X1 - .45, -2.55, 1.2), ('fern', X0 + .5, 2.65, .7), ('weed', PCX + PW / 2 + .30, .62, 1.2), ('weed', PCX - PW / 2 - .30, -.60, 1.2), ('weed', -10.6, -2.85, 1.2), ('cala', -6.15, -2.85, 1.0)], 9)
for x, y, z, r in ((HX0 + .05, .35, 1.3, .016), (HX1 - .05, -.3, 1.0, .018), (HX1 - .06, .45, .8, .014)): vine([(x, y, H + .9), (x, y + .02, H - .1), (x + .04, y, H - z)], r, bark, int(r * 1000), .03)
model('brass_pot_01', (-4.70, -2.35, 0) if 0 else (-10.75, -1.05, 0), 30, 1.1, budget=2500); model('ceramic_vase_01', (-10.80, 1.15, 0), 10, 1.5, budget=3000)
gx, gy = -4.85, 2.0; vine([(gx, gy, 0), (gx + .02, gy, .7), (gx - .02, gy + .02, 1.22)], .045, bark, 31, .012); vine([(gx, gy, 1.02), (gx - .16, gy - .08, 1.18), (gx - .24, gy - .12, 1.20)], .022, bark, 32, .01); empty('guide', (gx - .02, gy + .02, 1.205), (0, 0, -140 + 90)); piece('fern_02', 'c', (gx, gy, 0), 0, .45, 900)
empty('spawn', (-4.75, 0, 0), (0, 0, 90))
# light
sun = lamp('SUN', (CX, 0, 9), (1, .90, .72), 10, angle=1.2); sun.rotation_euler = Vector((-.14, .12, -1)).to_track_quat('-Z', 'Y').to_euler(); lamp('AREA', (CX, 0, H + .9), (.72, .84, 1), 230, 1.4, size_y=1.2)
lamp('POINT', (LX, LY + .05, 1.15), (1, .55, .22), 60, .10)
for x, y, p in ((-5.3, 1.2, 40), (-5.3, -1.4, 40), (-10.2, 1.2, 40), (-10.2, -1.2, 40), (-7.8, 1.9, 26)): lamp('POINT', (x, y, 3.0), (1, .80, .55), p, .4)
finish_room('temple_sun', 2048, 224)
