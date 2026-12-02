"""The Smooth filter also with smooth motion (GitHub issue #2).

With smooth motion the image is assembled 4 times larger (each game pixel a 4x4 block, moved by fractions of a pixel).
The linear filter alone only blurred the block edges, so Smooth looked as sharp as Sharp. Now the 4x image is blurred
by one game pixel first (present.c, soften), which gives the bilinear filter of the game-size image.

Runs the session three times per crop mode (off and fill), saving the same frame: Smooth without smooth motion, Smooth
with it, Sharp with it. Measures the sharpness (mean difference between neighboring screen pixels) of the game area:
Smooth with smooth motion must be close to Smooth without it (within 15%; before the fix, fill: 1.17 against 0.98,
almost Sharp's 1.25), and softer than Sharp.

Usage: run_smooth_filter_test.py YsRecomp.exe FRAME WORK_FOLDER -- <game arguments: cue, --input, --save ...>
"""
import os
import shutil
import subprocess
import sys

from PIL import Image


def sharpness(path):
    """Mean absolute difference between horizontal and vertical neighbors, over the middle of the image."""
    im = Image.open(path).convert("L")
    w, h = im.size
    box = (w // 8, h // 8, w * 7 // 8, h * 7 // 8)  # away from the borders and the HUD band
    im = im.crop(box)
    px = im.load()
    w, h = im.size
    total = n = 0
    for y in range(0, h - 1, 2):
        for x in range(0, w - 1, 2):
            v = px[x, y]
            total += abs(v - px[x + 1, y]) + abs(v - px[x, y + 1])
            n += 2
    return total / n


def run(exe, game_args, frame, out, crop, filt, smooth):
    shutil.rmtree(out, ignore_errors=True)
    os.makedirs(out)
    ini = os.path.join(out, "filter.ini")
    with open(ini, "w", encoding="utf-8") as f:
        f.write(f"fullscreen=0\ncrop={crop}\nfilter={filt}\nsmooth_motion={smooth}\ncrt=off\ninteger_scale=0\n")
    game = list(game_args)
    if "--save" in game:  # the game may write to the save: each run with a copy
        i = game.index("--save") + 1
        shutil.copy(game[i], os.path.join(out, "save.brm"))
        game[i] = os.path.join(out, "save.brm")
    # 8 frames: with --turbo the window does not show every frame; the first one saved is measured
    args = [exe, *game, "--config", ini, "--turbo", "--frames", str(frame + 10), "--window-size", "1280", "960",
            "--screen-dump", str(frame), "8", out]
    r = subprocess.run(args, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=900)
    shots = sorted(n for n in os.listdir(out) if n.endswith(".bmp") and n.startswith("q"))
    if r.returncode != 0 or not shots:
        print(r.stdout[-2000:])
        print(f"FAILED ({crop} {filt} motion={smooth}): code {r.returncode}, {len(shots)} images")
        return None
    return sharpness(os.path.join(out, shots[0]))


def main():
    sep = sys.argv.index("--")
    exe, frame, work = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    game_args = sys.argv[sep + 1:]
    ok = True
    for crop in ("off", "fill"):
        s0 = run(exe, game_args, frame, os.path.join(work, crop, "smooth0"), crop, "smooth", 0)
        s1 = run(exe, game_args, frame, os.path.join(work, crop, "smooth1"), crop, "smooth", 1)
        sh = run(exe, game_args, frame, os.path.join(work, crop, "sharp1"), crop, "sharp", 1)
        if None in (s0, s1, sh):
            ok = False
            continue
        print(f"{crop}: sharpness Smooth {s0:.2f}, Smooth with smooth motion {s1:.2f}, Sharp with smooth motion {sh:.2f}")
        if abs(s1 - s0) > 0.15 * s0:
            print(f"FAILED ({crop}): Smooth with smooth motion is not like Smooth without it")
            ok = False
        if s1 > 0.95 * sh:  # (Smooth itself is ~85% of Sharp at 1280x960 without crop: Sharp also ends linear)
            print(f"FAILED ({crop}): Smooth with smooth motion is as sharp as Sharp")
            ok = False
    print("smooth_filter: OK" if ok else "smooth_filter: FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
