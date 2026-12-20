# Roadmap

What is left to do. Finished steps are in `docs/devlog.md`, with the same numbers. A step is marked `[x]` when its test
passes.

Phases 0 to 9 are done: console and recompiler (0-4), CD-ROM² (5), Ys recompiled (6), no BIOS file (7), PC version (8)
and publishing on GitHub (9).

## Decisions that still apply

- Settings and saves stay next to `YsRecomp.exe`; nothing goes to AppData.
- The options menu is in English and uses the game's look and font.
- No save states, only the game's own save.
- Esc opens the menu. "Quit" is inside it and asks for confirmation.
- PC features (menu, volumes, scaling, controls, pacing) don't touch the simulated console, so the comparisons with
  Geargrafx and the interpreter stay valid. The exceptions are noted in the session (`# menu`, `# dialog`).
- What the PC version needs to know about the game is read from its code and RAM, not guessed from the picture.
- PCERecomp stays generic, with nothing about Ys.
- Both projects are MIT. `tools/reference_trace` in PCERecomp links Geargrafx, so it is GPL-3.
- The release is built locally, since the generated C needs the disc. The zip includes the launcher images and the menu
  font. ROMs, BIOS images and generated C never go to Git.

## Phase 8 leftovers (optional)

Things that are still guessed (full list in `docs/technical_notes.md`). Each one needs some digging in the game's routines
first.

- [ ] **8.89 — Adol's shape, direction and step from the game (equipment).** Today: the 36 frames compared in VRAM
      (`equip_frame_of`) and Adol normal/on ice by palette number (13/14). Research done (`ys_notes.md`, "How the game sets
      Adol's shape"): pose and bits are the same in monster form; what changes is the file the game decompresses for set 0
      (routine `$80:4FBD`, decompression at `$4FFC`, base at `$4CCD`). Missing: read the conversion at `$507B`, find the
      files of normal Adol, the blue and the yellow monster; then the shape from what the game loaded and direction and step
      from the pose (`$2EF8`, as on ice).
- [ ] **8.90 — Equipment colors without a reference palette** (`color_set`): find who writes the colors during the statue
      glow (every 6 frames, outside the fade routine) and when the yellow monster turns back.
- [ ] **8.91 — Windows and scenes without fixed timeouts**: the window box kept for 8 frames (`CROP_WINDOW_OFF_FRAMES`: when
      switching windows one frame has none; find in the window system the sign that another one will open), the scene held
      up to 600 frames (`CROP_SCENE_HOLD_MAX`), the scene by window touching the map edge, and the ghosts of the pink
      borders (`RING_GHOST_FRAMES`: use the windows of the frame whose shown list was built, not 8 frames by equality).
- [ ] **8.92 — Leftovers**: room change by the game's routine instead of a jump over 16 points (`MOTION_JUMP`); black screen
      and GAME OVER text by the routine that writes the colors (`ys_fade.c`, `map_stray`); the area (file `$12`) that one
      session placed outside the disc map's spot (~300 instructions in the interpreter, `86:10E4`, session
      `20261102_202756`).
