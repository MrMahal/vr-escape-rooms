# Progress log

## Where we are

- **NOW: deep glitch hunt (asked for 2 Jan, 4.30 a.m.).** The owner found in two rooms what thorough checks had missed. Why: every room was tested a section at a time by a robot that solves and walks on; nobody wandered. A scheduled task wakes this session at 2, 6, 11, 16 and 21 UK time after each usage reset; delete it when this is finished. Finish with a really short summary. To do, for all 22 rooms, mending whatever turns up:
  1. `WANDER=1`: whole games in one sitting, mouse and headset, where the robot strolls back through every open door, looks about, carries things off, opens the menu and asks for hints between moves.
  2. `test/monkey.mjs`: presses anything in any order, drops things anywhere, then checks the game can still be finished and nothing is lost.
  3. Save and come back after every puzzle.
  4. Words against what's really there: every sign and hint on easy, medium and hard.
  5. Every puzzle: one answer, or any answer that fits the rule is accepted.
  6. Headset, phone and computer together in one game, in every room.
  7. Look with my own eyes: through every doorway both ways, from corners, sitting down.
  - **Standing at 06:25 UTC, 2 Jan.** Done: 2 (easy and hard; medium again at the end), 4 (all 22). 1 passed for 15 rooms with the mouse, the rest are running. 3, 5, 6 are running, one job per room, never more than four browsers at once (more makes them crash and looks like game faults). New tests: `pair.mjs` (two people on the same things at the same moment), `trio.mjs` (computer, headset, and a phone that joins halfway, whole room), `resume.mjs` (save and come back after every puzzle), `words.mjs` (every sign and hint to a text file), `look.mjs` (contact sheets of each doorway and room).
  - Nothing since commit 0e2d88d is live yet. To publish: re-record the four reworded hints (samurai cranes_2, airship gores_2, temple offerings_2, train telegraph_2), `story.mjs` for those rooms, build, push.
- **All 22 rooms have new voices (2 Jan 2027).** Saved games, score sheet, rescue and tiles went live in the same night. Nothing is queued. A new voice, or a changed line, always goes: record (see Voices), copy into `docs/voice/<room>`, time the ending (`endsAfter`, and `when` if the room has cues), `node test/endings.mjs <room>`, `node test/story.mjs <room>`, publish.
- **`test/endings.mjs [room]`** plays an ending on a pretend clock: nothing may jump, and the "You escaped" card mustn't cover the speech or keep you waiting. It found the mother dinosaur popping up twice and the West's card coming eight seconds early.
- **2 Jan 2027, from the owner's first long play on the Quest (Palace, Time Machine):**
  - Palace, third doorway: a "screen" across the room was the painted garden of room 1, whose ring my own sky work of 1 Jan had closed right through room 3. Two plants also stuck through walls. Both fixed and live. `test/inway.mjs` now looks for pieces of one room inside another.
  - **The freeze is found and fixed (2 Jan).** Changing a jewel (`regem` in palace/kit.js) gives the piece a new geometry with no bounding box. `Section.through` skipped measuring it when the doorway was behind you (`aside`), so the first frame after walking forwards through the third door threw, before anything was drawn. The camera is only moved while drawing, so it never recovered: same picture, stuck to your head. The same thing waited on the throne in room 3, whose last questions send you back to room 2. `boxOf()` in theme.js now measures afresh. Reproduced on the version the owner played (0003f74) and gone now. Only the Palace could do it. `test/aside.mjs` looks all round from every open room after every puzzle, in all rooms.
  - Before that was found, on the idea that anything might throw: a dark grey picture that moves with your head is what a headset shows when the page stops drawing. So: every part of a frame runs in `game.safe()`, faults go in the log as `ERROR`, a recentre puts you back where you were, and standing outside the walls for 2.5 s brings you back. If the picture itself is lost, `game.gone()` keeps the game and the page starts again with it waiting. `test/heal.mjs` forces each one. Ask for the `?report` page if it ever happens again.
  - Tapping a second room before the first had loaded used to leave both in the scene. `game.turn` stops that (`test/race.mjs`).
  - Tiles keep their description; how you got on goes underneath.
  - **Saved games and score sheet:** `src/core/keep.js` (storage), `src/core/books.js` (headset panels), `src/page.js` (start page). Any number of saves per room, each with a name. The game also keeps a spare by itself (newest three). Scores: every finish, with name, level, time, hints. All of it stays in that browser; nothing is shared between devices. Old saves and best times are brought forward (`bringForward`); a best time under a minute is nonsense and is dropped. `test/books.mjs pc|phone|vr`.
  - Footsteps, drips and poured water were asked for by name in four rooms but never existed, so they came out as a clock's tick. They're real now (`step`, `drip`, `water` in `audio.js`). `test/sounds.mjs` is in the full run but not in a single room's run: run it after adding any room.
  - Time Machine: the calendar sign only mentions patch sizes that are there; the mouse puzzle's sign says the goal first. Every mouse board has one finishing position and can't be done with a gate shut (540 boards searched).
- **Live:** https://mrmahal.github.io/vr-escape-rooms/ (repo public, Pages on). First tried on a real Quest on 26 Dec 2026.
- **All six themes are published:** Clockmaker's Mansion, Lost Temple, Wizard's Academy, Maharaja's Palace, Halcyon Station (space), Museum Heist. Each played start to finish by the robot with a mouse and on a pretend Quest 3.
- **Theme 7, Pirate Galleon, went live on 31 Dec** after every check passed, two players included. **Midnight Express (8), Luxury Apartment (9), Pharaoh's Pyramid (10), the Giant's Kitchen (11) and the Samurai Castle (12) went live on 31 Dec** the same way. That's the whole batch of six the owner asked for: twelve rooms. 
- **Asked for on 31 Dec, late:** (1) double check all twelve rooms for glitches; (2) then build the rest of the queue, each with the same thorough check before it goes live: Sky Airship, Wild West Bank, Viking Ice Hall, Lost City of Atlantis, Santa's Workshop, Sweet Factory, Victorian Detective, Dinosaur Island Lab, Magician's Theatre, Time Machine. Ship, train, airship and time machine stand still: the view never moves by itself.
- **Double check finished 1 Jan 2027:** all 144 checks on the twelve rooms pass, plus fresh two-player runs. Put right: upside-down scales, a crate with no sides, half-hidden signs, buried skis, faint door words, pale notices, a black hole by the kitchen ceiling, black leaves, remarks covering long speeches, blurry lighting in several rooms.
- **Themes 13 to 18, Sky Airship, Wild West Bank, Viking Ice Hall, the Lost City of Atlantis, Santa's Workshop and the Sweet Factory, are live (1 Jan 2027),** each after its full run and two-player games.
- **Endings run by the clock, never by counting frames:** `st.t = (g.net.clock() - st.from) / 1000`. Atlantis, Santa and the sweets added up `dt`, which is capped at .05 s, so on a slow phone the pictures fell behind the voice and the "You escaped" card came up too early. Put right in all three on 1 Jan.
- **The Victorian Detective (19) is live (1 Jan 2027),** after its full run and two-player games both ways. Last faults found by looking: a second moon behind the chimneys (the sky behind the house is a mirror of the front) and the study's street view sticking up over the roof ridge.
- **Dinosaur Island (20): live 1 Jan.** Every check passed, played on all levels, in the headset, by finger, and by two players from both sides.
- **Magician's Theatre (21): live 1 Jan.** Every check passed, all levels, headset, finger, two players both ways. The finale's `when` is set to the recorded voice and its cues hang on the voice's clock (`acts` in stage.js).
- **`tools/nudge.mjs`** moves small pieces inside a raw export without relighting the room (used for the theatre's footlight bulbs, pelmet, a mirror frame and two ends of skirting). Always make the same change in the art.
- **`lathe` rings you look through from inside** (`tunnel_` in chrono.py) need `.data.flip_normals()` afterwards: `lathe` always turns its faces outwards, whichever way the profile runs, and then the light falls on the far side and they come out black. `backs.mjs` finds them.
- **The street outside the Western bank** had a cactus close to the window; seen from the office next door anything standing on the near ground lies flat along it, so it's painted out. `weststreet.py <w> <spp> .79,.88` paints one upright strip again; the ground's colour has changed since, so blend only what's needed.
- **All ten of the second batch are live (1 Jan 2027): 22 rooms in all.** Nothing is queued. Every room passed its whole set of checks (`node test/run.mjs <room>`), every level, mouse, headset and finger, and two players from each side in turn.
- **Live sweep, 1 Jan:** all 22 rooms opened and started on the published site with nothing missing (`test/livesweep.mjs`), two players joined there (`test/live.mjs`), and the headset's own two-page room menu works (`test/exit.mjs vr`). Not tried yet by a person in a real headset: everything after the first six rooms.
- The two-hourly check-in that kept the work going has been deleted, as nothing's queued.
- **Time Machine (22): live 1 Jan.** The round doorways have a soft lamp inside each (`tunnel_` and `fanway` in chrono.py), and the cut edge of the sliding clock door has its own corners on a plain spot of the picture, or the clock hand's paint smears down it.
- **Start page with 22 rooms:** Invite a friend and Join a friend sit beside Play in the strip that stays at the bottom (they had slipped below a long scroll). Gold buttons turn paler when pointed at; before, their dark words landed on dark brown. On a phone held sideways the heading is smaller so a whole row of rooms shows.
  - Things on the far side of the great ring are drawn with `through()` (garden.js), which throws away whatever isn't seen through the hole. `beyond` is for things that must never show on this side.
  - `plate()` in the time kit remembers its own pieces, and `away` takes the buttons off a board once it's solved.
  - `KEEP=1 python timesky.py far 18 20` paints a new sky behind the city that's already been lit.
- **`test/void.mjs [room]`** (1 Jan): stands everywhere you can stand, looks every way with the empty world painted pink, and reports anything you can see that's nothing at all. It was written after the mansion's night sky turned out to end in plain black if you stood at the window and looked sideways. It steps through doorways and hides things just as the engine does, so it also catches the engine hiding something it shouldn't. `test/void.ok` lists the harmless ones, with why.
- **`src/core/sky.js`** (1 Jan): carries painted views on past their edges, so no window or balcony ends in black. `CARRY` at the bottom lists every view that needs it by section and node: `wrapRound` for flat ones, `capRound` for round walls and domes (`high`/`low` are the colours at the edge of the painting, `on` carries it on sideways in mirror image), `tile` for a flat piece over a hole in a roof. A new room with a view needs a line there if `void.mjs` says so.
- **Doorways (1 Jan):** each section's art owns the whole passage up to the next room's wall, so `this.portals` must be at x -4.20 and -11.90 (mansion: -3.0 and -8.8). They used to be up to 70 cm out, and the next room blinked out if you stood right in the doorway. `peek` now also draws the next room whole when you're in the gap.
- **A room must be in `ROOMS` on line 3 of `test/run.mjs`,** or `run.mjs <room>` quietly starts on every room. New sounds: `clap`. `finish_room(..., far=)` in `lib.py` gives far-off pieces less of the light map.
- **Wrongly lit pieces found by `test/backs.mjs`** (black clock face, hammock, three roofs): fixed in the art; viking_hall is re-baked and live, and viking_dock, west_bank and galleon_guns are being baked again. `test/backs.ok` (the harmless ones) still has to be written.
- **Lighter drawing (1 Jan):** `Theme.peek` skips a whole room when its doorway is behind you or well outside the picture; `test/cull.mjs` proves nothing goes missing. Themes where you see over the walls set `this.wide = true`.
- **A theme's hints were once recorded from the wrong room** because `lines.mjs` ran where that theme wasn't switched on. It now stops and says so, and `make.py` clears out anything left over. `story.mjs` is the check that caught it.
- **Lessons, 1 Jan, later:** node names ending in a number can clash inside a GLB with the split parts of another (`gc_0_1`), so give joined pieces letters. `ease` in `giant/kit.js` is a four-argument follower; the 0 to 1 curve is `ease` in `core/theme.js`. `audio.bell/pluck/whale` take note numbers (60 is middle C), never Hz. `test/ray.mjs` says what's under any point of a picture. `tools/reskin.mjs` swaps a picture inside a raw export, so a sky can be changed without baking the room again.
- **Never use the dice inside a `sort`** (`a.sort((p, q) => ... R() ...)`). Each browser sorts in its own way, even the same browser at different moments, so two players with the same seed got different games. The Western's trail did this. Weigh each thing once first, then pick.
- A waiting job like `while pgrep -f 'x'; do sleep; done` finds itself and waits for ever. Wait for a word in the log file instead.
- **Light maps:** `smart_project` must have `correct_aspect=False` or any room with a wide picture wastes its light map (streaky, blurry light). `finish_room` prints "light map N% used": under about 30% means something's wrong.
- **New checks from the double check:** `test/home.mjs <theme> [level]` puts everything you can carry in every place that takes it, swaps it and lets go, and makes sure it ends up where it should. `SEED=20 npm test` deals every playthrough a fresh game.
- **Lessons, 31 Dec:** something swapped out of a socket that hangs from a moving part (`attach`) must go back to the scene before it flies home, or it lands rooms away (`Item.goHome` does this now). A leaf made of two back-to-back sheets needs both to face out, or the light bakes black. `bot.goto` stands where the place it wants isn't lined up behind another. `pack.mjs` used to shrink any picture it didn't know by name to 1024 (the skyline, the desert, the gold screens): our own drawings now keep up to 4096.
- Final lighting (48 samples) is in and live for every room of all six themes.
- Theme 5 files: art `tools/art/space*.py`, `spcart.py`; code `src/rooms/space.js` and `src/rooms/space/`; tests `play-space.mjs`, `logic-space.mjs`.
- Voice: `node test/lines.mjs <room> out.json`, then `tools/voice/make.py`. Hints 1 and 2 are recorded, so they must be the same words on every level. Check the count (10 story lines + 18 hints = 28 per theme) before publishing.
- Lessons: a `Thing` can take `within` (exact shape) and `mid` when boxes would overlap; backdrops named lake/garden/jungle/sunset/dawn/vista pack at 4096 wide (they were being squashed to 1024); the test machine runs about 3 frames a second in busy rooms, so give endings long timeouts; send each test to its own log file.
- Quick look at a room without baking: `cd tools/art && python look.py <room> <out prefix> "x,y,yaw,pitch;..."`.
- Drawing budget: `Section.fuse` merges plain pieces, `candles()` draws all flames of a room at once, `Theme.tidy` hides loose items in other rooms, `hoverable(o, true)` merges a prop's plain colours. `test/budget.mjs` limit is 160.
- Tests fail falsely when the machine is overloaded (several bakes at once). Rerun alone before believing a failure.
- `test/robot.mjs` is the shared robot player for new themes. `npm test -- mansion|temple|wizard|quick`.
- Traps: ceilings must face down or they bake black (`test/geometry.mjs` says "inside-out"); after `bookcase()` call `set_origin(o, (0, 0, 0))` before moving it; three bakes at once starve the tests.
- Don't build `docs/js` while a listed room's art is missing from `docs/a`.
- Theme 6 files: art `mus.py`, `musart.py`, `museum_*.py`; code `src/rooms/museum.js`, `src/rooms/museum/`; tests `play-museum.mjs`, `logic-museum.mjs`. A room must be listed in `src/rooms/index.js` before `lines.mjs` or tests can load it, otherwise they quietly load the mansion.
- **First headset feedback (26 Dec):** no motion sickness. Held things were hidden behind the controller and at the wrong angle, worst on letters. Fixed: `Item.present` in `src/core/interact.js` floats a held item just above the hand, facing the eyes, and the controller model is hidden while holding (or while turning a dial close up). Flat things flip with a flick of the stick or by turning the wrist over. `tool: true` keeps an item fixed to the hand (torches). `note()` is a sheet with a blank back. `node test/hold.mjs <theme>` checks every item in natural hand positions; use it for any new item, because mouse view does not show this.
- **26 Dec, second feedback:** dark flickering strips beside the mansion fireplace (stone legs ran up inside the lintel, two faces in one plane) and the bookcase door swinging through the player. Fixed: legs shortened; the bookcase now sinks into the floor; `Theme.guard()` keeps people off the floor other big doors sweep. `twins.mjs` then found the same fault on the wizard library's picture frame (black corners), fixed. New tests: `twins.mjs` (same-material faces in one plane) and `doors.mjs` (doors sweeping where you can stand).
- **Multiplayer (26 Dec): built, tested by robots in every room (headset + phone, both ways round) and published.** Not yet tried on real devices or over mobile data. See "Playing together" below. **Next:** the owner's feedback from the headset and phone.

## Second headset feedback, 30 Dec
What the owner said: the Lost Temple's clue board by the date dial went plain close up and hid in the corner; writing hard to read; picking up and placing is fiddly; turning things feels glitchy; can it be crisper; no way out of a finished room to the six maps; every visit should start fresh, with a save option; the guide's message should stay until it's closed, with a way to hear it again.
- **Writing.** All lettering is drawn at 2 or more pixels per millimetre, semi-bold or heavier (`FONTS` in `ui.js`), and sits 1.5 mm or more proud of what it's on: closer than that and it sinks into the board as you walk up, which was the temple fault. `wrapFit()` finds the biggest size that fits. `test/writing.mjs <theme>` measures every sign: size, overlap, spilling, hidden by something in front.
- **Hands.** `Pointer.steady` takes out tremble without lag. A near miss still picks up (`Interact.pick`). While you hold something, a pale copy stands where it will land (`ghost`), the beam bends to it, and letting go within a quarter of a second of being on target still counts. A quick click keeps the thing in your hand; press again to put it down (`game.clickMs`).
- **Dials** follow the hand continuously, rest a little at each mark, and settle on one when let go (`Rotary.feel`). You can circle them or twist your wrist; whichever you start with wins. `test/handling.mjs dial|carry` checks all this.
- **Crisper.** 2048 pictures, sharper filtering, and the headset draws at up to 1.3 times its normal size, easing off by itself if it can't hold its frame rate (`SHARP`, remembered for a fortnight in `ver.sharp`). Watch for judder reports: lower `SHARP[0]` first.
- **The Museum's cat had lost its voice** on the live site from 26 to 30 Dec (a misspelt folder in `museum.js`). `Theme.speak` is now one shared function, and `test/story.mjs` checks every line in every room has its recording and plays.

- **Trigger and grip.** Brushing one button while holding with the other used to drop things. Now only the button that took hold lets go (`Interact.release`), except that a pull of the other right on target places it.
- **Museum curtain** had a bright red patch: `cloth()` faced the wall, so its front was painted with the light on its back. Flipped and relit.
- **Friends' screens.** A slower screen could be told a puzzle was solved while the key was still gliding in or a book still sliding, and the leftovers then moved oddly. Now `Net.update` waits up to 3 s for this screen's own movement, and `Interact.landAll()` sets down anything mid-glide before `solve()`.
- **Moving between rooms in the headset** gives its memory back: `test/memory.mjs`. Pictures for one theme take roughly 80 to 330 MB.
- Test lessons: the guide's words stand in front of what a robot points at, so robots close them first; don't run more than three game windows at once on this machine, or time-outs look like faults.

## Leaving, saving and the guide's words
- The end menu's first button is Choose another room. The pause menu has All rooms too. Both lead to the six rooms, inside the headset as well (`Game.showRooms`, `Game.go`). Leaving with unsaved progress asks first. Test: `test/exit.mjs <theme>|vr`.
- One saved game per room, in that browser's storage (`ver.saved.<id>`), including half-done puzzles. Once saved, or carried on from a save, it keeps up after every puzzle. Finishing clears it. Guests in a shared game can't save.
- What the guide says, story or hint, goes through `Game.tell` and waits for OK, with Hear it again beside it. A or X also closes it. `toast` is only for passing remarks and does fade; it sits above the guide's words if they're still up. If you walk off without closing them they come along on arrival, never when you just turn your head. Pressing OK on the very last words opens the end menu.

## Next themes (owner's picks, 31 Dec)
Asked for six more. The owner ticked almost every idea and added one of their own, so all of these are wanted. Order chosen by Claude for variety; six first, the rest queued.
- **First six:** 7 Pirate Galleon, 8 Midnight Express (1920s train), 9 Luxury Apartment (owner's own idea), 10 Pharaoh's Pyramid, 11 Giant's Kitchen (you've shrunk), 12 Samurai Castle.
- **Queued:** Sky Airship, Wild West Bank, Viking Ice Hall, Lost City of Atlantis, Santa's Workshop, Sweet Factory, Victorian Detective, Dinosaur Island Lab, Magician's Theatre, Time Machine. Not picked: Deep Sea Submarine.
- Same rules as the first six: three sections, secret doors, new kinds of puzzle, no scares, one finished and tested before the next. **Ship, train and airship must stand still**: no rocking, and nothing sliding past the windows, or people will feel sick (ship at anchor, train stopped in the snow).

### Theme 10, Pharaoh's Pyramid (id `pharaoh`), live since 31 Dec
- Guide: Hetty, a little blue-glazed pottery hippo (`hippo()` in props.js). Story: the pyramid was shut with the sun on the outside; the top door opens on a sunrise over the Nile.
- Art: `tools/art/phart.py` (paintings), `pharaoh.py` (shared pieces), `pharaoh_river.py`, `pharaoh_stars.py`, `pharaoh_king.py`. Code: `src/rooms/pharaoh.js`, `src/rooms/pharaoh/`. Tests: `play-pharaoh.mjs`, `logic-pharaoh.mjs`.
- Hall of the River: ferry (river crossing), bricks (each is the two beneath it added, Egyptian numerals), gold (false scarab on the scales; needs the other two). Hall of the Stars: isles (bridges), stars (one-line drawing), sail (sun boat glides until stopped; needs the other two). Golden Chamber: timers (sand timers), eye (3 x 3 tiles, four turning studs), climb (coloured doors and slabs; needs the other two), then two great leaves slide open and you can step out on a terrace.
### Theme 11, Giant's Kitchen (id `giant`), planned puzzles, all new kinds
- You've shrunk to the size of a thumb. Guide: Dot the ladybird. Worktop: matches (move one match to mend the sum), dominoes (a chain that matches end to end), icing (picture from the numbers at the edges). Table: dice (roll a giant die to its square with the right number up), soup (word search in alphabet soup), magnets (change one letter at a time). Windowsill: sweets (sort jars by colour), honey (honeycomb with neighbour counts), cake (slices that make exactly one whole). Ends with the window opening on a giant sunny garden.

Written 31 Dec: code `src/rooms/giant.js`, `src/rooms/giant/`; art `tools/art/giant.py` (shared pieces), `giant_worktop.py`, `giant_table.py`, `giant_sill.py`, pictures `gikart.py`; guide `ladybird()` in `src/core/props.js`; tests `play-giant.mjs` (parts worktop, table, sill), `logic-giant.mjs`. Dot's voice: cori, pitch about 1.25. Signs of the puzzles are separate standing cards made in code.

### Theme 12, Samurai Castle (id `samurai`), planned puzzles, all new kinds
- White Heron Castle at blossom time. Lady Hotaru takes tea at the top of the tower, but only with guests who can find their own way up. Guide: Suzu, a paper crane who used to be a letter. Rooms along -x: `samurai_hall`, `samurai_garden`, `samurai_tower`; code `src/rooms/samurai/`. Ends with the screens sliding open on blossom and a snowy mountain at dusk, and paper lanterns drifting up.
- Hall of armour: cranes (heads over a painted screen and legs under it: how many cranes and tortoises? an old Japanese sum), bowls (follow the pearl under three lacquer bowls), cushions (turn over the top of the pile until it runs big to small; needs the other two) -> the alcove wall slides away.
- Garden room: tatami (lay mats so they fill the tea room and four corners never meet), koi (red and white carp swap ends of the pond, one pool at a time), stones (push the boulders onto their marks in the raked sand; needs the other two) -> the moon gate opens.
- Tower: crests (three rows of family crests, find the missing one in each), soroban (add up on the abacus), amida (put rungs between the cords so each lantern climbs to its own colour; needs the other two) -> lanterns rise.

Written 31 Dec: code `src/rooms/samurai.js`, `src/rooms/samurai/{kit,script,hall,garden,tower,logic}.js`; guide `paperCrane()` in `src/core/props.js`; art `tools/art/samart.py` (paintings), `samurai.py` (shared pieces), `samurai_hall.py`, `samurai_garden.py`, `samurai_tower.py`; tests `play-samurai.mjs` (parts hall, garden, tower), `logic-samurai.mjs`. Suzu's voice: cori, pitch about 1.12.

### Theme 13, Sky Airship (id `airship`), planned puzzles, all new kinds
- The *Marigold* is tied up at a mast on a mountain top, above a sea of clouds, at golden hour. She never moves and nothing slides past the windows. The Festival of Balloons starts at sunset and Captain Philippa Gale wants her ready to go. Guide: Wilbur, a hedgehog in flying goggles. Rooms along -x: `airship_saloon`, `airship_engine`, `airship_bridge`; code `src/rooms/airship/`.
- Saloon: flags (press two studs and a clockwork signalman's arms go there; spell the word in real semaphore), gores (which flat strip of cloth was this balloon sewn from? turn the balloon and compare), rigging (one loop of rope round the numbers, slitherlink; needs the other two) -> the great wall map slides apart.
- Engine room: belts (cross or uncross drive belts so each propeller turns the way its arrow says, with only so many twists), ballast (sandbags on a tray that tips both ways; make it level), sparks (numbered spark plugs, linked cylinders never next to each other in number; needs the other two) -> an iris door opens like a camera.
- Bridge: bearings (point at landmarks outside, read the sight, set the rulers on the chart, find where they cross), cells (gas cells, two kinds, never three together), winds (each height has its own wind: climb, stay or sink each hour and reach the field; needs the other two) -> hundreds of balloons at sunset.

### Theme 14, Wild West Bank (id `west`), live since 1 Jan, all new kinds of puzzle
- Copper Creek at sundown. Silas Crabtree means to fence off Mustang Canyon and every wild horse in it. The paper that stops him is at the back of Miss Clementine Hart's bank. Guide: Biscuit the armadillo, in charge of the doormat (Piper `john`, pitch about 1.08). Rooms along -x: `west_bank`, `west_office`, `west_vault`; code `src/rooms/west/`.
- Bank: brands (what is each cattle brand worth? every row and column is added up), cards (finish five poker-style hands from the spares), corral (a horse in every row, column and pen, none touching; needs the other two) -> the painted horses on the wall are a pair of doors.
- Office: fold (fold a printed map down to four squares that make a star), wanted (build the face from how many things each witness got right), trail (walk the herd through every square once; needs the other two) -> the round steel door backs off, rolls into a slot in the wall, and a plate comes up to fill the gap in the floor.
- Vault, half strongroom and half old mine: lamp (miners crossing with one lamp and not much oil), bells (hang cowbells in order of note; the waves show it too), mustangs (two horses who move as mirror images, both home at once; needs the other two) -> barn doors, a porch over the canyon, and a herd of wild horses going by.
- Art: `westart.py` (paintings), `westhorse.py` (the five horses in the mural), `westsky.py` (canyon all round, Cycles, `gen/west_sky.jpg`, about 40 minutes), `weststreet.py` (the town seen from the window, `gen/west_street.png`), `west.py` (shared pieces), `west_bank.py`, `west_office.py`, `west_vault.py`. The camera sees 80 m, so the canyon is on a 60 m dome and the herd runs inside it (`NEAR` in `vault.js`).
- Tests: `play-west.mjs` (parts bank, office, vault), `logic-west.mjs`.

### Theme 15, Viking Ice Hall (id `viking`), live since 1 Jan, all new kinds of puzzle
- Midwinter, under the northern lights. The old jarl's longship is frozen in, and the Winter Feast can't start until she's free. Guide: Sten, a puffin in a helmet too big for him. Rooms along -x: `viking_hall`, `viking_cave`, `viking_dock`.
- Feasting hall: shields (painted in quarters, hang them so touching edges match), loom (each pedal lifts some of the threads; which pedals weave each row of the pattern?), tafl (move your men to trap every raider in so many moves; needs the other two) -> the carved plank wall opens, every other plank up and the rest down.
- Ice cave: snowflake (six lines of four numbers, all with the same total), rings (rings of carved ice that drag each other round), blocks (cut the ice wall into blocks, each with one number that says how many squares it has; needs the other two) -> the ice wall comes apart block by block.
- Dock: paint (colour the dragon so no two parts that touch match), oars (lift the one with nothing on top of it), channel (break a way through the ice floes; numbers at the edges say how many in each line; needs the other two) -> the great boathouse doors open on a fjord under the aurora. The ship stays still.

- Written: code `src/rooms/viking.js`, `src/rooms/viking/{kit,script,hall,cave,dock,logic}.js`; guide `puffin()`; art `viking.py` (shared), `vikart.py`/sky pictures, `viking_hall.py`, `viking_cave.py`, `viking_dock.py`; tests `play-viking.mjs` (parts hall, cave, dock), `logic-viking.mjs`. Voice recorded (norman 1.2).

### Theme 16, Lost City of Atlantis (id `atlantis`), live since 1 Jan, all new kinds of puzzle
- The city sleeps under its glass domes at the bottom of a warm blue sea. Everything's dry inside. Once every hundred years somebody has to wake it, and this year nobody's turned up but you. Guide: Hector, a hermit crab who lives in a little brass diving helmet, with a very deep and dignified voice (Piper `norman`, pitch about .92). Rooms along -x: `atlantis_hall`, `atlantis_reef`, `atlantis_dome`; code `src/rooms/atlantis/`.
- Hall of Tides (marble, a moon pool): mouths (pearls of every size in every row and column, and a fish always opens her mouth for the bigger one), tangle (a fishing net in a knot: swap the floats until no ropes cross), leaps (a glass dolphin jumps exactly as far as the number she's on; needs the other two) -> a giant scallop shell folds up like a fan.
- Reef walk (glass roof, fish outside): atoll (raise the islands: each number is an island that big, the sea stays in one piece), oysters (pearl lock: how many are right, how many are in the right place), turtles (move the pile of turtles to the far rock, never a big one on a small one; needs the other two) -> the waterfall stops and there's the way through.
- Star dome (the dark city all round): stand (hanging bits of glass make a picture from one spot only), song (the whale sings, you answer), streets (join each pair of crystals with a street of light, no crossing, every square filled; needs the other two) -> the whole city lights up and a whale goes over.

### Voices (Kokoro, since 2 Jan 2027)
- The owner said the dodo sounded glitchy, paused at random and had the wrong tone. They were right: a speech-to-text listener heard "Hello, do white your feet, I'm Miss D'Pemba". Piper is gone. Every guide in every room is now **Kokoro-82M** (Apache 2.0), made by `tools/voice/speak.py <models dir> <room> <lines.json> docs/voice/<room>`.
- `tools/voice/cast.json` is who sounds like what (a blend of Kokoro voices, pitch, speed). `beats.json` is the few waits in an ending, only where there's something to look at. `say.json` (if there is one) is how to say a name it gets wrong.
- How to record a room: `node test/lines.mjs <room> lines.json`, then `speak.py`. It listens back to each line with Whisper, prints how much was heard right, tries again if it's under 98.5%, and prints `LOW` if it stays under 97%. It also prints when each sentence of the ending starts: set `when` and `endsAfter` in `src/rooms/<room>.js` from that.
- Set-up (about 10 minutes): a Python 3.12 venv with `kokoro-onnx misaki[en] faster-whisper librosa lameenc soundfile torch==2.6.0` and spaCy's `en_core_web_sm`; `kokoro-v1.0.onnx` and `voices-v1.0.bin` from github.com/thewh1teagle/kokoro-onnx (release `model-files-v1.0`).
- **Words with two sounds and unusual names have to be looked at, not listened to.** Whisper writes "Take a bow" whichever way it's said. `say.json` holds the right sounds (`[bow](/bˈW/)`). For a new room, print what misaki makes of every name and of bow, row, wind, read, live, close, used, tear and lead. On 2 Jan that turned up "take a bow" said like a bow tie, three "read"s said "red", and Pilar said like "pillar".
- A countdown needs a breath of its own at 0.78 speed (`SLOW` in `speak.py`), and its last word something to start from: "And one."
- `squeeze()` in `speak.py` brings any pause inside a breath down to about half a second. The octopus and the dormouse trail off in a whisper that isn't quite silence, so their gaps had grown to .86 s. A line said faster than 218 words a minute is said again slower by itself.
- A line with an apostrophe in a `'...'` string stops the whole room loading, and nothing but opening the room shows it. Run `node --check` on changed files, and a story test on the room.
- Never say one short sentence on its own: it comes out clipped or flat. `breaths()` puts neighbours together.
- **Pace:** about 4 syllables a second is right for a clue heard once in a headset (3.6 to 4.2). Over 4.4 sounds rushed. The speeds in `cast.json` were set from that on 2 Jan.
- After recording a room, its ending has to be timed again: `g.finish()` in most rooms is a plain number of seconds (`g.finish(); }, 26)`), in the others it's `endsAfter`. It must be later than the start of the speech plus its length plus a second or so. The West and a few others used to cut the speech off.
- **Recording takes about two hours for all 22 rooms** and 1.7 GB for each copy of `speak.py`. Two at once, with one browser test beside them, is all this machine holds; more than that and tests die with "Target crashed", which says nothing about the game.
- **The voice has its own path to the speakers** (`say` in `audio.js`). It used to share a compressor with every other sound, so it swelled and dipped with each tick of a clock. The music steps back while anyone's talking.

### Lessons from themes 7 to 12
- **Passing remarks used to swallow presses** (found 31 Dec by a two-player game: "Phone has joined you" floated over the puzzle). `speech.thru` lets aim and presses straight through a `toast`, and working something through it clears it (`Interact.brush`). The guide's words with OK still block and wait. The robot now leaves remarks up, so it meets what a person meets; `story.mjs` checks it on a phone and in the headset.
- `test/fits.mjs <room>` reads every sign on every level, before and after each puzzle, and finds writing that runs off the edge or into other writing. It found faults on six signs. `test/sounds.mjs` checks that every sound the code asks for exists. Both are in `npm test`.
- `Theme.greet` turns each guide's body to where people stand the first time it's shown (birds on perches only turn half round: `userData.perch`). Before 31 Dec several sat with their backs to the room, live ones too. `test/guides.mjs [rooms]` measures it.
- `test/geometry.mjs` takes four more numbers after the box for open-air rooms: x0,x1,z0,z1, where flicker is looked for.
- The city outside the apartment is in the dressing room's art, so pictures made with `only=1` show black windows; the real game doesn't.
- Black lacquer must be a dark metal (`penthouse.py`), or a piano turns into a hole in the picture.
- The first two hints of a puzzle are recorded, so their words must be the same on every level. `logic-<room>.mjs` checks it.
- The robot player fails if it hasn't solved anything, because a wrong room name used to pass without playing. The third argument of a play script is the part, the fourth is the picture prefix.
- See-through leaves and blossom that light themselves need `alphaTest` carried over in `theme.js` (done), or they show as white cards.
- If the same code runs in two trial copies, never refresh a copy while a test is running from it.
- A `Socket` turns away a second item when it's full unless it's made with `swap: true`. Anything where the player tries things out needs it.
- Signs: use `say()` (theme kits) so the words are sized to fit the box; fixed font sizes ran off the edge of some signs.
- The mansion's flat candle flames are now real flickering ones (`wicks` in `theme.js`).
- Two-player plays (`DUO=1 node test/play-<room>.mjs ...`) need the machine to themselves: pause a bake with `kill -STOP <pid>` and start it again with `kill -CONT <pid>`.
- Textures on a curved or long surface must repeat without a join (`wrap()` in `gikart.py`).
- Order of work for a theme: logic with maths checks, art, rough bake, plays, `npm test -- <room>`, voice, proper bake, geometry again, index entry, build, `prune`, push, `site.mjs` and `live.mjs` on the live address.

## Playing together

- Up to 4 players on any mix of headset, phone, computer. `src/core/net.js` (link), `src/core/avatar.js` (what a friend looks like), front page section in `index.html` + `src/main.js`, headset menu rows in `Game.friends()`.
- PeerJS (MIT) and its free public introduction service. Whoever invites is the hub; players then talk directly. Id is `vrer-` + five figures; link is `?join=12345`. No server of ours. If mobile networks refuse direct links, the upgrade is a small relay (Railway) or paid TURN.
- Everyone builds the same room from the same theme + seed + level. Then each *action* is sent and done again on the other screens through a stand-in pointer (`Remote`): p press, g grab, t touch a socket and keep, u put in socket, d let go, b start turning, r dial value, m slide, e end, c shared custom event, s puzzle solved. Things are numbered in the order they're built (`thing.nid`, `socket.sid`), so **a room must create its things in the same order on every device**.
- Anything that happens because of where someone stands or waves must go through `T.share(name, puzzleId, fn)` (temple torch and stones, wizard droppers). Guides are `mine: true`: they answer only the person who asked.
- Late joiners get the solved list and then a replay of the log of unfinished puzzles. If the link drops, everyone keeps playing; it reconnects by itself and each side sends the actions the other missed (`Net.box` / `Net.boxes`), then swaps solved lists. `node test/net.mjs [short]` covers late joining, two people grabbing one thing, dropped links, a full game, starting again and wrong codes.
- Difficulty chosen in the lobby now rebuilds the room if it differs from the one it was built with (it used to do nothing in five themes).
- Test: `DUO=1 node test/play-temple.mjs medium 5 court` (any play script, with or without VR=1) adds a pretend Android phone as a second player and compares both screens at the end. "only solved because it was told so" means an action didn't carry across.
- `DUO=guest` makes the robot the one who joined. Pair tests draw at 2 to 3 frames a second, so never run them beside a bake; `game.tapMs` stretches the tap time for them.
- A puzzle that depends on *how long* something rests (safe dial) is decided by the screen of whoever last touched it, then shared.
- `?broker=host:port` points at a different introduction service (tests run their own).

### Who decides, since 2 Jan
Two people pressing the same things at the same moment used to drift apart: each screen did its own press first and the friend's second. Now the host (whoever started the game) settles the order of presses. A friend's press goes to the host and is done when it comes back, about a tenth of a second. If the host has gone silent for a second and a half it is done at once instead. Picking up, putting down and turning still happen straight away. Every two seconds, when all is quiet, the host says how its room stands (`state`), and a friend's screen that has stood differently twice running puts itself right (`tidy`). Before any press, whatever was due to have finished by then is finished first (`catchUp`), and only that: pushing everything forward made one screen refuse a press the other took. Presses that came to nothing aren't written down.

Saved games and late joiners replay the same record. It carries times, so what was refused then because something was still moving is refused again. Pieces of a finished puzzle aren't in it, so they can lie in another right order.

### Double check of joining, 31 Dec
The owner asked whether adding another player really works and is easy. It mostly did, but these were real faults and are fixed:
- **A blip killed the invite.** If the inviter's internet dropped for a few seconds, their link was destroyed for good. Now the link is never thrown away once it has opened, and it reconnects every 2.5 seconds.
- **Early friends were turned away.** Opening the link before the inviter was ready said "can't find that game". Now it waits up to 10 minutes and gets in by itself.
- **Busy phones thought they'd lost the connection.** The heartbeat ignores its own stalls, and the limit is 22 seconds.
- **Old copies of the page.** Every build carries a stamp (`__BUILD__`). If two players have different ones, the older page refreshes itself once and carries on joining.
- **One failed download** used to end the attempt. Now it tries again three times.
- **Joining from inside the headset** left the start panel off to one side. `Loco.place` now refreshes `game.eye`, and the panel is placed again on arrival.
- **A slow phone missed a friend's taps.** A phone that draws a few frames a second was still showing something sliding when the next move arrived, and threw that move away. Movements now run on the clock rather than on frames (`Theme.anim`, `Net.clock`), and a screen that has fallen behind finishes what it's showing before it does the friend's next move (`Net.catchUp`). `test/lag.mjs palace|wizard` plays a quick player against a phone that can barely keep up.
Made easier: the inviter's page shows a square to point a phone camera at (`qrcode-generator`, only loaded when needed); Join a friend in the headset opens a five-figure keypad; guests are told whose game they're in; two people with the same name become "Phone" and "Phone 2".

**How to play** (`Game.how`) comes up by itself the first time on each device, and is in the start panel and the pause menu after that. In the headset, `src/core/coach.js` labels the real buttons on each controller while it's open. With bare hands, pointing at the wrist watch and pinching opens the menu (`Interact.onWatch`). Tests hide it unless the address has `&how`.

Tests: `join.mjs` (joining troubles), `together.mjs` (three players finish a room, follow to the next, the inviter leaves), `how.mjs` (first-timer view and bare hands), `net.mjs`. `crowd()` in `test/lib.mjs` gives each player their own browser, about five times quicker. Never run more than two of these games at once. Full round passed 31 Dec: joining, three together, slow phone, two in VR (temple, palace, museum), and all six themes alone on mixed levels, plus menus, leaving, saving, comfort and handling. Not testable from here: two different home networks, or mobile data.

## Playing on a flat screen (phone, computer)
Reworked 27 Dec after the owner played alone on an Android phone. Two faults: a key flew home when they tapped to walk with it, and dragging or pinching that happened to start on a letter picked the letter up again and again.
- **Nothing happens when a finger lands.** `desktop()` in `input.js` waits: lifted without moving = tap (`Interact.tap`); moved = turn the dial or slide it started on, else look round; second finger = zoom. A pinch never leaves a tap behind. Fingers get a small margin for tiny things (`feel`).
- **What you hold stays in your hand** (`tapHolding`). Tap where it goes to use it, a button or dial to work that, anything else (floor, wall, furniture) to walk there (`loco.towards`). Only the Put back button returns it, or a tap on a page you've finished reading.
- On a flat screen only *pointing* at a place counts for `Socket.score`, not standing near it, and not places beyond the bit of floor you tapped.
- Zoom goes back to what it was when you put something down, and resets when you walk. Zoomed in on a page, dragging slides the page (`Item.slideBy`).
- The very first tap after opening the game used to be ignored (the pointer wasn't active yet). Fixed.
- **Why the robots missed it:** the mouse robot is put straight where it needs to be, so it never walked with anything in its hand, and it never dragged. `test/finger.mjs` (`FINGER=1` on any play script) plays with real touches and walks by tapping; `test/touch.mjs <theme> [upright|wide]` tries taps, drags and pinches on the things in every room. `test/menu.mjs` checks the menu works with your hands full.
- Checked 27 Dec: all 18 rooms played by finger; touch test on all six themes (upright or wide); mouse, headset and two-player runs. A two-player finger run can report "only solved because it was told so": traced, and the friend's screen was 5 ms behind on a slow test machine. Harmless. Not yet confirmed on the owner's own phone.

## Decisions

- three.js rather than Unity, Unreal or Godot: opens from a link on anything, no install. GLB art can move to an engine later if the owner ever wants an installed app.
- Baked lighting everywhere. Real-time lights only touch things you hold or turn.
- Answers are shuffled per game (clock time, word, tune and so on) so the headset can be passed around.
- Every visit starts fresh: the page opens on the start menu and every room is at the beginning (owner's decision, 30 Dec). A game is only kept if the player presses Save game; see "Leaving, saving and the guide's words".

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

## Space Station puzzle plan (theme 5)

The crew has gone home for the holidays and the station is asleep. Guide: Pip, a small round robot. Rooms along -x: `space_hub`, `space_lab`, `space_bridge`, joined by sliding hatches.

Crew deck (big window onto a ringed planet)
1. grid: light squares so every row and column reaches its total.
2. signal: listen to a tune with lights, play it back, three times, longer each time.
3. cargo: fit every crate into the bay, no gaps -> hatch.

Science deck
4. rods: find the hidden colours from green and amber feedback -> reactor wakes.
5. dna: fill in the eaten signs from their partners and the repeat -> greenhouse.
6. rover: give Dusty her whole list of moves: crystal, then home pad -> hatch.

Bridge
7. course: star route that burns exactly the fuel there is.
8. dock: three dials line up the hatch; on medium and hard they affect each other.
9. launch: checklist of switches, using the first reactor rod and the fuel figure -> shutters open on Earth.

## Rebuilding the art from scratch

Needs: `pip install bpy piper-tts pyoidn pillow`, KTX-Software 4.4, Google fonts (Cinzel, Lora, Pinyon Script, and Chakra Petch Bold saved as `Chakra.ttf`). Set `ASSETS FONTS OUT PY`, fetch Poly Haven files with `tools/art/fetch.py`, then `tools/art/bake.sh study` and `node tools/pack.mjs $OUT <ktx> mansion_study`. For the sharper close-up pictures run `tools/art/sharpen.py` first: it writes 2048-wide versions to `raw/hi/`, which `pack.mjs` prefers. All 18 rooms were packed this way on 30 Dec (15 to 22 MB each).

## Museum Heist puzzle plan (theme 6)

Night in a museum. A friendly heist: the Moonstone on show is a glass fake; find the real one and put it back before opening time. Guide: Duchess, a stone cat who talks. Rooms along -x: `museum_gallery`, `museum_tomb`, `museum_vault`; code `src/rooms/museum/`; surfaces from `tools/art/musart.py`.

Grand gallery (chequered marble, busts, gilt frames)
1. vase: a broken Greek vase in rings; stack them on the spindle so the outline runs smooth -> drawer gives the ultraviolet torch.
2. prints: torch shows fingerprints on the keypad; the brighter the print, the later it was pressed -> curtain opens on two paintings.
3. fakes: two paintings that should match; touch what differs -> the great moon painting swings open.

Egyptian tomb (painted walls, star ceiling)
4. cartouche: press the signs that spell the pharaoh's name, using the stone alphabet -> stands rise.
5. pyramid: move the stepped pyramid to the far stand, one block at a time, never a big one on a small one -> maze lit.
6. maze: slide the gold scarab through the stone maze to the sun -> tomb wall sinks.

Vault (riveted steel, deposit boxes)
7. lasers: drag the pegs until no two beams cross -> shutter over the safe lifts.
8. safe: turn the dial, watch and feel for the click, three numbers -> safe opens on five moonstones.
9. gems: test each on the lamp, scale and frost plate; only one matches the card; set it on the stand -> vault door opens, dawn.

## Pirate Galleon puzzle plan (theme 7, draft)

The *Sea Magpie*, at anchor in a quiet moonlit cove. Nothing rocks and nothing outside moves. The crew is ashore; Captain Morwenna Flint has promised a share of her treasure, and the rowing boat home, to anyone clever enough to find where she hid it before the tide turns. Guide: Inky, a small octopus in a jar. Rooms along -x: `galleon_hold`, `galleon_guns`, `galleon_cabin`; code `src/rooms/galleon/`; shared art `tools/art/ship.py`.

Cargo hold (lanterns, barrels, moonlight down through the grating)
1. keys: a sea chest with the stamp of its key pressed in wax; pick the right key off a board of keys -> two jugs.
2. grog: two jugs with no marks between them, a barrel tap and a drain; put exactly the right number of pints on the cook's scale -> cannonballs drop into the rack.
3. chute: three cannonballs roll down a board of wooden gates that flip each time a ball goes past; set the gates so each ball ends in its own bucket -> secret door in the planking.

Gun deck (cannon, open gunports, moonlit sea)
4. map: find the torn pieces hidden round the deck and fit them together on the table.
5. chart: follow the ship's log leg by leg on the squared chart and mark where she ended up -> gives the range.
6. cannon: load it in the order in the gunner's rhyme, set the height for the range, light it -> it blows the planks off the captain's door. A soft boom with a slow fuse, so nobody is startled.

Captain's cabin (great stern windows)
7. pearls: jump pearls over each other until one is left -> little spade.
8. sand: a tray model of the island; each hole you dig tells how many steps away the treasure is -> compass needle.
9. helm: with the needle in, turn the ship's wheel to the headings you get by reading the map from landmark to landmark -> treasure, sunrise, boat home.

## Midnight Express puzzle plan (theme 8, draft)

The Midnight Express has stopped at a little mountain halt in the snow. The crew are warming up in the station house, and there's nobody aboard but Barnaby, a dormouse porter who lives in the sugar bowl. Get the engine warm and the signals set, sound the right whistle, and she can go home for breakfast. The train never moves and nothing slides past the windows; it ends with dawn, a green signal and a whistle. Rooms along -x: `train_dining`, `train_mail`, `train_cab`; code `src/rooms/train/`; shared art `tools/art/train.py`, pictures `tools/art/trainart.py`.

Dining car
1. frost: carry the hot teapot from the stove to the frosted windows; each clears to a sign and a number. The cabinet's wheels ask for the signs in order -> six tickets.
2. tickets: one ticket is false. Check them against the rules and the route board, put the false one in the brass press -> sugar tongs.
3. sugar: stack lumps on the tray so that its two shadows match the two cards -> the marquetry panel slides aside.

Mail van
4. telegraph: a lamp and a sounder tap out the name of a halt; read it off the chart, tap it on the map -> wagons for the railway.
5. shunt: a model railway with three sidings; put the wagons in the order on the card -> a folded ticket.
6. punch: the ticket was folded and then punched; mark where the holes are when it's opened out -> the letter rack slides aside.

Engine cab
7. coal: the stoker's game against Barnaby: take lumps from the heaps, whoever takes the last one wins -> the fire is lit.
8. levers: five signal levers that lock each other; pull them all -> signal lamps.
9. whistle: the rule book turns what you can see from the cab (flag, engine number, lamps, steam, snow) into short and long pulls -> dawn, green light, home.

## Luxury Apartment puzzle plan (theme 9, draft)

A penthouse on the fortieth floor on New Year's Eve. Coco Vandermeer collects games and never sends an ordinary invitation: her guests have to find their own way from the front room to the roof terrace before the fireworks. Guide: Winston, a sausage dog in a bow tie on a velvet cushion, who has been told not to help and can't resist. Rooms along -x: `apartment_lounge`, `apartment_kitchen`, `apartment_dressing`; code `src/rooms/apartment/` (`logic.js` is written and checked). The view of the city is still, and there's a wall or glass between the player and every drop, so nobody feels the height. Fireworks are far away and soft.

Lounge (great windows over the city, a grand piano, a wall of pictures)
1. city: a model city on the glass table. Every row and column has one tower of each height, and the number at the edge says how many towers you'd see from there -> a drawer with the photographs.
2. photos: hang the photographs in the order they were taken. The plant grows, the tower outside goes up and the cups on the shelf add up, but no photo shows everything -> the chess knight.
3. knight: every hop of the knight has to land on a pawn; clear the board -> the fireplace turns round.

Kitchen (marble island, copper pans, a wall of wine)
4. chocolate: cut the slab into oblongs, each with one number and that many squares -> a treat for Winston, and the dumb waiter wakes up.
5. waiter: three buttons go up or down so many floors; bring the dumb waiter from below to the right floor -> the patch leads.
6. wires: join the matching plugs on the patch board without crossing cables -> the wine wall swings open.

Dressing room (mirrors, a wall of shoe boxes, the way out to the roof)
7. shoes: open boxes two at a time and find the pairs -> crystal drops.
8. mobile: hang the drops so every bar hangs level (weight times distance) -> the terrace shutters rise.
9. countdown: rockets on the terrace with fuses of different lengths; light each at the right number so they all go up together at nought -> midnight, fireworks, party.

### Theme 17, Santa's Workshop (id `santa`), all new kinds of puzzle
- Christmas Eve, and everybody has nodded off from the cocoa. Guide: Nutmeg the robin (Piper `cori`, pitch about 1.33, pace .95). Nine jobs to do before the sleigh leaves. At the end Santa wakes, waves, and flies across the moon.
- Toy shop: cube (print a flat card so that it folds into the block), presents (one present beside every tree, like tents), machine (put the boxes of a toy machine in order; needs the other two) -> the front of a giant doll's house folds back. Post room: snips (cut a folded snowflake to match), letters (who tells the truth?), advent (number the 24 doors so they touch in order; needs the other two) -> the calendar rolls up over a doorway. Barn: clocks (what time is it there?), quilt (patches, some fussy about neighbours), round (the shortest trip round every house; needs the other two) -> ending, 52 s.
- Rooms along -x: `santa_shop`, `santa_post`, `santa_barn`. Code `src/rooms/santa.js`, `src/rooms/santa/{kit,script,logic,shop,post,barn,claus}.js`; guide `robin()` in props.js. `santasky.py [px per degree] [samples]` paints the village all round (`gen/santa_sky.jpg`; 18 and 20 for the final).
- What the code needs from the art. Shop: `cube` S wall, `presents` table near x -.2 facing east, `machine` N wall bench, `leafA..leafD` in the W wall (each .43 wide, opening 1.72 x 2.40, hinged at their outer or joint edge, A and B on the three.js -z side), `fire0..`, `steps`, `guide`, `spawn`. Post: `snips` desk by the S wall under a big arched window, `bigflake` in the middle of that window, `letters` N wall, `pig0..pig4` pigeonholes, `advent` roller at about 2.66 over the W doorway (1.50 x 2.30), `daycard`, `steps`, `guide`. Barn: `clocks` N, `quilt` S, `round` table at x -13.9 facing east, `gift`, `giftcard`, `steps`, `guide`, `yard`, `seat`, `sleigh` ('move'), `doorN`, `doorS` (open outwards, about 2.60 x 3.3). The code puts the moon at three.js (-69, 11, -4).

### Theme 18, Sweet Factory (id `candy`), planned, all new kinds of puzzle (checked against every puzzle used so far)
- Butterworth's Sweet Factory has been shut for thirty years. Miss Butterworth is ninety-three and wants to hand over the keys, but only to somebody who can get the chocolate running again. Guide: Humbug, a round bumblebee with black and white peppermint stripes, chief taster, takes it very seriously (Piper `john`, pitch about 1.2). Nothing that looks like or sounds like Willy Wonka. A warm summer evening outside. Rooms along -x: `candy_shop`, `candy_works`, `candy_garden`; code `src/rooms/candy/`; prefix for pictures `candy_`.
- Shop (jars to the ceiling, a marble counter, brass till and scales, bow window on a street of pastel houses): labels (every tin has the wrong label; each gives you one sweet to try; work out what's really in them and swap the labels, then ring the bell), mix (fill the bag with so many sweets that weigh this much and cost that much), tray (swap neighbours to line up three, they pop and the rest drop: clear the tray in so many swaps; needs the other two) -> the wall is a giant bar of chocolate, and it melts down into a slot in the floor.
- Works (cream tiles, copper kettles, pipes, a conveyor): soda (glass tanks of sherbet: open a tap between two and they level out; get the last one exactly to its mark), toffee (a slab cracked into pieces, each with what its numbers make: every row and column has each number once), layers (stencils ice the biscuit one on top of another: put them in the right order to match; needs the other two) -> a curtain of liquorice laces winds up one at a time.
- Sugar garden (a glasshouse with lollipop trees, candy-cane posts, sugar flowers, a gingerbread house and a dry chocolate fountain): lace (one loop of liquorice, straight on at the white bonbons and turning at the black ones), pairs (box the chocolates two by two so that no two boxes are the same), fountain (each tier splits the chocolate left, right or half and half; fill every bowl with what it says; needs the other two) -> the fountain runs, the flowers open, the lamps light, and there's a jar with SWEETMAKER on it for you.

### Theme 19, Victorian Detective (id `sleuth`), planned 1 Jan, all new kinds of puzzle
- *The Night the Lamps Went Out.* London, a foggy autumn night. Every street lamp in the city has gone out at once. Miss Ottoline Finch, the great detective of 12 Lantern Street, is out looking, and she's left the case to you. Guide: Sergeant Bramble, a badger with a badge, in a deerstalker (Piper `norman`, pitch about 1.0). Nothing that looks or sounds like Sherlock Holmes by name. No crime worse than a missing key. Rooms along -x: `sleuth_study`, `sleuth_loft`, `sleuth_roof`; code `src/rooms/sleuth/`; picture prefix `slu_`.
- Study (fire, two armchairs, a wall of pinned cards and red thread, bow window on a foggy street): mantel (put everything on the mantelpiece back the way it is in the photograph), alibi (logic grid: who was where, and what they carried), jam (carved wooden cabs and carts stuck in the street, slide them to let the lamplighter's cart out; needs the other two) -> the coats on the long rail part in the middle, and there's a doorway behind them.
- Lamplighters' loft (rafters hung with hundreds of coloured lanterns, a brass plan of the streets, racks of poles): dancers (a message in little dancing figures; work out which letter each one is), lamps (light every street from as few corners as the numbers say, and no lamp may shine on another), cab (the cabbie never turns right: get him there; needs the other two) -> shelves of lanterns slide away left and right, one after another.
- Rooftop over London (chimney pots, a brass telescope, moonlit fog, the river and a clock tower): barges (find the barges in the fog from the numbers at the edges), cat (a kitten's got the key; she runs after every move you make, so corner her), accuse (a wall of portraits: turn down everybody who doesn't fit the clues; needs the other two) -> it was somebody who wanted to see the stars, just once. The lamps come on street by street, the fog thins and the stars stay out.

### Theme 20, Dinosaur Island Lab (id `dino`), planned 1 Jan, all new kinds of puzzle
- *The Egg That Wouldn't Wait.* Fernhollow Island, just before dawn, the morning after a storm. Dr. Wren Abara's team are still over on the mainland, and the last egg of the season has picked tonight to hatch. It's up in the treetop lodge, and its mother, a great gentle long-neck, can't get to it. Guide: Mabel, a giant tortoise of a hundred and eighty-one, dry and slow (Piper `cori`, pitch about .9, pace 1.12). No scares: every animal is a gentle plant eater, and nothing ever comes close fast. Nothing that looks or sounds like Jurassic Park. Rooms along -x: `dino_hall`, `dino_lab`, `dino_nest`; code `src/rooms/dino/` (`logic.js` is written and checked); picture prefix `dino_`.
- Fossil hall (long-neck skeleton overhead, rock wall, tall windows on wet jungle): strata (each pit shows a few layers, oldest at the bottom; put all of them in order), names (criss-cross board for the hatchlings' names), tracks (cross the mud stepping only on prints in the order on the card; needs the other two) -> a wall of great curved ribs lifts apart like eyelashes.
- Hatchery (warm lamps, glass tanks, ferns, a light box): xray (glass plates with a few bones each: choose the ones that make one whole skeleton with nothing twice), eggs (take out eggs so no row has two alike, no two gaps side by side, the rest all touching), fence (switches into boxes that want both, either, only one or neither; light every lamp; needs the other two) -> the bamboo gate drops into the floor, pole by pole.
- Treetop lodge (thatch, rope rails, the valley all round, a nest with the egg): paddock (fence the field into equal pens with one of each animal), planks (cross the swamp, one plank in hand, and it has to reach exactly), ferns (she walks to the nearest fern she can see: lead her to the nest; needs the other two) -> sunrise, long necks come up out of the mist, the egg hatches, and its mother looks over the rail.
- Art files (1 Jan): `dinosky.py` paints the valley (`gen/dino_sky|sun|jungle.jpg`; run `jungle 16 24`, `dawn 28 24`, `sun 15 24` one at a time), `dinoart.py` the flat art, `dinos.py` the animals (`creature(...)`, `face('mother'|'baby', ...)`), `dino.py` the shared kit, then one file a room: `dino_hall.py`, `dino_lab.py`, `dino_nest.py`. All three rooms are built and look good; they need bakes. Empties: hall `strata names tracks steps guide`, lab `xray fence eggs steps guide`, nest `paddock planks ferns steps guide egg`. Moving pieces: hall `ribsN/ribsS` (slide sideways in y behind the wall), lab `pole0..13` (drop into the floor), nest `eggbot eggtop baby(+lids) mother(+lids) herd mini_long|horn|plate|duck sunrise` (the sunrise is added on top of the sky, so start it at nought).
- Still to write: `src/rooms/dino/{kit,script,hall,lab,nest}.js`, `src/rooms/dino.js`, a tortoise in `src/core/props.js`, `test/play-dino.mjs`, `test/logic-dino.mjs`, the `run.mjs` entry, the menu entry, and `dino` in the picture list in `tools/pack.mjs`.

### Theme 21, Magician's Theatre (id `theatre`), planned 1 Jan, all new kinds of puzzle (checked against the first hint of every puzzle so far)
- *The Vanishing Act.* The Great Orlando stepped into his own cabinet at rehearsal and didn't come out. The house opens at eight. Guide: a white rabbit in a bow tie, sitting in a top hat, grand and easily offended, who says he's only the rabbit. The secret, told at the end: he IS Orlando. The trick went wrong. (Little slips along the way: "I always", "well, HE always".) Rooms along -x: `theatre_dressing`, `theatre_wings`, `theatre_stage`; code `src/rooms/theatre/`; picture prefix `thea_`.
- Dressing room (a mirror ringed with bulbs, old posters, a rail of capes, hatboxes, a trunk, doves): minds (six cards of little pictures; four people in the audience each say which cards theirs is on; find the one picture), marquee (the light-up sign's letters slide round and round a whole row or column at a time; put the words back), deal (self-working card trick: one on the table, the next to the bottom, and so on; stack the packet so they come out in order; needs the other two) -> a wall of giant playing cards turns over, one after another, and folds away.
- The wings (ropes and sandbags, star-painted cabinets, the back of the scenery, a prop table): rings (silver rings that look linked; some are and some only lie on top of each other; unlock just so many and the lot comes apart), cloak (cut the starry cloth into pieces; each has one gold button and looks the same upside down), bill (put the acts in order so nobody's in two running; needs the other two) -> the great red curtain goes up in swags.
- The stage (footlights, and the whole dark theatre out in front: gold balconies, red seats, a chandelier): seats (red and gold cushions: never three the same in a line, and as many of each in every row and column), gels (each row lamp and each column lamp gets a colour, and the stage floor shows the mix; match the card), cabinets (he only walks to the right; whoever goes into a cabinet comes out of its twin and keeps going; pair them up so he goes through every one and ends on the star; needs the other two) -> he comes back as a shadow on a lit paper screen: a rabbit that grows into a man in a top hat and bows, and the ears are still there. The chandelier comes on, doves, roses.

### Theme 22, Time Machine (id `time`), planned 1 Jan, all new kinds of puzzle (checked against the first hint of every puzzle so far)
Story: Professor Quill built a time machine and took one tick out of the works to do it. It's been four o'clock ever since. Guide: a **dodo** in a knitted scarf with a brass pocket watch ("I'm told I'm extinct. I don't feel extinct."), fetched from 1660 by accident. Get the machine going, start the clocks, take the dodo home. Ending: the big ring opens on a beach in Mauritius, 1660, full of dodos. "I thought I was the last one. I was only early." Nothing moves the view; the time stream outside the portholes only glimmers.
- **Section 1, the Professor's attic, 1899** (copper, bottle green, blueprints, rain on a skylight, a great round brass door): `calendar` (suguru: each patch of days holds 1..n, no equal neighbours, corners count), `tubes` (thermometers: glass tubes fill from the bulb, totals on the edges), `lost` (things left in the wrong age go back in the right drawer: fossil, scarab, helmet, kettle, moon boot, robot hand; opens the door).
- **Section 2, inside the machine** (round brass cabin, red leather, portholes on six ages): `valley` (plant THEN, see NOW and LATER change at once: acorn to tree to giant or log, sheep eat acorns, water helps; make LATER match the picture), `rewind` (a tray of coloured blocks that turn four at a time; the log says what was pressed, undo it backwards), `echo` (a clockwork mouse whose echo does the same moves a few beats late; both must stand on their plates at once).
- **Section 3, the garden at the far end of time** (white terrace above the clouds, glowing trees, a ringed moon, the great ring): `mosaic` (each number counts lit tiles in its 3 by 3, makes a picture), `bloom` (flowers open every so many years; jump back and forth until all are open at once), `hands` (the great clock: press a number and both hands swing that many places, each way; clear them all).

### Lessons from the New Year stretch (1 Jan)
- Very dark pictures (night skies) showed steps of colour once packed. `dim(p)` in `tools/art/sleuth.py` saves them brighter (`..._dim.jpg`), and `skyward(m, true)` in `src/core/theme.js` turns them back down and adds a very fine grain. Any backdrop whose paint name has `_dim` in it gets this.
- A wood texture that's darker at one end shows a line across the floor where it repeats. List it in `UNEVEN` in `lib.py`; `tools/evenup.mjs <out> <part of the picture's name> <rooms>` fixes rooms that are already baked.
- `test/backs.mjs` finds pieces facing the wrong way (they bake black). Harmless ones are listed in `test/backs.ok`.
- Small repeated props made in the game code should be marked `still(...)` so they're drawn together: the Sweet Factory's shop went from 175 to 156 draws that way.
- The Sweet Factory and the Victorian Detective both have their voices recorded in `docs/voice/`. Neither goes in `src/rooms/index.js` until its full check has passed.
