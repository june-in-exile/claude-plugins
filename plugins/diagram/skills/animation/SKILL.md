---
name: animation
description: Draw how a system works as a short animated MP4 in which one real example moves continuously through the parts, splitting, merging and changing value on screen, with each component's insides drawn. Use when the user types /diagram:animation, or asks for an animation or animated video explaining how something works.
---

# Animation style

Follow the steps in [principles.md](../../principles.md); this file is step 6 for the animated style. A slide change is not an animation: if the video only cuts or fades between still pictures, it has failed.

## Storyboard

Write it before any code, one line per beat: what is on screen, what moves, and the one caption.

- **One specimen, start to end.** The values that appear in the first beat are the same objects that travel, split, combine and become the result. Do not erase them and draw new ones.
- **Every beat is a transformation.** A long operation splits into groups with a growing gap, a component pops into place, the groups fly into it, two values slide together and become their sum, a number flips when it is rounded.
- **One idea per beat**, with one caption at the top that says what is happening. Number the captions.
- **Say what each part is** when it first appears (software or hardware, where it lives).
- **Show each change of value where it happens** (`1001 → 1000`), never only the result.
- **End on the contrast** of principles step 5, side by side and large.
- Mark invented numbers as illustrative in a footnote that stays on screen.

## Pace

About 4 to 8 seconds per beat, 30 to 60 seconds in all. Hold still for at least a second after something important changes. Ease every movement.

## Build

Python with `cairocffi`, frames piped to `ffmpeg`, 1280×720 at 30 fps, no sound. [example.py](example.py) is a finished one (a GEMM dot product split by a kernel across tensor cores): reuse its easing, box, token and encoder helpers, and write new beats for the new subject. Its labels are in English; for another language, write the labels in it and pick a font that has its glyphs (for Chinese, a Noto Sans CJK face).

## Check

Before the full render, draw single frames at the busiest moments and halfway through the biggest movements (`python3 example.py 4 12.4 37` writes PNGs) and look for overlaps, hidden values and clipped text. Fix, then render once and send the MP4.
