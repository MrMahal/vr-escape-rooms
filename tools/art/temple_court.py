"""Lost Temple, section 1: the overgrown courtyard."""
from jungle import *; import art2d
random.seed(5); reset(); G = f'{ASSETS}/gen'
X0, X1, Y0, Y1, H = -3.5, 3.5, -3.0, 3.0, 4.2
wallm = tex('large_sandstone_blocks_01', 2.6, tint=None, key='courtwall', nor=1.0); floor = tex('stone_pathway_02', 2.3, tint=(.42, .38, .30), key='courtfloor', nor=1.0); trim = tex('rock_pitted_mossy', 1.5, tint=(.47, .43, .34), key='courttrim', nor=.9); mossy = tex('mossy_rock', 1.3, key='mossrock', nor=.8)
plain = tex('rock_pitted_mossy', 1.9, tint=(.40, .37, .28), key='courtplain', nor=.8); bark = tex('bark_willow', .7, tint=(.40, .31, .20), key='vinebark', nor=1.0); wood = tex('medieval_wood', 1.0, tint=(.34, .23, .14), key='campwood', nor=.7)
bronze = flat('bronze', (.42, .27, .11), .38, 1.0); gold = flat('gold', (.95, .64, .20), .25, 1.0); coal = flat('coal', (.02, .018, .016), .9); dark = flat('darkhole', (.012, .012, .010), 1)
art2d.daysky(f'{G}/daysky.png'); art2d.jungle(f'{G}/jungle.png')
DW, DH, PX = .62, 2.25, -4.2                                    # secret door half width, height, end of the passage
HX0, HX1, HY0, HY1 = -1.3, 1.7, -1.35, 1.25                     # hole in the roof
AX, AY, AH = X1, .1, 2.7                                        # fallen arch you came in by
NY, NZ = 1.75, 1.42                                             # niche

slab(X0, X1, Y0, Y1, 0, floor); slab(X0, X1, Y0, Y1, H, wallm, up=False, holes=[]) if 0 else None
for a, b, c, d in ((X0, HX0, Y0, Y1), (HX1, X1, Y0, Y1), (HX0, HX1, Y0, HY0), (HX0, HX1, HY1, Y1)): slab(a, b, c, d, H, wallm, up=False, name='ceil')
wall('x', X0, Y0, Y1, 0, H, wallm, [(-DW, DW, 0, DH), (NY - .24, NY + .24, NZ - .24, NZ + .24)], face=1); wall('y', Y0, X0, X1, 0, H, wallm, face=1)
wall('y', Y1, X0, X1, 0, H, wallm, face=-1); wall('x', X1, Y0, Y1, 0, H, wallm, [(AY - .95, AY + .95, 0, AH)], face=-1)
# broken roof edge: ragged stones round the hole, sky far above
for ax, p, a0, a1, f, sd in (('y', HY0, HX0, HX1, 1, 3), ('y', HY1, HX0, HX1, -1, 4), ('x', HX0, HY0, HY1, 1, 5), ('x', HX1, HY0, HY1, -1, 6)): blocks('edge', ax, p, a0, a1, H - .10, .46, .20, trim, f, sd, .3, .7, corner=True); wall(ax, p, a0, a1, H, H + .5, wallm, face=f)
s = plane('sky', 26, 26, (.2, 0, 11), picture('daysky', f'{G}/daysky.png', 1), 'dyn', rot=(90, 0, 0)); s['unlit'] = 1; s['nobake'] = 1
# passage and the sinking door
slab(PX, X0, -DW, DW, 0, floor); slab(PX, X0, -DW, DW, DH, plain, up=False); wall('y', DW, PX, X0, 0, DH, plain, face=-1); wall('y', -DW, PX, X0, 0, DH, plain, face=1)
D = [box('sd', (.16, 2 * DW + .10, DH + .06), (X0 - .10, 0, DH / 2 + .02), plain, 'move', bevel=.01, grain=False)]
for z in (.32, 1.12, 1.92): D.append(box('sdb', (.03, 2 * DW - .10, .10), (X0 - .012, 0, z), trim, 'move', bevel=.012, grain=False))
for q in (-.36, .36): D.append(box('sdc', (.03, .12, DH - .3), (X0 - .015, q, DH / 2), trim, 'move', bevel=.012, grain=False))
o = join('sundoor', D, 'move', (X0 - .10, 0, 0)); o['open_loc'] = (0, 0, DH + .08)
for q in (-1, 1): box('dj', (.22, .30, DH + .02), (X0 + .10, q * (DW + .14), DH / 2 + .01), trim, bevel=.022, grain=False)
box('dl', (.28, 2 * DW + .86, .34), (X0 + .13, 0, DH + .17), trim, bevel=.026); box('dl2', (.20, 2 * DW + .56, .16), (X0 + .09, 0, DH + .42), trim, bevel=.02)
# courses of proud stone round the room: plinth, string course, cornice
gaps = dict(x0=[(-DW - .30, DW + .30)], x1=[(AY - 1.0, AY + 1.0)])
for nm, z, h, d in (('pl', 0, .30, .10), ('st', 3.05, .18, .10), ('co', H - .34, .34, .20)):
    lo = nm == 'pl'; blocks(nm, 'x', X0, Y0, Y1, z, h, d, trim, 1, 11, skip=gaps['x0'] if lo else (), corner=True); blocks(nm, 'x', X1, Y0, Y1, z, h, d, trim, -1, 12, skip=gaps['x1'] if lo else (), corner=True); blocks(nm, 'y', Y0, X0, X1, z, h, d, trim, 1, 13); blocks(nm, 'y', Y1, X0, X1, z, h, d, trim, -1, 14)

# niche behind a little stone door (north end of the west wall)
wall('y', NY + .24, X0 - .34, X0, NZ - .24, NZ + .24, plain, face=-1); wall('y', NY - .24, X0 - .34, X0, NZ - .24, NZ + .24, plain, face=1); slab(X0 - .34, X0, NY - .24, NY + .24, NZ - .24, plain); slab(X0 - .34, X0, NY - .24, NY + .24, NZ + .24, plain, up=False); wall('x', X0 - .34, NY - .24, NY + .24, NZ - .24, NZ + .24, plain, face=1)
o = join('nichedoor', [box('nd', (.07, .53, .53), (X0 - .082, NY, NZ), plain, 'move', bevel=.008, grain=False), lathe('ndb', [(0, 0), (.13, 0), (.13, .02), (.10, .035), (0, .035)], (X0 - .048, NY, NZ), bronze, 'move', 32, (0, 90, 0))], 'move', (X0 - .082, NY, NZ)); o['open_loc'] = (0, 0, .56)
for q in (-1, 1): box('nj', (.07, .10, .62), (X0 + .03, NY + q * .30, NZ), trim, bevel=.012, grain=False)
box('nl', (.09, .76, .11), (X0 + .04, NY, NZ + .31), trim, bevel=.014); box('ns', (.14, .76, .08), (X0 + .06, NY, NZ - .31), trim, bevel=.014); empty('niche', (X0 - .17, NY, NZ - .235))

# mosaic on the north wall, with a shutter that sinks into the floor
MX, MZ = .1, 1.48; box('mbk', (1.36, .05, 1.36), (MX, Y1 - .02, MZ), dark, bevel=0)
for q in (-1, 1): box('mj', (.17, .15, 1.66), (MX + q * .745, Y1 - .07, MZ), trim, bevel=.018, grain=False); box('mh', (1.32, .15, .16), (MX, Y1 - .07, MZ + q * .745), trim, bevel=.018)
empty('mosaic', (MX, Y1 - .055, MZ)); P = [box('sh', (1.70, .07, 1.72), (MX, Y1 - .20, MZ), plain, 'move', bevel=.012, grain=False)]
for q in (-.55, 0, .55): P.append(box('shr', (1.52, .025, .07), (MX, Y1 - .242, MZ + q), trim, 'move', bevel=.01))
o = join('shutter', P, 'move', (MX, Y1 - .20, MZ)); o['open_loc'] = (0, 0, -2.40)
for q in (-1, 1): box('shg', (.10, .20, 2.42), (MX + q * .91, Y1 - .13, 1.21), trim, bevel=.014, grain=False)
box('shs', (1.95, .17, .03), (MX, Y1 - .31, .015), trim, bevel=.006)

# three animal pillars under the carved procession (south wall)
for i, x in enumerate((-1.45, 0, 1.45)):
    y = Y0 + .52
    box('tb', (.66, .66, .16), (x, y, .08), trim, bevel=.02, grain=False); box('tb2', (.56, .56, .60), (x, y, .46), plain, bevel=.02, grain=False); box('tb3', (.64, .64, .09), (x, y, .805), trim, bevel=.02, grain=False)
    o = join(f'totem{i}', [box('tt', (.48, .48, .50), (x, y, 1.105), plain, 'dyn', bevel=.02, grain=False), cyl('ttr', .215, .02, (x, y, .855), bronze, 'dyn', 28)], 'dyn', (x, y, 1.105))
    box('tc', (.60, .60, .09), (x, y, 1.415), trim, bevel=.02, grain=False); box('tc1', (.50, .50, .16), (x, y, 1.54), plain, bevel=.02, grain=False); sphere('tc2', .17, (x, y, 1.66), mossy, seg=16, scale=(1.2, 1.2, .8)); empty(f'totemplate{i}', (x, y + .285, .47))
box('fr', (3.5, .07, .74), (0, Y0 + .03, 2.42), plain, bevel=.012)
for q in (-1, 1): box('frh', (3.7, .13, .10), (0, Y0 + .06, 2.42 + q * .42), trim, bevel=.014); box('frv', (.10, .13, .74), (q * 1.80, Y0 + .06, 2.42), trim, bevel=.014, grain=False)
empty('frieze', (0, Y0 + .068, 2.42))

# four braziers, each with a number stone, and the torch on its bracket
BR = ((-2.75, 2.35), (2.05, 2.45), (2.75, -1.75), (-2.85, -1.55))
for i, (x, y) in enumerate(BR): brazier(f'brazier{i}', x, y, trim, bronze, coal)
for i, (x, y, dx, dy, r) in enumerate(((-2.75, 2.35, .3, -.18, 120), (2.05, 2.45, 0, -.34, 180), (2.75, -1.75, -.34, 0, 90), (-2.85, -1.55, .34, 0, -90))):
    a = Vector((-x, -y, 0)).normalized(); c = Vector((x, y, 0)) + a * .42; ang = math.degrees(math.atan2(a.y, a.x)); b = box('num', (.10, .34, .30), (c.x, c.y, .15), plain, bevel=.016, grain=False, rot=(0, 0, ang)); f = c + a * .052; empty(f'num{i}', (f.x, f.y, .155), (0, 0, ang + 90))
tx, ty = X1 - .02, -1.0; cyl('tk', .012, .22, (tx - .09, ty, 1.36), bronze, seg=12, rot=(0, 90, 0)); lathe('tkr', [(.040, -.012), (.052, -.012), (.052, .012), (.040, .012)], (tx - .20, ty, 1.36), bronze, seg=24); lathe('tkp', [(0, 0), (.06, 0), (.06, .015), (0, .02)], (tx, ty, 1.36), bronze, seg=20, rot=(0, -90, 0))
rag = flat('rag', (.09, .06, .035), .95); T = [cyl('th', .021, .50, (tx - .20, ty, 1.33), wood, 'dyn', 14, r2=.029), lathe('thr', [(.028, 0), (.052, .03), (.058, .09), (.048, .14), (0, .15)], (tx - .20, ty, 1.55), rag, 'dyn', 20), lathe('thb', [(.03, 0), (.034, 0), (.034, .03), (.03, .03)], (tx - .20, ty, 1.53), bronze, 'dyn', 20)]
join('torch', T, 'dyn', (tx - .20, ty, 1.36))

# the fallen arch, blocked by the rockfall, jungle beyond
for q in (-1, 1): blocks('aj', 'x', X1, AY + q * 1.13 - .17, AY + q * 1.13 + .17, 0, AH, .18, trim, -1, 20 + q, .34, .35)
blocks('al', 'x', X1, AY - 1.35, AY + 1.35, AH, .36, .22, trim, -1, 23, .5, .7)
wall('y', AY - .95, X1, X1 + .5, 0, AH, wallm, face=1); wall('y', AY + .95, X1, X1 + .5, 0, AH, wallm, face=-1); slab(X1, X1 + .5, AY - .95, AY + .95, AH, wallm, up=False); slab(X1, X1 + 3.2, AY - 6, AY + 6, -.01, tex('forest_leaves_03', 1.6, key='leaves', nor=.8), name='out')
j = plane('jungle', 15, 7.5, (X1 + 3.1, AY, 2.6), picture('junglepic', f'{G}/jungle.png', 1), 'dyn', rot=(0, 0, -90)); j['unlit'] = 1; j['nobake'] = 1
R = 'rock_moss_set_01'; piece(R, 'rock03', (X1 + .35, AY - .50, 0), 35, (.55, .75, .62), 2600, sink=.1); piece(R, 'rock04', (X1 + .30, AY + .52, 0), 130, (.50, .55, .60), 2600, sink=.1); piece(R, 'rock05', (X1 + .62, AY + .05, .75), (20, 0, 60), .5, 2200); piece('rock_moss_set_02', 'rock08', (X1 - .18, AY - .72, 0), 20, .42, 1600, sink=.03); piece('rock_moss_set_02', 'rock10', (X1 - .22, AY + .55, 0), 200, .30, 1600, sink=.03); piece('boulder_01', 'boulder_01', (X1 + .5, AY + .1, 0), 70, .75, 3000, sink=.1)
# greenery
plants([('fern', X1 - .42, AY + 1.35, .75), ('anth', X1 - .45, 1.95, .8), ('fern', X0 + .42, Y1 - .85, .5) if 0 else ('weed', X0 + .3, -.95, 1.3), ('cala', X0 + .42, Y0 + .40, 1.25), ('fern', X0 + .55, Y0 + .85, .62) if 0 else ('weed', -.75, Y0 + .3, 1.2), ('fern', X1 - .45, Y0 + .42, .85), ('weed', .75, Y0 + .3, 1.4), ('cala', -1.35, Y1 - .34, 1.2), ('weed', 1.25, Y1 - .3, 1.3), ('fern', X1 + .9, AY - .2, 1.0, 1.0), ('anth', X1 + .8, AY + .6, .9, .8), ('fern', X1 + 1.2, AY + .9, 1.2, .2), ('weed', X1 - .25, -.45, 1.2), ('weed', X0 + .28, 1.15, 1.1)], 7)
for i, (x, y, r, l) in enumerate(((HX0 + .16, HY1 - .3, .022, 1.5), (HX0 + .9, HY1 - .12, .018, 1.0), (HX1 - .14, HY0 + .5, .024, 1.75), (HX1 - .5, HY0 + .10, .016, 1.05), (HX1 - .10, HY1 - .5, .018, .8), (HX0 + .10, HY0 + .7, .018, 1.1))): vine([(x, y, H + .38), (x + .03, y - .02, H - .2), (x - .04, y + .05, H - l)], r, bark, i + 3, .035); piece('fern_02', 'abcd'[i % 4], (x, y, H + .30), i * 70, .55, 900)
vine([(X0 + .03, 2.95, 0), (X0 + .05, 2.7, 1.6), (X0 + .06, 2.35, 3.2), (X0 + .12, 1.5, 3.85), (-2.2, 1.35, H - .05)], .045, bark, 21); vine([(X0 + .04, 2.9, 0), (X0 + .06, 2.55, 2.1), (X0 + .10, 2.85, H - .05)], .032, bark, 22); vine([(X1 - .04, -2.9, 0), (X1 - .05, -2.55, 1.9), (X1 - .10, -1.8, 3.3), (2.6, -1.3, H - .04)], .042, bark, 23); vine([(2.9, Y1 - .04, 0), (2.7, Y1 - .06, 2.0), (2.2, Y1 - .10, 3.4), (1.75, 1.6, H - .04)], .038, bark, 24); vine([(X0 + .04, -2.5, 0), (X0 + .06, -2.3, 1.8), (X0 + .10, -2.75, H - .05)], .034, bark, 25)
for x, y, z, s, a in ((HX1 + .1, HY0 - .3, 0, .22, 0), (HX0 + .35, HY1 + .25, 0, .18, 80), (1.35, 1.45, 0, .13, 30)): piece('rock_moss_set_02', 'rock09', (x, y, z), a, s, 900, sink=.02)

r = random.Random(4)
for x, y, a in ((-2.9, Y0 + .1, 180), (-.9, Y0 + .1, 160), (1.2, Y0 + .1, 200), (3.0, Y0 + .1, 170), (-3.0, Y1 - .1, 0), (-1.6, Y1 - .1, 20), (1.9, Y1 - .1, -15), (X0 + .1, 1.0, 90), (X0 + .1, -1.5, 80), (X0 + .1, 2.4, 100), (X1 - .1, 2.2, -90), (X1 - .1, -1.7, -80), (X1 - .1, .1, -90)): piece('fern_02', r.choice('abcd'), (x, y, 3.22 if abs(y - AY) > .01 else 3.22), a + r.uniform(-25, 25), r.uniform(.5, .85), 900, sink=.03)
for i, x in enumerate((-1.45, 0, 1.45)): piece('weed_plant_02', 'b' if i % 2 else 'a', (x + .18, Y0 + .40, 1.61), i * 80, 1.1, 400)
# the professor's camp, east side
model('old_military_crate', (2.55, .95, 0), 78, .92, budget=6000, drop=('lid_b', 'crate_b', '_b')); model('machete', (2.62, .72, .435) if 0 else (3.05, -2.05, .02), 40, .9) if 0 else None
model('Lantern_01', (2.70, 1.28, 0) if 0 else (3.12, .60, 0), 30, 1.1, budget=6000) if 0 else None
cx, cy = 1.62, -.55; box('ctop', (.62, .44, .035), (cx, cy, .72), wood, bevel=.006)
for a, b in ((-.26, -.17), (.26, -.17), (-.26, .17), (.26, .17)): box('cleg', (.045, .045, .71), (cx + a, cy + b, .355), wood, bevel=.004, grain=False)
for b in (-.17, .17): box('crail', (.52, .025, .05), (cx, cy + b, .60), wood, bevel=.004)
empty('journal', (cx - .10, cy, .738), (0, 0, 90 + 14)); model('Lantern_01', (cx + .20, cy + .12, .738), 20, .9, budget=5000); empty('guide', (cx + .95, cy - 1.0, 1.22), (0, 0, 140)) if 0 else None
gx, gy = -1.95, .95; vine([(gx, gy, 0), (gx + .02, gy, .7), (gx - .02, gy + .02, 1.22)], .045, bark, 31, .012); vine([(gx, gy, 1.02), (gx + .16, gy - .06, 1.18), (gx + .24, gy - .10, 1.20)], .022, bark, 32, .01); vine([(gx, gy + .01, 1.10), (gx - .18, gy + .06, 1.24)], .020, bark, 33, .01); empty('guide', (gx - .02, gy + .02, 1.205), (0, 0, 125)); piece('fern_02', 'c', (gx, gy, 0), 0, .45, 900)
empty('spawn', (2.0, .35, 0), (0, 0, 90))
# light: sun through the roof, sky glow, green bounce from the arch, the camp lantern
sun = lamp('SUN', (0, 0, 9), (1, .84, .60), 7.5, angle=1.2); sun.rotation_euler = Vector((-.46, .34, -1)).to_track_quat('-Z', 'Y').to_euler()
lamp('AREA', ((HX0 + HX1) / 2, (HY0 + HY1) / 2, H + .45), (.66, .82, 1), 260, HX1 - HX0, (0, 0, 0), HY1 - HY0); lamp('AREA', (X1 + 1.3, AY, 1.9), (.78, 1, .66), 120, 1.7, (0, 90, 0), 1.6); lamp('POINT', (cx + .20, cy - .1, 1.15), (1, .72, .40), 9, .06)
lamp('POINT', (-2.6, -.3, 2.6), (1, .82, .56), 26, .5); lamp('POINT', (0, -1.2, 2.9), (1, .86, .62), 26, .5); lamp('POINT', (0, 1.7, 2.9), (1, .86, .62), 22, .5)
finish_room('temple_court', 2048, 224)
