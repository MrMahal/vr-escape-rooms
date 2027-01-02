# VR Escape Rooms: project brief for Claude Code

A set of themed VR escape rooms that open from one short web address. Read `PROGRESS.md` first in every session and after any compaction, then carry on from "Where we are".

## What the owner asked for

- Runs in the Quest 3 / 3S browser from a simple link: `https://mrmahal.github.io/vr-escape-rooms/`. Also opens on a phone, tablet or PC.
- Themes in this order: Clockmaker's Mansion, Lost Temple, Wizard's Academy, Maharaja's Palace, Space Station, Museum Heist. Finish and test one fully before starting the next. Puzzles should differ between themes.
- Each theme has at least three sections joined by secret doors. About 60 minutes on medium.
- Mysterious, no scares. Rich to look at, never plain.
- **Motion sickness is the top concern.** Teleport by blink and snap turning by default. The view never moves by itself. Joystick walking exists but is opt-in.
- Standing or sitting, switchable at any time.
- Easy, medium and hard. Timer defaults to 60 minutes, can be changed or switched off. Hints always available.
- Not impossible: every puzzle can be solved from clues in the room, and there's a "do it for me" once hints run out.
- Up to four can play together from any mix of headset, phone and computer (see "Playing together" in `PROGRESS.md`). It must also be fine alone.
- Owner is asleep for long stretches: decide sensibly, don't wait.

## Faults that must not happen (seen in an earlier VR project)

- Light or shadow coming through walls. All room light is baked in Blender; the game has no shadow-casting lights.
- Gaps where walls meet, or being able to teleport through a wall.
- Flickering surfaces (two faces in the same plane).
- Things that float, sink or don't connect.

`npm test` checks these. Never call a room done until it passes, and look at screenshots too.

## How it's built

- three.js + WebXR, bundled by Vite. No game engine: a web link has to open instantly on any device.
- `tools/art/*.py` build each section in Blender (bpy) from code plus CC0 Poly Haven models, then path-trace a lightmap. `tools/pack.mjs` compresses to KTX2 + meshopt into `docs/a`.
- `src/core` is the engine (input, grabbing, dials, comfort, sound, menus). `src/rooms/<theme>.js` holds a theme's puzzles.
- `docs/` is the published site (GitHub Pages, branch `main`, folder `/docs`). `npm run build` writes it. Every push to `main` goes live.
- Node kinds in the art: `static` (merged, baked), `move` (own node, baked), `dyn` (held or turning, lit live).
- All sound is synthesised in `src/core/audio.js`. The guides' voices are Kokoro-82M (Apache 2.0), made and checked by `tools/voice/speak.py`; see "Voices" in `PROGRESS.md`.

## Working rules

- The owner wants short, plain, non-technical updates.
- Save progress in `PROGRESS.md` as you go, then commit and push.
- Budgets per view on Quest 3: under 120 draw calls, under 600k triangles.
