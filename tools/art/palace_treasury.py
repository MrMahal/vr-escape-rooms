"""Maharaja's Palace, section 2: the treasury, a hall of mirrors."""
from palace import *; from palace import _finish
random.seed(42); reset()
X0, X1, W, SP, RI = -11.2, -4.2, 2.9, 2.55, 1.25; CX = (X0 + X1) / 2
_lamp = lamp
def lamp(k, at, col, power, *a, **q): return _lamp(k, at, col, power * 4.6, *a, **q)
marble = tex('marble_01', 1.5, tint=(.72, .66, .58), key='palmarble2', nor=.3); floor = tex('marble_01', 1.0, tint=(.34, .33, .33), key='palfloor2', nor=.2); ruby = picture('pal_ruby', f'{G}/pal_ruby.png', .75); ruby['tile'] = .95; gold = flat('gold', (.86, .58, .20), .26, 1.0); mirror = tex('pal_mirror', 1.5, key='mirrormosaic', nor=1.0); wood = tex('lacquered_cherry_wood', 1.0, tint=(.26, .10, .05), key='palwood', nor=.3); glow = flat('lampglow', (1, .62, .25), .5, 0, (1, .50, .16), 5.0); teal = flat('teal', (.03, .17, .19), .35); dark = flat('darkhole', (.012, .010, .014), 1); red = flat('palred', (.33, .035, .05), .45); silk = tex('velour_velvet', .8, tint=(.06, .10, .32), key='palsilk2', nor=.5); coin = flat('coin', (.92, .64, .22), .24, 1.0)
DW, DS, DR = .58, 1.62, .70
slab(X0, X1, -W, W, 0, floor); 
def end(x, f): P = [(-W, 0), (-DW - .04, 0)] + cusp(DW + .04, DS, DR + .04)[::-1][1:-1] + [(DW + .04, 0), (W, 0)] + arc(W, SP, RI, 32); panel('ew', 'x', x - f * .02, P, .02, ruby, f)
end(X0, 1); end(X1, -1); NX = (-10.35, -5.05); NW, NS, NR, NZ = .42, 1.72, .42, 1.02
panel('nw', 'y', W + .02, [(X0, 0), (X1, 0), (X1, SP), (X0, SP)], .02, ruby, -1, holes=[pol2(cuspcut(NW + .03, NS, NR + .03, 7, foot=NZ - .02, dip=.05), c) for c in NX] + [[(CX - .60, 1.62 + .60), (CX + .60, 1.62 + .60), (CX + .60, 1.62 - .60), (CX - .60, 1.62 - .60)]])
panel('sw', 'y', -W - .02, [(X0, 0), (X1, 0), (X1, SP), (X0, SP)], .02, ruby, 1, holes=[pol2(cuspcut(NW + .03, NS, NR + .03, 7, foot=NZ - .02, dip=.05), c) for c in NX])
vault('vault', X0, X1, W, SP, RI, mirror)
for x in (X0 + .16, -8.95, -6.45, X1 - .16): rib(x, W, SP, RI, .24, .11, marble, foot=0); [box('rb', (.32, .20, .235), (x, q * (W - .10), .1175), marble, bevel=.02, grain=False) for q in (-1, 1)]; [lathe('rg', [(.045, 0), (.060, .02), (.045, .04)], (x, q * (W - .13), 2.3), gold, seg=16) for q in (-1, 1)]
# niches: mirrored backs, gilt edges, treasure on the shelf
for s in (-1, 1):
    ax = s * W
    for c in NX:
        reveal('y', ax, c, NW, NS, NR, .34, marble, -s, foot=NZ, lobes=7) if 0 else None; A = pol2(cusp(NW, NS, NR, 7, foot=NZ, dip=.05), c); v = []
        for a, z in A: v += [(a, ax, z), (a, ax + s * .34, z)]
        o = mesh('nrev', v, [(i * 2, i * 2 + 1, i * 2 + 3, i * 2 + 2) for i in range(len(A) - 1)], marble)
        if o.data.polygons[0].normal.x > 0: o.data.flip_normals()
        panel('nb', 'y', ax + s * .34, [(c - .50, .96), (c + .50, .96), (c + .50, 2.24), (c - .50, 2.24)], .012, mirror, -s); box('ns', (2 * NW + .10, .40, .06), (c, ax + s * .15, NZ - .029), marble, bevel=.008)
        P = pol2(cusp(NW, NS, NR, 7, foot=NZ, dip=.05), c); k = len(P) // 2; H0 = NS + NR + .12
        for O in ([(c + NW + .12, NZ), (c + NW + .12, H0), (c, H0), P[k]] + P[:k][::-1], [(c - NW - .12, H0), (c - NW - .12, NZ)] + P[k + 1:][::-1] + [P[k], (c, H0)]): panel('nf', 'y', ax, O, .05, marble, -s)
        box('nl', (2 * NW + .36, .10, .05), (c, ax - s * .034, NZ - .075), gold, bevel=.01)
def shelf(c, s, y=.16): return (c, s * (W + y), NZ + .001)
x, y, z = shelf(NX[0], 1); model('brass_goblets', (x, y - .04, z), 0, 1.0, budget=5000); x, y, z = shelf(NX[1], 1); model('carved_wooden_elephant', (x, y, z), 200, 1.5, budget=5000)
x, y, z = shelf(NX[0], -1); model('brass_vase_03', (x, y, z), 0, 1.0, budget=2500); x, y, z = shelf(NX[1], -1); model('brass_pot_01', (x, y, z), 30, 1.0, budget=3500)
# skirting and rails
for s in (-1, 1): band('y', s * W, X0, X1, 0, .20, .05, marble, -s); band('y', s * W, X0, X1, SP - .10, .05, .06, gold, -s); band('y', s * W, X0, X1, SP - .05, .13, .12, marble, -s); band('y', s * W, X0, X1, .20, .02, .055, gold, -s)
for x, f in ((X0, 1), (X1, -1)): band('x', x, -W, W, 0, .20, .05, marble, f, [(-DW - .20, DW + .20)]); band('x', x, -W, W, .20, .02, .055, gold, f, [(-DW - .20, DW + .20)])
# way in from the court
archway('x', X1, 0, DW, DS, DR, .20, .09, marble, -1)
# mirror door that sinks into the floor
archway('x', X0, 0, DW, DS, DR, .20, .11, marble, 1); reveal('x', X0, 0, DW, DS, DR, .72, marble, 1); slab(X0 - .72, X0, -DW, DW, 0, floor); band('x', X0, -DW - .24, DW + .24, DS + DR + .16, .045, .14, gold, 1)
A = cusp(DW - .006, DS, DR, foot=.004); o = panel('md', 'x', X0 - .16, A, .06, mirror, 1, kind='move'); a2 = cusp(DW - .05, DS, DR - .06, foot=.05); m = len(A) // 2; Q = [o]
Q += [lathe('mh', [(.05, 0), (.05, .02), (.10, .03), (.12, .012), (.12, 0)], (X0 - .10, 0, 1.45), gold, 'move', seg=32, rot=(0, 90, 0)), sphere('mj', .055, (X0 - .10, 0, 1.45), red, 'move', 20, (.5, 1, 1))]; Q += [box('me', (.02, .03, DS - .05), (X0 - .093, q * (DW - .035), DS / 2 + .02), gold, 'move', bevel=.004, grain=False) for q in (-1, 1)] + [box('me', (.02, 2 * DW - .10, .03), (X0 - .093, 0, .05), gold, 'move', bevel=.004)]
o = join('mirrordoor', Q, 'move', (X0 - .13, 0, 0)); o['open_loc'] = (0, 0, -2.42); o['ghost'] = 1
# jewel cabinet in the north wall
for q in (-1, 1): box('jf', (.09, .10, 1.38), (CX + q * .645, W - .035, 1.62), gold, bevel=.014, grain=False); box('jh', (1.20, .10, .09), (CX, W - .035, 1.62 + q * .645), gold, bevel=.014)
box('jb', (1.24, .02, 1.24), (CX, W + .075, 1.62), silk, bevel=0)
for q in (-1, 1): box('js', (.012, .10, 1.20), (CX + q * .600, W + .022, 1.62), wood, bevel=0, grain=False); box('js', (1.20, .10, .012), (CX, W + .022, 1.62 + q * .600), wood, bevel=0)
for i in range(1, 4): t = -.60 + i * .30; box('jd', (.014 if i != 2 else .026, .030, 1.19), (CX + t, W + .050, 1.62), gold, bevel=.003, grain=False); box('jd', (1.19, .028, .014 if i != 2 else .026), (CX, W + .050, 1.62 + t), gold, bevel=.003)
for r in range(4):
    for c in range(4): empty(f'gem{r * 4 + c}', (CX - .45 + c * .30, W + .040, 1.62 + .45 - r * .30), (0, 0, 0))
for i in range(5): sphere('jk', .05 if i == 2 else .036, (CX + (i - 2) * .26, W - .05, 2.36 + (.05 if i == 2 else 0)), gold, seg=16)
empty('gemkey', (CX, W - .092, .84)); box('gk', (1.10, .02, .20), (CX, W - .075, .84), wood, bevel=.006); box('gkb', (1.0, .08, .05), (CX, W - .04, .84), wood, bevel=0)
# the treasurer's desk on the south side, with the ledger board above
DX, DY = CX, -W + .46; box('dt', (1.90, .72, .05), (DX, DY, .82), wood, bevel=.01); box('dm', (1.84, .66, .02), (DX, DY, .852), silk, bevel=.003)
for q in (-1, 1): box('dp', (.42, .60, .77), (DX + q * .70, DY, .40), wood, bevel=.012, grain=False); [panel('dk', 'y', DY + .30, [(DX + q * .70 - .16, z), (DX + q * .70 + .16, z), (DX + q * .70 + .16, z + .20), (DX + q * .70 - .16, z + .20)], .012, red, 1) for z in (.10, .34, .56)]; [sphere('dn', .016, (DX + q * .70, DY + .322, z + .10), gold, seg=12) for z in (.10, .34, .56)]
box('lb', (1.72, .05, 1.06), (CX, -W + .025, 1.80), wood, bevel=.012); empty('ledger', (CX, -W + .052, 1.80), (0, 0, 180))
for q in (-1, 1): box('lbg', (1.76, .03, .035), (CX, -W + .045, 1.80 + q * .535), gold, bevel=.006); box('lbg', (.035, .03, 1.10), (CX + q * .865, -W + .045, 1.80), gold, bevel=.006, grain=False)
lathe('sc', [(0, 0), (.12, 0), (.12, .015), (.05, .035), (.016, .07), (.014, .335), (.026, .355), (0, .375)], (DX, DY - .06, .862), gold, seg=28); empty('beam', (DX, DY - .06, .862 + .350), (0, 0, 180)); 
for i in range(4): empty(f'coins{i}', (DX + .56 - i * .24 + (0 if i < 2 else -.0), DY + .20, .862), (0, 0, 180)) if 0 else empty(f'coins{i}', (DX + .72 - (i % 2) * .22, DY + (.17 if i < 2 else -.09), .862), (0, 0, 180))
empty('bell', (DX - .66, DY + .10, .862), (0, 0, 180)); empty('price', (DX - .30, DY + .27, .862), (0, 0, 180))
# perfume table, near the way out
TX, TY = -9.55, 1.38; lathe('pt', [(0, 0), (.24, 0), (.24, .03), (.15, .07), (.06, .16), (.055, .56), (.09, .68), (.20, .76), (.50, .785), (.54, .80), (.54, .835), (0, .835)], (TX, TY, 0), marble, seg=48); lathe('ptg', [(.542, .806), (.552, .812), (.552, .824), (.542, .830)], (TX, TY, 0), gold, seg=48)
for i, (a, r) in enumerate(((-150, .27), (-90, .30), (-30, .27))): empty(f'jug{i}', (TX + r * math.cos(rad(a)), TY + r * math.sin(rad(a)), .836), (0, 0, 0))
empty('attarcard', (TX, TY + .28, .836), (0, 0, 0)); empty('lotus', (TX, TY + .06, .836))
# heaps of treasure
r = random.Random(5)
def heap(x, y, R, h, n):
    lathe('mound', [(R, 0), (R * .82, h * .22), (R * .55, h * .62), (R * .25, h * .92), (0, h)], (x, y, 0), coin, seg=22)
    for i in range(n): a = r.uniform(0, 6.283); q = r.uniform(.05, 1.12) * R; t = q / R; zz = max(.006, .9 * h * max(0, 1 - t) ** .85) + .006; cyl('cn', .021, .005, (x + q * math.cos(a), y + q * math.sin(a), zz), coin, seg=10, rot=(r.uniform(-34, 34), r.uniform(-34, 34), 0))
heap(-10.55, -2.05, .46, .34, 70); heap(-4.85, 2.15, .40, .30, 60); model('treasure_chest', (-10.45, -2.42, 0), 215, 1.0, budget=6000); model('treasure_chest', (-4.78, -2.32, 0), 142, 1.0, budget=6000); heap(-5.25, -1.92, .22, .10, 26)
model('brass_vase_01', (-4.78, 2.52, 0), 0, 1.6, budget=3000); model('brass_pot_02', (-10.72, 2.45, 0), 0, 1.4, budget=3000) if 1 else None
sx, sy = -6.05, 1.95; lathe('gs', [(0, 0), (.17, 0), (.17, .04), (.10, .09), (.07, .16), (.07, .72), (.10, .80), (.15, .84), (.15, .88), (0, .88)], (sx, sy, 0), marble, seg=28); lathe('gsg', [(.072, .44), (.090, .46), (.072, .48)], (sx, sy, 0), gold, seg=24); empty('guide', (sx, sy, .882), (0, 0, 20))
# rug down the middle, lamps
box('rug', (4.2, 1.30, .012), (-7.7, 0, .006), red, bevel=.003); box('rug2', (4.0, 1.10, .004), (-7.7, 0, .013), silk, bevel=0); [box('rug3', (3.9, .014, .003), (-7.7, q * .50, .0160), gold, bevel=0) for q in (-1, 1)]
for x in (-9.75, -7.7, -5.65): zc = SP + RI; hang((x, 0, zc), 1.05, gold, glow, 1.15); lamp('POINT', (x, 0, zc - 1.32), (1, .62, .30), 24, .14)
for s in (-1, 1):
    for c in NX: lamp('POINT', (c, s * (W + .12), NZ + .80), (1, .70, .38), .55, .05)
lamp('POINT', (CX, 0, 1.7), (1, .72, .46), 12, .3); lamp('AREA', (CX, W - 1.0, 2.5), (1, .78, .55), 9, .6, (50, 0, 0)); lamp('AREA', (CX, -W + 1.0, 2.6), (1, .78, .55), 9, .6, (-50, 0, 0)); lamp('POINT', (TX, TY - .5, 2.0), (1, .74, .5), 5, .15)
empty('spawn', (-4.85, 0, 0), (0, 0, 90))
finish_room('palace_treasury', 2048, 224)
