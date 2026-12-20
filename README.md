# YsRecomp

A native Windows version of *Ys Book I & II* (TurboGrafx-CD, 1989), made by static recompilation: the game's machine
code is translated to C and compiled into a normal PC program. It runs from your own bin/cue and doesn't need a System
Card BIOS file. It also has a border crop for 16:9 screens, smooth scrolling above 60 FPS, CRT filters, an options
menu and a few other extras.

![Ys II on a 16:9 screen with the Fill crop and the new status bar](docs/site/img/hero.png)

Project page: <https://Fabiano-Gelain.github.io/YsRecomp/>

The recompiler and the simulated console (video, sound, CD drive) are a separate project,
[PCERecomp](https://github.com/Fabiano-Gelain/PCERecomp). This repository has the Ys side: the disc map, the code that
reads the game's state, and the PC program itself.

> The game is not included. You need your own copy of *Ys Book I & II* (USA) as a BIN/CUE image.

| Original (the game's frame and panel) | Fill crop with the new status bar |
|---|---|
| ![Original 4:3 picture with the frame](docs/site/img/before.png) | ![The same frame in Fill mode](docs/site/img/hero.png) |
| **Launcher** | **Options menu in the game's font** |
| ![Launcher with the three covers](docs/site/img/launcher.png) | ![Options menu, Audio page](docs/site/img/options.png) |
| **Enemy HP bar and reward popup** | **Smooth motion (top: original rhythm, bottom: smooth; half speed)** |
| ![Enemy bar and +EXP/+GOLD](docs/site/img/battle.png) | ![Smooth motion comparison](docs/site/img/smooth_motion.webp) |

## Features

**Start and menus**
- Launcher with the covers of the three PC Engine Ys games, using the game's 8x8 font and sound effects. Only Book I & II
  can be played.
- Options menu (Esc or the controller's Menu button) that looks like the game's SELECT menu. The game pauses while it is
  open; the music keeps playing.
- No BIOS file needed. The 43 System Card routines the game uses were rewritten in C, and the sound driver's instrument
  tables are the System Card's own.
- Settings (`YsRecomp.ini`) and saves stay in the program's folder.

**Picture**
- Crop border: *Original* keeps the game's frame and status panel. *Full* removes only the
  frame. *Compact*, *Wide* and *Fill* also replace the panel with a smaller status bar (H.P with its maximum, M.P in
  Ys II, NEXT, GOLD). *Fill* covers a 16:9 screen; in it the game's windows (talk, shops, menus) are drawn at 3/4 scale so they fit.
- HUD background: black or one of 14 dark gradients.
- Smooth motion (on by default): the game still runs at 60 steps per second, but the map and characters are drawn at
  in-between positions at your monitor's refresh rate. It also evens out the original scrolling, which moves
  2-2-2-2-0 pixels per frame. It adds about 1/60 s of input lag.
- Smooth fades: blends the 7 brightness steps the game uses when fading.
- CRT filters: Scanlines, Lines+mask, Slot mask, Shadow mask, Glow, Glow+mask, Glow+slot, each in Normal or Bright. The
  mask size follows your screen resolution.
- Sharp or smooth filter, integer scale, TV (8:7), square or stretched pixels. The filters also apply to the status bar
  and the menus.
- Fullscreen or window, resolution, refresh rate, window size, V-Sync on or off (for G-Sync/FreeSync).

**Game extras** (all optional)
- Visible equipment: Adol's map sprite shows the sword, shield and armor you have equipped. In the original he always
  looks the same.
- Enemy HP bars: a small bar over an enemy for 3 seconds after you hit it.
- Reward popups: "+EXP" and "+GOLD" where an enemy dies.
- Instant dialog: the few texts the game types out letter by letter appear at once.
- Skip intro: start at the title menu. You can also skip one scene at a time with Enter/A.
- Pause in background when the window loses focus.

**Sound and controls**
- Separate volumes for CD music, chip music, effects and voices, plus master.
- Chip filter (off by default): removes the hiss the sound chip makes on high notes.
- Keyboard, XInput and other controllers, with remappable buttons and two controller layouts.

## How to play

1. Download **[YsRecomp 1.2](https://github.com/Fabiano-Gelain/YsRecomp/releases/download/v1.2/YsRecomp.zip)** and
   unzip it anywhere. Windows 10 or 11, 64-bit; there is no installer. Older versions are on the
   [Releases](https://github.com/Fabiano-Gelain/YsRecomp/releases) page.
2. Make a BIN/CUE image of **Ys Book I & II (USA)** from your own disc, with the `.cue` and its `.bin` file(s) in one
   folder (the Redump set, for example, is 1 `.cue` + 43 tracks).
3. Run `YsRecomp.exe` and choose that folder when asked. It checks the disc and tells you if a file is missing or if it
   is a different version.
4. In the launcher, press Run (Enter) to start or Select (Space) for the options.

**New in 1.2:** the chip music instruments now match the console. Some songs, like the shop's and the fortune teller's,
were using different instruments ([release notes](https://github.com/Fabiano-Gelain/YsRecomp/releases/tag/v1.2)).

To update, unzip over the old folder; your settings and saves are kept. If you are coming from 1.0, also set
Options > Audio > Chip filter to Off.

| | Keyboard | Controller |
|---|---|---|
| D-pad | Arrow keys | D-pad |
| Button I | X | A |
| Button II | Z | B |
| Select | Space | Y |
| Run | Enter | X |
| Options menu | Esc | Menu |
| Fullscreen | Alt+Enter | |

The zip comes with a [readme](package/README.txt) that explains every option and has some troubleshooting.

## Building from source

The repository does not include the game's C code: it is generated on your machine from your own disc. You also need a
dump of the System Card 2.0 BIOS, which is only used to build and test; the finished program runs without it.

Requirements: Windows 10/11 64-bit, Visual Studio 2022 Build Tools (MSVC), Python 3.14. CMake comes with the Build
Tools and `build.ps1` finds it; SDL3 is downloaded by CMake on the first build.

```powershell
git clone --recursive https://github.com/Fabiano-Gelain/YsRecomp.git
cd YsRecomp
# put your files in roms\ (never committed):
#   roms\Ys Book I & II (USA).cue  (+ its .bin tracks)
#   roms\[BIOS] TurboGrafx CD System Card (USA) (v2.0).pce
.\build.ps1            # build (Release, in build\); the first build generates the game's C (~12 min)
.\build.ps1 -Test      # quick tests (~20 s)
.\build.ps1 -TestAll   # all tests
.\build.ps1 -Package   # player package in dist\YsRecomp\ and dist\YsRecomp.zip
```

PCERecomp is found in `external/PCERecomp` (the submodule) or in a sibling folder `..\PCERecomp`; `-DPCERECOMP_DIR=`
picks another one. Tests, recorded sessions and the other developer options are in
[docs/development.md](docs/development.md).

## How it works

- **Finding the code.** The game loads its code from the CD into RAM in many pieces. Its file
  table and loader are described in a disc map ([games/ys/disc.toml](games/ys/disc.toml)), which tells the recompiler
  where all the code is and where it goes in RAM.
- **Translating it.** Each HuC6280 instruction becomes C that calls the same routine the interpreter uses. Code the
  recompiler missed runs in the interpreter (about 0.001% of the instructions in long sessions).
- **Testing.** The interpreter was compared with the Geargrafx emulator: CPU trace, picture and sound. The recompiled
  code is then run side by side with the interpreter, comparing the CPU after every instruction and memory, picture and
  sound every frame. I recorded my play sessions, including full playthroughs of both games, and they are replayed as
  regression tests.
- **BIOS.** The System Card routines were rewritten in C and compared with the real BIOS on the calls made in those
  sessions. The sound driver's tables (note periods, tempos, envelopes, waveforms) are copied from the System Card,
  because with the approximations used before 1.2 some instruments sounded wrong.
- **PC extras.** These hook the game's code and read its memory (windows, camera, characters, fades, status panel,
  rewards) and draw over the result, without changing the simulated console. Two things do change it: Instant dialog,
  and chip music playing while the options menu is open. Both are noted in the recorded sessions so they replay the same
  way. The few things that are still guessed are listed in [docs/technical_notes.md](docs/technical_notes.md).

The code was written with AI. I set the goals, played and tested the game, recorded the sessions and reported the bugs.

## Documentation

- [docs/development.md](docs/development.md): tests, sessions and developer options
- [docs/technical_notes.md](docs/technical_notes.md): recompiler, CD and PC version internals
- [docs/ys_notes.md](docs/ys_notes.md): how the game works (memory, engine, windows, scrolling, fades, sound, disc)
- [docs/ys_bios.md](docs/ys_bios.md): BIOS routines the game uses
- [docs/devlog.md](docs/devlog.md): what was done and when
- [docs/ROADMAP.md](docs/ROADMAP.md): what is left to do

## Legal

- There is no ROM, disc image, BIOS image or code generated from them in this repository. The releases contain the
  compiled program, which includes the translated game code, but no disc or BIOS image.
- The only BIOS data included are the System Card's sound driver tables (2 KB).
- The menus use the game's letters and sound effects. The program makes those files from your disc, and the release zip
  also ships them ready so the menus work on the first run.
- Use YsRecomp only with a copy of the game you own.
- *Ys* is a trademark of Nihon Falcom Corporation. PC Engine, TurboGrafx-16 and TurboGrafx-CD are trademarks of their
  respective owners. This is an unofficial fan project, not affiliated with or endorsed by them.

## License

YsRecomp is released under the [MIT License](LICENSE). Third-party components (PCERecomp, SDL3, stb_image) and the
images are listed in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
