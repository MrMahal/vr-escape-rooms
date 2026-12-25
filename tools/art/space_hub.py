"""Halcyon Station, section 1: the crew deck, with the big window."""
from space import *; from space import _finish
random.seed(51); reset(); M = mats()
X0, X1, W, H, LO, HI = -3.5, 3.5, 2.9, 2.9, .35, .62; D = (.60, 2.10, .24)
WIN = (-.58, 1.98, .95, 2.12)
shellroom(X0, X1, W, H, LO, HI, M, north=[WIN]); endwall(X0, 1, W, H, LO, HI, M, D); endwall(X1, -1, W, H, LO, HI, M)
window('y', 1, W, *WIN, M, bars=1)
# the way on: two sliding leaves
doorframe(X0, 1, M, *D); tunnel(X0 - .70, X0, M, *D); leaves(X0 - .16, M, *D)
# the airlock you came through, shut
A = hatch(.72, 2.08, .30); doorframe(X1, -1, M, .72, 2.08, .30, .12); panel('ald', 'x', X1 - .001, [(y, max(z, .004)) for y, z in A], .05, M['grey'], -1, holes=[circle(.24, 28, 0, 1.52)[::-1]], bevel=.004)
panel('alp', 'x', X1 - .002, circle(.25, 28, 0, 1.52), .012, M['black'], -1); lathe('alr', [(.235, 0), (.30, 0), (.30, .03), (.275, .045), (.25, .045), (.235, .03)], (X1 - .05, 0, 1.52), M['steel'], seg=32, rot=(0, -90, 0)); [sphere('alb', .012, (X1 - .098, .272 * math.cos(k * math.pi / 5), 1.52 + .272 * math.sin(k * math.pi / 5)), M['dark'], seg=8) for k in range(10)]
lathe('alw', [(.17, -.014), (.198, -.014), (.198, .014), (.17, .014), (.17, -.014)], (X1 - .13, 0, .92), M['orange'], seg=30, rot=(0, 90, 0)); cyl('alh', .032, .10, (X1 - .10, 0, .92), M['steel'], seg=16, rot=(0, 90, 0)); [box('als', (.018, .35, .022), (X1 - .13, 0, .92), M['orange'], bevel=.004, rot=(k * 60, 0, 0)) for k in range(3)]; box('alz', (.012, 1.16, .16), (X1 - .056, 0, .25), M['hazard'], bevel=0)
# window seat with padded cushions
box('seat', (2.56, .56, .36), (.70, W - .44, .18), M['shell'], bevel=.014); [box('cush', (.62, .52, .10), (.70 + (i - 1.5) * .635, W - .44, .41), M['pad'], bevel=.035) for i in range(4)]; box('seatl', (2.4, .012, .02), (.70, W - .724, .30), M['cool'], bevel=0)
model('rubber_duck_toy', (1.62, W + .06, .962), 200, .62, budget=2000); model('boombox', (1.55, W - .42, .46), 15, .62, budget=4000); model('potted_plant_04', (-.25, W + .05, .962), 30, .9, budget=5000)
# power board on the south wall
screenbox('gridb', 'y', -W, -1.40, 1.40, 1.04, 1.04, M, 1, .06); empty('grid', (-1.40, -W + .064, 1.40), (0, 0, 180)); plaque('y', -W, -1.40, 2.10, .62, .15, 'spc_s1', 1)
for k in (-1, 1): cyl('cbl', .016, .40, (-1.40 + k * .30, -W + .03, .68), M['rubber'], seg=10); box('jb', (.16, .07, .12), (-1.40 + k * .30, -W + .04, .46), M['steel'], bevel=.01)
model('utility_box_02', (-2.72, -W + .107, 1.12), 180, .5, budget=4000)
# lockers
for i in range(3):
    x = .98 + i * .44; box('lk', (.425, .50, 1.94), (x, -W + .32, .99), M['shell'], bevel=.012); box('lkd', (.36, .014, 1.72), (x, -W + .574, 1.02), M['grey'], bevel=.004); box('lkh', (.022, .034, .18), (x + .13, -W + .59, 1.02), M['orange'], bevel=.006)
    [box('lkv', (.20, .010, .012), (x, -W + .584, 1.62 + j * .035), M['black'], bevel=0) for j in range(4)]
model('medical_box', (1.20, -W + .34, 1.962), 170, .9, budget=3000); model('metal_toolbox', (1.70, -W + .34, 1.962), 10, .75, budget=3000)
# Pip's song table in the middle
SX, SY = .30, .10; lathe('st', [(0, 0), (.34, 0), (.34, .05), (.20, .12), (.16, .30), (.16, .60), (.30, .74), (.46, .80), (.48, .83), (.48, .86), (.44, .875), (0, .875)], (SX, SY, 0), M['shell'], seg=36, smooth=35); lathe('stg', [(.482, .832), (.492, .836), (.492, .852), (.482, .856)], (SX, SY, 0), M['cool'], seg=36); lathe('sto', [(.165, .40), (.175, .41), (.175, .47), (.165, .48)], (SX, SY, 0), M['orange'], seg=36); empty('signal', (SX, SY, .877), (0, 0, 90))
# cargo table
CX, CY = -2.30, 1.86; box('ct', (1.62, 1.02, .05), (CX, CY, .80), M['dark'], bevel=.01); [box('cte', (1.66, .03, .07), (CX, CY + q * .515, .80), M['orange'], bevel=.008) for q in (-1, 1)]; [box('cte', (.03, 1.0, .07), (CX + q * .815, CY, .80), M['orange'], bevel=.008) for q in (-1, 1)]
for i in (-1, 1):
    box('ctl', (.09, .80, .76), (CX + i * .66, CY, .395), M['shell'], bevel=.012); 
box('ctb', (1.24, .05, .30), (CX, CY + .30, .30), M['steel'], bevel=.008); empty('cargo', (CX, CY, .826), (0, 0, 0))
model('plastic_crate_01', (CX - .22, CY + .02, 0), 0, .8, budget=3000) if 0 else None
# bits and pieces
model('plastic_crate_03', (2.86, 1.72, 0), 8, 1.0, budget=4000); model('plastic_crate_01', (2.88, 1.70, .30), 98, .8, budget=3000) if 0 else None; model('korean_fire_extinguisher_01', (3.12, -1.22, 0), -90, 1.0, budget=3500); model('industrial_storage_cart', (2.62, -2.0, 0), 90, .9, budget=6000) if 0 else None
GX, GY = -2.98, -1.40; lathe('gp', [(0, 0), (.20, 0), (.20, .05), (.12, .10), (.09, .20), (.09, .70), (.16, .80), (.19, .82), (.19, .86), (0, .86)], (GX, GY, 0), M['shell'], seg=30); lathe('gpl', [(.192, .826), (.202, .83), (.202, .848), (.192, .852)], (GX, GY, 0), M['warm'], seg=30); empty('guide', (GX, GY, .862), (0, 0, 60))
plaque('x', X0, 1.38, 1.62, .56, .28, 'spc_s2', 1); screenbox('st1', 'x', X0, -1.42, 1.56, .52, .34, M, 1, .05); empty('status', (X0 + .056, -1.42, 1.56), (0, 0, 90))
pipes('y', W - .05, X0, X1, (.46, .56), .026, (M['orange'], M['steel']), M['dark']); pipes('y', -W + .05, X0, X1, (.44,), .030, (M['steel'],), M['dark'])
# ceiling: long lamp and ducts
box('cl', (5.6, .36, .05), (0, 0, H - .035), M['dark'], bevel=.01); [box('clg', (1.6, .20, .02), (x, 0, H - .066), M['warm'], bevel=0) for x in (-1.85, 0, 1.85)]
for s in (-1, 1): cyl('duct', .10, X1 - X0, (0, s * 1.10, H - .06), M['steel'], seg=20, rot=(0, 90, 0)); [cyl('dr', .108, .05, (-3.0 + i * 1.0, s * 1.10, H - .06), M['dark'], seg=20, rot=(0, 90, 0)) for i in range(7)]
model('security_camera_01', (3.2, 2.0, 2.45), 215, 1.0, budget=2500) if 0 else None
o = backdrop('vista', 40, -45, 50, 20, 160, (0, 0, 0), picture('spc_saturnp', f'{G}/spc_saturn.png', 1), n=60)
for s in (-1, 1): lamp('AREA', (0, s * 2.18, 2.36), (.60, .80, 1), 30, 6.2, (s * 38, 0, 0), size_y=.12)
for x in (-1.85, 0, 1.85): lamp('AREA', (x, 0, H - .10), (1, .80, .58), 15, 1.5, (0, 0, 0), size_y=.2)
lamp('AREA', (.7, W + .5, 1.6), (1, .74, .50), 26, 2.4, (-90, 0, 0), size_y=1.0); lamp('POINT', (X0 + .5, 0, 2.3), (1, .50, .20), 7, .12); lamp('POINT', (.7, W - .80, .28), (.62, .84, 1), 3, .1)
empty('spawn', (2.6, 0, 0), (0, 0, 90)); finish_room('space_hub', 2048, 224)
