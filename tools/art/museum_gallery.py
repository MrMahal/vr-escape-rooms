"""Midnight Museum, section 1: the grand gallery."""
from mus import *; from mus import _finish
random.seed(61); reset(); X0, X1, W, H = -3.5, 3.5, 3.0, 4.0
if not os.path.exists(f'{G}/damask_teal.png'): art2d.damask(f'{G}/damask_teal.png', (18, 62, 60), (34, 92, 84))
_lamp = lamp
def lamp(k, at, col, power, *a, **q): return _lamp(k, at, col, power * 3.4, *a, **q)
import mus; mus.lamp = lamp
paper = picture('damaskteal', f'{G}/damask_teal.png', .8); paper['tile'] = 1.0; floor = picture('checker', f'{G}/mus_checker.png', .22); floor['tile'] = 1.6
marble = tex('marble_01', 1.5, tint=(.80, .76, .69), key='galmarble', nor=.3); dark = tex('marble_01', 1.2, tint=(.10, .13, .13), key='galdark', nor=.2); wood = tex('fine_grained_wood', 1.4, tint=(.24, .11, .055), key='galwood', nor=.4); plaster = flat('plaster', (.74, .70, .62), .85); gold = flat('gold', (.86, .58, .20), .28, 1.0); bronze = flat('bronze', (.20, .13, .07), .4, .9); red = flat('velvetrope', (.36, .015, .03), .75); velvet = tex('velour_velvet', .7, tint=(.42, .03, .06), key='galvelvet', nor=.6); iron = flat('iron', (.05, .05, .055), .45, .8); felt = flat('felt', (.05, .16, .11), .95)
DW, DH, PW, PH, Z0 = .58, 2.02, 1.16, 1.92, .10; SX, SY = 1.7, .95
slab(X0, X1, -W, W, 0, floor)
for a, b, c, d in ((X0, -SX, -W, W), (SX, X1, -W, W), (-SX, SX, -W, -SY), (-SX, SX, SY, W)): slab(a, b, c, d, H, plaster, up=False, name='ceil')
wall('y', W, X0, X1, 0, H, paper, face=-1); wall('y', -W, X0, X1, 0, H, paper, face=1); wall('x', X1, -W, W, 0, H, paper, face=-1); wall('x', X0, -W, W, 0, H, paper, [(-PW / 2, PW / 2, 0, Z0 + PH)], face=1)
# skylight with the night above it
for ax, p, a0, a1, f in (('y', -SY, -SX, SX, 1), ('y', SY, -SX, SX, -1), ('x', -SX, -SY, SY, 1), ('x', SX, -SY, SY, -1)): wall(ax, p, a0, a1, H, H + .60, plaster, face=f); run(ax, p, a0 - (.12 if ax == 'y' else 0), a1 + (.12 if ax == 'y' else 0), H - .04, .10, .12, marble, -f, bevel=.012); run(ax, p, a0, a1, H + .56, .06, .05, bronze, f, bevel=.004)
for i in range(1, 5): box('sb', (.045, 2 * SY, .06), (-SX + i * 2 * SX / 5, 0, H + .56), bronze, bevel=.004)
box('sb', (2 * SX, .045, .05), (0, 0, H + .56), bronze, bevel=.004)
if not os.path.exists(f'{G}/night.png'): art2d.nightsky(f'{G}/night.png')
s = plane('nightvista', 14, 7, (0, 0, H + 2.6), picture('nightp', f'{G}/night.png', 1), 'dyn', rot=(90, 0, 0)); s['unlit'] = 1; s['nobake'] = 1
# coffers and cornice
for x in (-2.62, 2.62): box('cb', (.22, 2 * W - .3, .16), (x, 0, H - .078), plaster, bevel=.012, grain=False)
for y in (-2.0, 2.0): [box('cb', (l, .22, .15), (c, y, H - .074), plaster, bevel=.012) for c, l in ((0, 5.02), (-3.09, .72), (3.09, .72))]
for ax, p, a0, a1, f in (('y', W, X0, X1, -1), ('y', -W, X0, X1, 1), ('x', X0, -W, W, 1), ('x', X1, -W, W, -1)):
    run(ax, p, a0, a1, H - .07, .14, .16, plaster, f, bevel=.02); run(ax, p, a0, a1, H - .19, .10, .09, plaster, f, bevel=.02); run(ax, p, a0, a1, H - .26, .03, .06, gold, f, bevel=.006)
G0 = [(-.90, .90)]
panelling('y', W, X0, X1, -1, wood, top=.98); panelling('y', -W, X0, X1, 1, wood, top=.98); panelling('x', X1, -W, W, -1, wood, top=.98, gaps=[(-1.18, 1.18)]); panelling('x', X0, -W, W, 1, wood, top=.98, gaps=G0)
# the moon picture that is really a door, between marble pilasters
for q in (-1, 1):
    y = q * .98; box('pp', (.14, .34, .16), (X0 + .07, y, .08), dark, bevel=.012, grain=False); box('ps', (.10, .26, 2.26), (X0 + .05, y, 1.29), marble, bevel=.012, grain=False); box('pc', (.15, .34, .12), (X0 + .075, y, 2.47), marble, bevel=.016, grain=False); box('pg', (.115, .275, .03), (X0 + .0575, y, 2.37), gold, bevel=.004); box('pg', (.115, .275, .03), (X0 + .0575, y, .20), gold, bevel=.004)
box('pe', (.17, 2.44, .17), (X0 + .085, 0, 2.615), marble, bevel=.016); box('pe', (.22, 2.56, .06), (X0 + .11, 0, 2.73), marble, bevel=.014); box('pe', (.12, 2.30, .02), (X0 + .06, 0, 2.52), gold, bevel=.004) if 0 else None
F = []
for q in (-1, 1): F.append(box('pf', (.07, .11, PH + .22), (X0 + .055, q * (PW / 2 + .035), Z0 + PH / 2), gold, 'move', bevel=.018, grain=False)); F.append(box('pf2', (.035, .03, PH + .02), (X0 + .066, q * (PW / 2 - .032), Z0 + PH / 2), gold, 'move', bevel=.008, grain=False))
for z in (Z0 - .035, Z0 + PH + .035): F.append(box('pf', (.07, PW + .18, .11), (X0 + .055, 0, z), gold, 'move', bevel=.018))
for y in (-1, 1):
    for z in (Z0 - .035, Z0 + PH + .035): F.append(sphere('pk', .060, (X0 + .072, y * (PW / 2 + .035), z), gold, 'move', 14, (.7, 1, 1)))
F.append(box('pb', (.03, PW + .02, PH + .02), (X0 + .025, 0, Z0 + PH / 2), wood, 'move', bevel=0)); F.append(plane('mp', PW, PH, (X0 + .0425, 0, Z0 + PH / 2), picture('mus_moonp', f'{G}/mus_moon.png', .75), 'move', rot=(0, 0, 90))); o = join('moondoor', F, 'move', (X0 + .02, PW / 2 + .09, 0)); o['ghost'] = 1; empty('moon', (X0 + .05, 0, 1.4), (0, 0, 90))
PX = X0 - .70
for q in (-1, 1): wall('y', q * PW / 2, PX, X0, 0, Z0 + PH, marble, face=-q)
slab(PX, X0, -PW / 2, PW / 2, Z0 + PH, marble, up=False); slab(PX, X0, -PW / 2, PW / 2, 0, dark)
# two paintings that ought to match, behind a velvet curtain
CX = -.10
for i, q in enumerate((-1, 1)): frame('y', W, CX + q * .70, 1.70, 1.10, .92, gold, -1, back=wood, name=f'fake{i}'); piclight('y', W, CX + q * .70, 2.28, -1, gold, 7)
box('fl', (.86, .012, .15), (CX, W - .030, 1.07 + .12), gold, bevel=.003) if 0 else None
cyl('cr', .022, 3.10, (CX, W - .30, 2.66), gold, seg=16, rot=(0, 90, 0)); [sphere('ck', .045, (CX + q * 1.57, W - .30, 2.66), gold, seg=16) for q in (-1, 1)]; [box('cbk', (.04, .30, .04), (CX + q * 1.46, W - .15, 2.66), gold, bevel=.006) for q in (-1, 1)]
for nm, q in (('curtL', -1), ('curtR', 1)): o = cloth('y', (CX + q * .715, W - .275, 2.632), 1.43, 1.60, velvet, -1, folds=11, amp=.024, kind='move'); o.name = nm; set_origin(o, (CX + q * 1.43, W - .30, 2.632))
empty('curtain', (CX, W - .33, 1.75))
# the restorer's bench
BX = -1.30; box('wt', (1.90, .74, .05), (BX, -W + .47, .85), wood, bevel=.012); box('wf', (1.86, .68, .006), (BX, -W + .47, .8775), felt, bevel=0)
for q in (-1, 1):
    for r in (-1, 1): box('wl', (.075, .075, .825), (BX + q * .87, -W + .47 + r * .30, .4125), wood, bevel=.008, grain=False)
box('wa', (1.70, .03, .17), (BX, -W + .47 - .30, .74), wood, bevel=.004); [box('wa', (.03, .60, .17), (BX + q * .87, -W + .47, .74), wood, bevel=.004) for q in (-1, 1)]
for a, b in ((-.835, -.285), (.285, .835)): box('wa', (b - a, .03, .17), (BX + (a + b) / 2, -W + .77, .74), wood, bevel=.004)
box('wr', (1.70, .03, .008), (BX, -W + .77, .826), wood, bevel=0) if 0 else None
DZ = .74; D = [box('df', (.560, .026, .160), (BX, -W + .782, DZ), wood, 'move', bevel=.006), box('db', (.52, .44, .012), (BX, -W + .55, DZ - .060), wood, 'move', bevel=0)] + [box('ds', (.012, .44, .10), (BX + q * .254, -W + .55, DZ - .010), wood, 'move', bevel=0) for q in (-1, 1)] + [box('dk', (.52, .012, .10), (BX, -W + .334, DZ - .010), wood, 'move', bevel=0), sphere('dh', .018, (BX, -W + .808, DZ), gold, 'move', 14)]; o = join('drawer', D, 'move', (BX, -W + .55, DZ - .054)); o['open_loc'] = (0, .30, 0)
empty('vase', (BX, -W + .44, .881), (0, 0, 180)); empty('torch', (BX, -W + .60, DZ - .052), (0, 0, 180))
model('desk_lamp_arm_01', (BX - .74, -W + .30, .881), 160, .85, budget=4500); model('binder_notebook', (BX + .72, -W + .30, .881), 200, .8, budget=2500) if os.path.exists(f'{ASSETS}/models/binder_notebook') else None
frame('y', -W, BX, 2.10, 1.24, .62, gold, 1, picture('mus_oil_jungle', f'{G}/mus_oil_jungle.png', .7)); piclight('y', -W, BX, 2.53, 1, gold, 5)
# the alarm keypad
KX = 1.25; box('kb', (.54, .05, .74), (KX, -W + .045, 1.45), iron, bevel=.012, grain=False); empty('keypad', (KX, -W + .0715, 1.45), (0, 0, 180)); cyl('kc', .012, 1.62, (KX, -W + .034, 2.63), iron, seg=10); box('kj', (.12, .05, .08), (KX, -W + .045, 1.86), iron, bevel=.006)
# front doors, shut for the night
for q in (-1, 1): box('dj', (.16, .20, 2.72), (X1 - .08, q * 1.08, 1.36), marble, bevel=.016, grain=False); y = q * .49; box('dr', (.06, .968, 2.70), (X1 - .05, y, 1.37), wood, bevel=.008, grain=False); [box('dp', (.022, .74, h), (X1 - .09, y, z), wood, bevel=.010, grain=False) for z, h in ((.52, .66), (1.42, .86), (2.30, .56))]; cyl('dh', .016, .42, (X1 - .125, q * .10, 1.20), gold, seg=14); [box('dhk', (.05, .02, .02), (X1 - .10, q * .10, z), gold, bevel=.003) for z in (1.03, 1.37)]; [box('dg', (.012, .78, .02), (X1 - .102, y, z), gold, bevel=.003) for z in ()]
box('dl', (.20, 2.46, .22), (X1 - .10, 0, 2.83), marble, bevel=.018); box('dl', (.26, 2.60, .07), (X1 - .13, 0, 2.975), marble, bevel=.016); box('dth', (.12, 1.96, .02), (X1 - .06, 0, .010), marble, bevel=.004)
for y, n, w, h in ((-1.98, 'garden', 1.06, .80), (1.98, 'lake', 1.06, .80)): frame('x', X1, y, 1.86, w, h, gold, -1, picture(f'mus_oil_{n}', f'{G}/mus_oil_{n}.png', .7)); piclight('x', X1, y, 2.38, -1, gold, 5)
frame('y', W, 2.55, 1.78, .86, .86, gold, -1, picture('mus_oil_saturn', f'{G}/mus_oil_saturn.png', .7)); piclight('y', W, 2.55, 2.34, -1, gold, 5); frame('y', W, -2.62, 1.78, 1.08, .54, gold, -1, picture('mus_oil_dusk', f'{G}/mus_oil_dusk.png', .7)); piclight('y', W, -2.62, 2.18, -1, gold, 4); model('fancy_picture_frame_02', (2.62, -W, 1.80), 180, 1.05, budget=5000); piclight('y', -W, 2.62, 2.30, 1, gold, 4)
# the star of the show, roped off
plinth(0, 0, .80, .74, dark, gold); box('cu', (.36, .36, .05), (0, 0, .825), velvet, bevel=.02); glass = flat('caseglass', (.9, .95, 1), .05); 
for q in (-1, 1):
    for r in (-1, 1): box('ce', (.018, .018, .44), (q * .283, r * .283, 1.02), gold, bevel=.002, grain=False)
for q in (-1, 1): [box('ce', (.584, .018, .018), (0, q * .283, z), gold, bevel=.002) for z in (.809, 1.231)]; [box('ce', (.018, .548, .018), (q * .283, 0, z), gold, bevel=.002) for z in (.809, 1.231)]
g = []
for q in (-1, 1): g.append(plane('gp', .55, .41, (0, q * .286, 1.02), glass, 'dyn', rot=(0, 0, 90 + 90 * q))); g.append(plane('gp', .55, .41, (q * .286, 0, 1.02), glass, 'dyn', rot=(0, 0, 90 * q)))
g.append(plane('gp', .55, .55, (0, 0, 1.2335), glass, 'dyn', rot=(-90, 0, 0))); o = join('case_glass', g, 'dyn'); o['nobake'] = 1; empty('fakegem', (0, 0, .852), (0, 0, 90)); box('lbl', (.012, .34, .11), (.317, 0, .56), gold, bevel=.003); empty('caselabel', (.3235, 0, .56), (0, 0, 90))
C = [(-.80, -.80), (.80, -.80), (.80, .80), (-.80, .80)]; [post(x, y, gold) for x, y in C]; [rope(C[i], C[(i + 1) % 4], red, gold) for i in range(4)]
# sculpture
for y, m, s, r in ((1.86, 'marble_bust_01', 1.25, 90), (-1.86, 'lion_head', 1.45, 90)): plinth(X0 + .36, y, 1.02, .46, dark, gold); model(m, (X0 + .36, y, 1.02), r, s, budget=7000)
plinth(2.72, 2.28, .78, .62, marble, gold); model('horse_statue_01', (2.72, 2.28, .78), 210, 3.9, budget=7000); plinth(2.62, -2.22, .12, 1.36, dark) if 0 else box('gsb', (1.34, 1.34, .12), (2.72, -2.18, .06), dark, bevel=.016); model('gothic_statue', (2.76, -2.58, .137), 0, .78, budget=8000)
GX, GY = 1.52, 1.52; plinth(GX, GY, .98, .42, marble, gold); empty('guide', (GX, GY, .981), (0, 0, 100))
for x, y in ((-2.6, 2.66), (-.55, 0)): plinth(x, y, .70, .36, dark, gold) if y else None; model('antique_ceramic_vase_01', (x, y, .70), 40, 1.35, budget=5000) if y else None
# light
lamp('AREA', (0, 0, H + .50), (.46, .62, 1), 60, 3.2, (0, 0, 0), size_y=1.7)
for x, y in ((-2.62, -2.5), (-2.62, 0), (-2.62, 2.5), (2.62, -2.5), (2.62, 0), (2.62, 2.5)): lathe('dl', [(0, 0), (.05, 0), (.07, -.02), (.055, -.02), (.05, -.006), (0, -.006)], (x, y, H - .157), gold, seg=20); lamp('POINT', (x, y, H - .30), (1, .80, .56), 10, .06)
lamp('SPOT', (0, 0, H + .3), (.80, .88, 1), 70, .12, (0, 0, 0)); lamp('AREA', (X0 + .55, 0, 2.62), (1, .82, .56), 12, 1.0, (0, 30, 0), size_y=.1) if 0 else None; lamp('POINT', (BX - .4, -W + .75, 1.45), (1, .78, .5), 5, .08); lamp('POINT', (X0 + 1.1, 0, 2.5), (1, .82, .58), 8, .08)
finish_room('museum_gallery', 2048, 224)
