# Progress log

## Where we are

- **Live:** https://mrmahal.github.io/vr-escape-rooms/ (repo public, Pages on). Never tried on a real headset yet.
- **Theme 1, Clockmaker's Mansion: finished and published** with quick lighting. Played start to finish by the robot with a mouse and on a pretend Quest 3. Comfort, save/resume and geometry tests exist (`npm test`).
- Final-quality lighting for theme 1 is being baked. When done: screenshots, `npm test -- mansion`, `rm -rf docs/js && npx vite build`, push, then `node test/site.mjs <live url>`.
- **Theme 2, Lost Temple:** written, voiced, played end to end by the robot with a mouse and on a pretend headset. Quick lighting is good enough to publish; final lighting (SAMPLES=40) queued.
- **Theme 3, Wizard's Academy:** all nine puzzles, art, voice and tests written (`src/rooms/wizard/`, `tools/art/wizard_*.py`, `test/play-wizard.mjs`, `test/logic-wizard.mjs`). To do: finish geometry fixes, play the cellar, headset runs, final lighting, publish.
- `test/robot.mjs` is the shared robot player for new themes. `npm test -- mansion|temple|wizard|quick`.
- Traps: ceilings must face down or they bake black (`test/geometry.mjs` says "inside-out"); after `bookcase()` call `set_origin(o, (0, 0, 0))` before moving it; three bakes at once starve the tests.
- Don't build `docs/js` while a listed room's art is missing from `docs/a`.
- Next themes in order: Wizard's Academy, Maharaja's Palace, Space Station, Museum Heist. Multiplayer after that.

## Decisions

- three.js rather than Unity, Unreal or Godot: opens from a link on anything, no install. GLB art can move to an engine later if the owner ever wants an installed app.
- Baked lighting everywhere. Real-time lights only touch things you hold or turn.
- Answers are shuffled per game (clock time, word, tune and so on) so the headset can be passed around.
- Progress is saved after every puzzle. Losing progress is the top complaint in reviews of other VR escape games.

## Clockmaker's Mansion puzzle plan

1. Study: photo of Eleanor has the time on the back -> set the grandfather clock -> secret drawer gives a brass key.
2. Key opens the commode drawer -> violet lens.
3. Riddle casket with letter wheels -> missing red volume.
4. Lens shows numerals on the red books; put the missing one back, pull them in order -> bookcase swings open.
5. Workshop: steam valves set three gauges to green -> power.
6. Gears on the board -> orrery wakes.
7. Orrery matches the chalkboard sky -> escapement wheel.
8. Music box tune played on five bells -> with 7, the clock-face door rolls aside.
9. Tower: fit the escapement wheel.
10. Weigh the unmarked weight, load exactly the right total.
11. Set the great clock from behind (the face reads backwards), ring the bell -> dawn, out.

## Lost Temple puzzle plan

Rooms run along -x like the mansion. Guide: Pilar the macaw. Art files `temple_court`, `temple_sun`, `temple_sanctum`; code in `src/rooms/temple/`.

Courtyard (jungle ruin, daylight through a broken roof)
1. totems: turn three animal pillars to match the carved procession -> niche opens with the sun's face tile.
2. fire: carry the torch to four braziers, lighting them in order of their Maya numbers (dot 1, bar 5; the journal explains) -> stone shutter lifts off the mosaic. Wrong order: they blow out.
3. mosaic: fit the face, swap the 3x3 tiles until the sun is whole -> secret door.

Hall of the Sun (gold stone, pool)
4. water: turn channel stones so water runs from spout to basin -> a bronze mirror floats up.
5. shadow: turn a twisted sculpture in front of a fire until its shadow is a bird -> second mirror.
6. mirrors: put both mirrors on their stands and steer the sunbeam to the sun's eye -> secret door.

Sanctum (dome, golden idol)
7. steps: teleport across glyph tiles in the order carved over the door -> grille sinks, altar opens.
8. calendar: three stone rings: animal, Maya number (a sum), moon phase (look up through the oculus) -> offerings chest.
9. offerings: four figures on four shelves, solved from three carved clues -> idol is freed.
10. idol: put the idol on the sun boat -> doors open to sunset.

## Wizard's Academy puzzle plan (theme 3, draft)

Night, candlelight, coloured glass. Guide: Hettie the toad on a velvet cushion. Rooms along -x again: `wizard_cellar`, `wizard_library`, `wizard_tower`; code `src/rooms/wizard/`.

Potions cellar (vaulted stone, bubbling cauldron, shelves of jars)
1. brew: recipe names ingredients by riddle; drop the right jars into the cauldron in order. Wrong one: it burps green smoke and starts again.
2. colours: four empty flasks under a stained glass window; droppers of red, yellow and blue; mix each flask to match its pane (orange, green, violet and so on). A third drop pours away.
3. gargoyle: give the finished potion to the stone gargoyle -> it yawns, wall opens.

Library of portraits
4. portraits: four painted wizards each say something, exactly one lies (generated, unique answer); touch the one who took the wand.
5. candles: wand in hand, tap floating candles up and down until their heights match the skyline in the painting.
6. runes: 3x3 rune table, each touch flips its neighbours, light them all (always solvable, short) -> bookcase turns.

Observatory
7. stars: join stars on the dome with the wand to draw the constellation in the chart.
8. telescope: turn two wheels to find the planet the riddle names; the eyepiece picture shows its sign.
9. spell: touch the floating signs in the order the stars and planet gave -> dragon's egg hatches, balcony opens to dawn.

## Maharaja's Palace puzzle plan (theme 4, draft)

Dusk, a lake palace, marble, mirrors, lamps. Guide: Moti, a clockwork silver elephant. Rooms along -x: `palace_court`, `palace_treasury`, `palace_pavilion`.

Peacock court
1. rangoli: the floor pattern is half faded; tap petals to change colour until every spoke matches the one opposite.
2. screens: two pierced marble screens slide; lined up right, the holes that are left show a number for the gate dial.
3. procession: sliding-block puzzle, get the elephant through the garden gate -> gate opens.

Treasury
4. jewels: 4 x 4 cabinet, each row and column has one of each gem (some fixed).
5. ledger: work out what each treasure weighs in coins from three lines in the ledger, pay the exact price.
6. trick box: slide the panels in the order the carving shows -> hidden door.

Lake pavilion
7. kites: four tangled strings, follow each to its reel, match the colours.
8. diyas: light every lamp in one unbroken path without crossing a lamp twice.
9. throne: seat the gems from the clues of the first two rooms -> fireworks, boat home.

## Rebuilding the art from scratch

Needs: `pip install bpy piper-tts pyoidn pillow`, KTX-Software 4.4, Google fonts (Cinzel, IM Fell English, Pinyon Script). Set `ASSETS FONTS OUT PY`, fetch Poly Haven files with `tools/art/fetch.py`, then `tools/art/bake.sh study` and `node tools/pack.mjs $OUT <ktx> mansion_study`.
