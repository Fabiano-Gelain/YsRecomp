# Development

How to build, test and debug YsRecomp. See the [README](../README.md) for requirements and for the files you need in
`roms\`. Paths that start with `PCERecomp/` are in the [PCERecomp](https://github.com/Fabiano-Gelain/PCERecomp)
repository, which has the simulated console and the recompiler.

## Where things are

| What | Where |
|---|---|
| Recompiler (Python) | `PCERecomp/tools/recomp/` |
| Simulated console (CPU, video, sound, CD, BIOS in C) | `PCERecomp/runtime/` |
| PC version (window, menu, launcher, picture, extras) | `runtime/main.c`, `runtime/app/` |
| Code that reads the game's state | `runtime/app/ys_*.c` |
| Disc map, recorded sessions, coverage | `games/ys/` |
| Trace and test tools | `tools/trace/` ([README](../tools/trace/README.md)), `PCERecomp/tools/trace/` |
| Equipment drawings | `tools/equip/` |

## Build and test

| Command | What it does |
|---|---|
| `.\build.ps1` | Release build in `build\`; `-Verbose` shows the whole output |
| `.\build.ps1 -Test` | quick tests (~20 s) |
| `.\build.ps1 -TestAll` | everything except the history tests (~11 min) |
| `.\build.ps1 -TestHist` | old bugs replayed in long sessions (~6 min) |
| `.\build.ps1 -Package` | tests the package and writes `dist\YsRecomp\` and `dist\YsRecomp.zip` |

- Changing the recompiler or `games/ys/disc.toml` regenerates and recompiles the game's C (~12 min). Changes to the
  runtime only take a few seconds.
- The generated C is left out of link-time optimization on purpose: with it, each link took about 10 minutes.
- New tests need a label (see `LABELS` at the end of `CMakeLists.txt`). Tests that measure real time go in
  `TESTS_TEMPO_REAL`, so they run alone.
- Tests run with a hidden window and no sound (`PCE_HIDDEN_WINDOW=1`, `SDL_AUDIO_DRIVER=dummy`).

## Running

With no arguments, `YsRecomp.exe` reads `YsRecomp.ini` next to it. For development you can pass the disc directly:

```powershell
build\Release\YsRecomp.exe "roms\Ys Book I & II (USA).cue"
build\Release\YsRecomp.exe --bios "roms\[BIOS] TurboGrafx CD System Card (USA) (v2.0).pce" "roms\Ys Book I & II (USA).cue"
```

| Option | What it does |
|---|---|
| `--bios FILE` | use the real BIOS instead of the C routines |
| `--config FILE` | use another .ini |
| `--save FILE` | use another save file (`.brm`) |
| `--launcher` | always open the launcher |
| `--record FOLDER` | record the buttons pressed |
| `--input SESSION` | replay a recorded session |
| `--screen-dump FROM COUNT FOLDER` | save what the window showed, as BMP |
| `--window-size W H` | window size |
| `--audio-wav FILE` | record the sound sent to the device |
| `--frame-timing` | measure how long each frame stayed on screen |
| `--vrr` | V-Sync off |
| `--gg-mix` | mix the sound like Geargrafx |
| `--motion-cpu` (or F6) | build the smooth motion picture on the CPU instead of the GPU |
| `--turbo` | run without pacing or sound |

| Variable | What it does |
|---|---|
| `PCE_CD_LOG=1` | CD commands, ADPCM fade and rate |
| `PCE_AUDIO_LOG=1` | sound queue failures |
| `PCE_AUDIO_DEVICE=RATE:FORMAT` | pretend the device uses that format, e.g. `192000:S32` |
| `PCE_PACE_LOG=1` | frame pacing |

## Recorded sessions

`--record FOLDER`, or `record_sessions=1` in the .ini, saves the buttons pressed on each frame. F12 marks the frame on
screen, which helps to find a bug later. To check the new sessions:

```powershell
python tools\trace\check_all_sessions.py
python tools\trace\check_session.py <session.txt>
```

The first runs each session in the recompiled code and in the interpreter and compares them. The second compares one
session with Geargrafx, and needs a session recorded with the real BIOS.

## Conventions

- File paths are UTF-8: open files with `u8_fopen` (`PCERecomp/runtime/util/u8file.h`), not `fopen`.
- PCERecomp has nothing specific to Ys. What the game needs goes through generic hooks (`TraceExt`, `Pce.game_patch`,
  `Vdc.line_log`, session events, rules in `disc.toml`).
- PC features don't touch the simulated console. Instant dialog and menu music are the exceptions, and both are noted in
  the session.
- Anything that depends on what the game is doing should read it from the game's code or RAM, not from the picture.
- ROMs, disc images, BIOS files and generated C never go to Git. The one exception is
  `PCERecomp/runtime/bios/psg_tables.inc` (2 KB of sound driver tables).
- For each release, update the version in `runtime/app/ysrecomp.rc`, "What's new" in `package/README.txt`, the README and
  `docs/index.html`.
