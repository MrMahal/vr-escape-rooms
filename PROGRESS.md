# Progress log

## Where we are

- **Theme 1, Clockmaker's Mansion: all three rooms built, all 11 puzzles coded.** The robot player (`test/play.mjs`) solves every one with real mouse clicks.
- Still to do for theme 1: owl voice files (`tools/voice/make.py`), geometry checks, simulated headset test, save/resume and all-seeds test, final-quality bakes, build to `docs/`. Never tried on a real headset yet.
- Then the other themes in order.
- Repo is still private. GitHub refuses visibility changes from Claude's side, so the owner has to do it: Settings > General > Danger Zone > Change visibility.
- Hosting: GitHub Pages from `main` `/docs`. The owner has to switch it on (repo public, then Settings > Pages); the Pages API is blocked for Claude.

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

## Rebuilding the art from scratch

Needs: `pip install bpy piper-tts pyoidn pillow`, KTX-Software 4.4, Google fonts (Cinzel, IM Fell English, Pinyon Script). Set `ASSETS FONTS OUT PY`, fetch Poly Haven files with `tools/art/fetch.py`, then `tools/art/bake.sh study` and `node tools/pack.mjs $OUT <ktx> mansion_study`.
