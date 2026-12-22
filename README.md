# Ys Book I & II - PC Port

YsRecomp is a Windows port of *Ys Book I & II* for the TurboGrafx-CD (1989), made by static recompilation. The game's
HuC6280 code was translated to C and compiled into a regular PC program, with the console's video, sound and CD drive
simulated around it. The game is loaded from a BIN/CUE image of your own disc, and no System Card BIOS file is needed.

There are also some optional extras on top of the original game, like a border crop for 16:9, smoother scrolling on high
refresh rate monitors, CRT filters and an options menu.

![Ys II on a 16:9 screen with the Fill crop and the new status bar](docs/site/img/hero.png)

Website: <https://Fabiano-Gelain.github.io/YsRecomp/>

> The game is not included. You need your own copy of *Ys Book I & II* (USA) as a BIN/CUE image.

| Original picture | The same frame with the Fill crop and the new status bar |
|---|---|
| ![Original 4:3 picture with the frame](docs/site/img/before.png) | ![The same frame in Fill mode](docs/site/img/hero.png) |
| **Launcher** | **Options menu** |
| ![Launcher with the three covers](docs/site/img/launcher.png) | ![Options menu, Audio page](docs/site/img/options.png) |
| **Enemy HP bar and reward popup** | **Smooth motion at half speed (top: original, bottom: smooth)** |
| ![Enemy bar and +EXP/+GOLD](docs/site/img/battle.png) | ![Smooth motion comparison](docs/site/img/smooth_motion.webp) |

## Download

The current version is 1.2:
[YsRecomp.zip](https://github.com/Fabiano-Gelain/YsRecomp/releases/download/v1.2/YsRecomp.zip). It runs on Windows 10 or
11, 64-bit. There is no installer, just unzip it anywhere. Older versions are on the
[Releases](https://github.com/Fabiano-Gelain/YsRecomp/releases) page.

You need a BIN/CUE image of **Ys Book I & II (USA)**, with the `.cue` and all of its `.bin` files in the same folder
(the Redump set is one `.cue` and 43 tracks). Run `YsRecomp.exe` and select that folder when it asks. The disc is
checked first, and you get a message if a track is missing or if it's a different version of the game.

The launcher opens after that. Run (Enter) starts the game and Select (Space) opens the options menu, which is also on
Esc during the game.

**New in 1.2:** the chip music instruments now match the console. A few songs, like the shop and the fortune teller
music, were playing with the wrong instruments (see the [release
notes](https://github.com/Fabiano-Gelain/YsRecomp/releases/tag/v1.2)).

To update, unzip the new version over the old folder. Settings and saves are kept. If you're coming from 1.0, also set
Options > Audio > Chip filter back to Off.

| | Keyboard | Controller |
|---|---|---|
| D-pad | Arrow keys | D-pad |
| Button I | X | A |
| Button II | Z | B |
| Select | Space | Y |
| Run | Enter | X |
| Options menu | Esc | Menu |
| Fullscreen | Alt+Enter | |

Keys and buttons can be changed in Options > Controls. The zip includes a [readme](package/README.txt) that goes through
every option, with some troubleshooting at the end.

## Features

The game itself runs the same as on the console. The extras below only change what is drawn on top of it, except for
Instant dialog. Everything can be turned off in the options menu.

### Picture

On the console, the map is inside a decorated frame, with the status panel below it. The Crop setting has five modes:

- **Original** keeps the frame and the panel.
- **Full** removes the frame and keeps the game's panel.
- **Compact** shows the whole map with a smaller status bar instead of the panel (H.P and its maximum, M.P in Ys II,
  NEXT and GOLD).
- **Wide** crops half as much as Fill.
- **Fill** crops the map to fill a 16:9 screen. Talk, shop and menu windows are drawn at 3/4 size here so they still
  fit.

The empty area around the status bar can be black or one of 14 dark gradients. In Fill mode, portrait scenes are still
shown whole, with the status bar below them.

Ys runs at 60 frames per second, but the camera scrolls 2, 2, 2, 2 and then 0 pixels per frame, so walking has a slight
stutter. With Smooth motion on (the default), the camera and character positions are read from the game's memory, and
the frames in between are drawn on the GPU at your monitor's refresh rate (120, 144, 180 Hz or more). The game logic
still runs at 60 steps per second. It adds about 1/60 s of input lag. Turning the option off gives the original 60 fps
picture.

Smooth fades blends the 7 brightness levels the game steps through when fading, instead of jumping from one to the next.

There are seven CRT filters (Scanlines, Lines+mask, Slot mask, Shadow mask, Glow, Glow+mask, Glow+slot), each with a
Normal and a Bright version. The mask is sized to your screen resolution. You can also pick sharp or smooth scaling,
integer scale, and TV (8:7), square or stretched pixels. The status bar and the menus get the same filters as the game.

Display options: fullscreen or window, resolution, refresh rate, window size, and V-Sync on or off (off is for
G-Sync/FreeSync).

### Game

- Visible equipment. Adol's sprite on the map shows the sword, shield and armor he has equipped, also in his reflection
  on the ice floor in Darm Tower. In the original game the sprite never changes.
- Enemy HP bars, shown over an enemy for 3 seconds after you hit it.
- "+EXP" and "+GOLD" popups where an enemy dies. The values come from the game's own reward routine.
- Instant dialog. The few texts that the game types out letter by letter appear all at once.
- Skip intro, to go straight to the title menu. Intro scenes can also be skipped one by one with Enter/A.
- Pause in background, when the window loses focus.

### Sound and controls

The chip music uses the System Card's own instrument tables, so it sounds like the console (checked against the real
BIOS and Mednafen). CD music, chip music, sound effects and voices have their own volume, plus a master volume. The chip
filter (off by default) removes the hiss that the sound chip makes on high notes.

Keyboard, XInput and other controllers work, with remappable buttons and two controller layouts.

### Launcher and options menu

The launcher shows the covers of the three PC Engine Ys games, but only Book I & II can be played. It uses the game's
8x8 font and sound effects, which are read from your disc. The options menu (Esc, or Menu on a controller) looks like
the game's own SELECT menu. The game is paused while it's open, but the music keeps playing.

Settings are saved in `YsRecomp.ini` and saves go in `saves\`, both in the program's folder (nothing goes to AppData).

## How it works

The game's HuC6280 machine code is translated to C ahead of time and compiled into the program. Around it runs a
simulated PC Engine (video, sound and CD drive) from [PCERecomp](https://github.com/Fabiano-Gelain/PCERecomp), a
separate project that also has the recompiler. This repository has the Ys-specific parts: the disc map, the code that
reads the game's state, and the PC program.

The game doesn't keep all of its code in one place. It loads code from the CD into RAM in many small pieces as you play.
The disc map ([games/ys/disc.toml](games/ys/disc.toml)) describes the game's file table and loader, so the recompiler
can find all of that code and knows where each piece goes in RAM.

Each HuC6280 instruction is turned into C that calls the same routine the interpreter uses for it. If the game runs code
that the recompiler didn't find, the interpreter runs it instead. In long sessions this is about 0.001% of the
instructions.

For testing, the interpreter was first compared against the Geargrafx emulator (CPU trace, picture and sound). Then the
recompiled code was run in lockstep with the interpreter, comparing the CPU state after every instruction and the
memory, picture and sound after every frame. Both games were played start to finish without a BIOS file, and those
recorded sessions are replayed as regression tests.

The 43 System Card routines that the game calls were rewritten in C and compared with the real BIOS on the calls made in
those sessions. The sound driver's tables (note periods, tempos, envelopes and waveforms) are copied from the System
Card. Before 1.2 they were approximated, and some instruments sounded wrong.

The PC extras hook into the game's code and read its memory (windows, camera, characters, fades, status panel, rewards),
then draw over the picture. They don't change the simulated console, with two exceptions: Instant dialog, and the chip
music that keeps playing while the options menu is open. Both are written into the recorded sessions so they replay the
same way. The few things that are still guessed instead of read from the game are listed in
[docs/technical_notes.md](docs/technical_notes.md).

## Building from source

The game's C code is not in the repository. It is generated on your machine from your own disc. Building and testing
also need a dump of the System Card 2.0 BIOS, but the finished program doesn't use it.

Requirements: Windows 10/11 64-bit, Visual Studio 2022 Build Tools (MSVC) and Python 3.14. CMake comes with the Build
Tools and `build.ps1` finds it. SDL3 is downloaded by CMake on the first build.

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

PCERecomp is taken from `external/PCERecomp` (the submodule) or from a `..\PCERecomp` folder next to this one. Use
`-DPCERECOMP_DIR=` to point somewhere else. Tests, recorded sessions and the other developer options are covered in
[docs/development.md](docs/development.md).

## Documentation

- [docs/development.md](docs/development.md): tests, sessions and developer options
- [docs/technical_notes.md](docs/technical_notes.md): recompiler, CD and PC version internals
- [docs/ys_notes.md](docs/ys_notes.md): how the game works (memory, engine, windows, scrolling, fades, sound, disc)
- [docs/ys_bios.md](docs/ys_bios.md): the BIOS routines the game uses
- [docs/devlog.md](docs/devlog.md): development log
- [docs/ROADMAP.md](docs/ROADMAP.md): what's left to do

## Legal

- This repository has no ROM, disc image, BIOS image or code generated from them. The release zip has the compiled
  program, which includes the translated game code, but no disc or BIOS image.
- The only BIOS data included are the System Card's sound driver tables (2 KB).
- The menus use the game's font and sound effects. The program extracts them from your disc, and the release zip also
  includes them so the menus work on the first run.
- Only use YsRecomp with a copy of the game that you own.
- *Ys* is a trademark of Nihon Falcom Corporation. PC Engine, TurboGrafx-16 and TurboGrafx-CD are trademarks of their
  respective owners. This is an unofficial fan project and is not affiliated with or endorsed by them.
- The screenshots show YsRecomp running the game. The launcher's cover images are the author's artwork based on the
  official covers.

## License

YsRecomp is released under the [MIT License](LICENSE). Third-party components (PCERecomp, SDL3, stb_image) and the
images are listed in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
