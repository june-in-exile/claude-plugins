---
name: creative
description: Make a free-form, cinematic slide deck as one offline HTML file, where every scene is its own full-window picture in whatever medium says that point best (3D, 2D, type, a fake document) and one argument ties them together. Use when the user types /slides:creative, or asks for a creative, cinematic, surprising or talk-style deck whose slides each look different. For a deck where one set of 3D objects acts out one idea, use slides:standard; for an editable PowerPoint file, use a pptx skill.
---

# Creative slides

A deck is a **film with a narrator**: one argument, told in shots. The narrator's sentences are on the screen and carry the argument; the pictures make each sentence felt. Write the deck in the user's language.

**Clear comes first.** Someone who has never met the subject, opening the file alone with no speaker, follows it from the first scene to the last. Creativity serves that: when a striking picture and an understandable one compete, the understandable one wins. Count, length, layout and medium are open.

## Steps

### 1. Gather the facts

Read the source in full. List every claim and number you may use, with its origin and its conditions, and mark the ones you calculated yourself.

Done when every number you plan to show is on the list.

### 2. Write the argument

Write the narration: one or two plain sentences per beat, for a smart reader from another field. These sentences go on screen (`says`), so the deck works without a speaker.

- **Chain it.** Each scene answers the question the one before it left open, and leaves the next one. Between any two scenes you can say "so", "but" or "then how".
- **Close the gaps.** Ask of every step "why does that follow?" and write the missing scene. The step that feels too obvious to say is the one the reader lacks.
- **Explain before using.** Every term, number and object is introduced in plain words when it first appears. Name the problem before showing a detail that solves it.
- **Earn each detail.** A technical detail stays only if the narration says what would go wrong without it.

Done when the narration alone, read top to bottom, makes the whole case to that reader. Fix it here: no picture repairs a broken argument.

### 3. Find each picture

First choose the **running example**: one concrete thing the whole deck is about (this one answer, this one parcel, this one patient), which changes state from scene to scene. The scenes may differ in light, scale, medium and camera, and the reader still knows what they are looking at.

Then, for each scene, sketch three pictures and keep one. It passes when:

- **Map**: every object stands for something in the argument, and the scene says what, in the narration or in a label on the object. An object that stands for nothing goes.
- **Mechanism**: what moves is the reason the sentence is true. Dice for "random" only illustrate a word; showing a cheat fix exactly the cells that were announced in advance shows why the draw must come second.
- **Change**: name the first frame, the last frame and what turns one into the other.

Show the thing itself when it can be shown, and use a metaphor when it cannot. A new metaphor costs the reader a fresh explanation, so spend it only on the hardest idea.

Lay it out as a storyboard table: narration, picture, what each object stands for, medium, link from the scene before. Neighbors should contrast in scale, light or tempo. Tell the user the argument and the pictures in a few lines and keep going, unless they asked to choose.

Done when every picture passes all three tests and every link is filled in.

### 4. Build

Copy [shell.html](shell.html) to where the user works, named after the subject. It gives you on-screen narration, beats, transitions, overview, speaker notes, keyboard, touch and still frames; the comment at `SCENES` is the contract. It has no look of its own: its two scenes are placeholders to delete.

Build the hardest scene first and look at it before starting the others. If it falls short of what you pictured, change the picture now.

- Pick the medium per scene: CSS, SVG, canvas, raw WebGL, or a library such as three.js. Inline whatever you use, fonts and license notices included, so the file works offline.
- Browsers drop the oldest WebGL context after about 16, so 3D scenes share one renderer through `deck.shared`.
- Draw from `s.p`, `s.enter` and `s.t` alone. Then every beat can be jumped to, replayed and captured as a still. What the viewer changes with a control is the one other input: keep it in the scene and reset it in `start()`.
- Size type and objects from the window, so they grow on a projector as well as shrink on a phone.
- Draw soft full-window texture (water, fog, glow) on its own small canvas and let CSS stretch it. Repainting it at full resolution every frame is what makes a 2D scene slow.
- Give a 3D scene the things that make it a place: one clear light, shadows, air between near and far, and a familiar object for scale.

Done when every scene plays from its first beat to its last.

### 5. Check

1. Run `../standard/shoot.sh <deck.html> <total beats> <scratch dir>` ([shoot.sh](../standard/shoot.sh)); `deck.total` in the console gives the count. Look at `sheet.png`, then again with `500 900` for a phone and `2560 1440` for a projector. It prints console errors.
2. Play the whole deck in a browser, forward, backward and by jumping from the overview, and use every control. The sheet shows finished beats only, so also take a screenshot halfway through each beat that moves something: that is where objects pass through each other.
3. Measure the frame time of the heaviest scene, GPU work included, in a normal browser window at the largest size you have. Aim for under 16 ms, and make the drawing cheaper before cutting what the scene shows.
4. **Read it cold.** Look at the sheet as someone who knows nothing of the subject, without the notes. For each frame, write what it says, what each object stands for, and why it comes after the one before. Where subagents are allowed, give one only the sheet and ask it the same. Every wrong or missing answer is a defect: repair the argument first, then the picture.
5. Go through the list:
   - Text is readable against every frame it appears over, and overlaps nothing, at all three sizes.
   - Every number matches the list from step 1, and sizes drawn to scale are computed from it. A counter on screen counts what is drawn, in mid-motion too.
   - Anything illustrative or speculative says so on screen.

Fix and repeat until every item holds.

### 6. Deliver

Send the file (`SendUserFile` with `display: "render"` where available). Reply with the argument in one line, the keys, and what you did not test.

## Moves

Starting points from decks that worked. Invent past them.

- **Measure it against life.** Dominoes that each grow by the same ratio start beside a chair, pass a person and a house, and by the thirtieth stand over a city.
- **Follow the consequence outward.** An arrow released one degree off misses by centimeters across a room. The camera keeps going, to the Moon and then a star, and the gap grows with it.
- **Bend a familiar object.** A wall calendar whose days swell with how much happens in them.
- **Play the medium.** Open on a plain corporate slide, with its selection box still showing, and let it break. End on the same slide, changed.
- **Split the frame.** Two worlds with the same machinery and one difference between them.
- **Hand it over.** Let the viewer drag, guess or break something, when doing it convinces more than watching.

## Direction

- Words on screen: the narration, in one place and one style throughout, plus labels on objects. Notes hold only extras.
- Beats: one press, one change. Let a scene hold still after it lands.
- Transitions carry meaning. Cut for a contrast, move through for a consequence, and overlap when one picture becomes the next.
- A color means one thing in the whole deck.
- When a scene holds more than one group of things, each group carries a heading that says what it is ("Done so far", "Still open"). Side by side without headings, the reader looks for a link that isn't there.
- Filler that only makes an example look real (the text of a sample chat, a name on a form) stays short, plainly unrelated to the subject, and leaves the screen once it has done its job.
- The ending returns to the opening question and answers it with things the reader has already met. Anything new there needs its own scene earlier.
