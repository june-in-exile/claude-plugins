---
name: standard
description: Make a lively, interactive slide deck as one offline HTML file, a WebGL stage where a single set of 3D objects acts out the whole story and the viewer clicks, drags and slides to find the answer. Use when the user types /slides:standard, asks for interactive, animated, 3D or WebGL slides, or wants an article, paper or topic turned into a presentation people will want to open. For a deck where every scene is its own picture, use slides:creative; for a single still picture use the diagram plugin; for an editable PowerPoint file use a pptx skill.
---

# Standard slides

A deck is a **stage play**: one cast of objects, on stage from the first scene to the last, acting out one idea. Pages of text with decoration behind them are the thing this skill replaces. Write the deck in the user's language.

## Steps

### 1. Gather the facts

Read the source in full. List each claim and number you may use, with where it came from and its conditions (which model, which machine, what was excluded). Mark which ones the source states and which you calculated.

Done when every number you plan to show is on the list.

### 2. Find the premise

Write three premises, each from a different world, then pick one. A premise is:

- **Question**: what a stranger would want answered, in plain words. "The AI company says it didn't swap the model. How would you know?" beats "Verifiable inference: an overview".
- **Cast**: the one kind of object everything is made of, and what one of them stands for. "One block is one step of the calculation."
- **World**: the ground color, the material and the light, taken from the subject. A deck on tea, a deck on tides and a deck on cryptography should be impossible to confuse with each other, or with the template's yellow.

Pick the premise whose cast can act out the *hardest* idea in the source. A premise that only suits the title scene fails here. Tell the user the pick in a line and keep going, unless they asked to choose.

Done when you can say, for the hardest idea, what the objects physically do.

### 3. Storyboard

Plan 6 to 9 scenes as a table with three columns: the **one claim** (this becomes the title), **what the objects do**, and **what the viewer does**. Use the moves below. Then check the table:

- The first scene asks the question; the second gives the viewer something to touch.
- At least half the scenes have an interaction, and each one changes what the viewer believes: it reveals, tests or breaks something.
- Neighboring scenes differ in silhouette and camera angle: a tower, then a field, then a wall.
- The last scene answers the opening question, states the limits and links the source.

### 4. Build

Copy [template.html](template.html) to where the user works, named after the subject. It is a complete small deck: run it once to see the parts, then replace everything between `DECK` and `ENGINE`, the `:root` colors, the `<title>` and the interface words. The engine handles morphs, shadows, camera, picking, labels, keyboard, phones, reduced motion and a text-only fallback. It has no dependencies, so the file works offline.

If the premise needs something the engine can't show (water, cloth, a landscape, several shapes at once), change the engine or write another one; keep the premise. Whatever you use must be inlined in the file.

### 5. Check

1. Run `shoot.sh <deck.html> <scene count> <scratch dir>` ([shoot.sh](shoot.sh)) and look at `sheet.png`, then again with `500 900` for a phone. It prints console errors.
2. Open the deck in a browser and use **every** control and one real scene change. The screenshots are taken with `?still`, which skips all motion, so they prove nothing about the animation.
3. Measure the frame time of the heaviest scene, at the largest state its controls allow. Time the drawing itself with the GPU's work included, in a normal browser window: an embedded preview pane can throttle the page, so its frame rate says little about the deck. Aim for under 16 ms; over that, make the drawing cheaper before cutting what the scene shows.
4. Go through the list:
   - Covering the text, each scene still shows its claim.
   - Text and labels never overlap each other or the objects, at both sizes.
   - Titles break between phrases (put a `<br>` in long Chinese titles).
   - Every number matches the list from step 1, and a counter in the scene agrees with the math behind it.
   - Counts, positions or values that are only illustrative are marked so, in the small print of that scene.

Fix and repeat until every item holds.

### 6. Deliver

Send the file (`SendUserFile` with `display: "render"` where available). Reply with the premise in one line, how to move through the deck, and what you did not test.

## Moves

Ways to make a claim physical. Each example is from a deck on checking an AI company's calculations.

- **Build the number.** Let one object stand for the small quantity and stack the large one beside it. Answering took 3.4 seconds, one block; proving it took a tower of 1,080.
- **Turn the rule into physics.** At 256 this number format moves in steps of 2, so a lone 1 dropped on the wall of 256 falls off, while two joined together stick.
- **Let them fail first.** Hide one fake among 16,384 blocks and let the viewer click around for it. Then the explanation answers a problem they have felt.
- **Run the odds.** A button that draws a sample once, and one that draws 500 times and shows the measured rate beside the theoretical one.
- **Send the cause along a path.** Click one leaf and watch the change climb to the root, where the fingerprint turns into another.
- **X-ray.** Shrink everything except the thing that matters.
- **Hand over the dial.** One slider, one large number that answers it, and the scene moving with both.

## Stage craft

- One accent color for what matters and one for trouble, the same meaning in every scene. Everything else stays one plain material.
- Text per scene: a title that states the claim, up to about 60 words, one line of small print. Say the rest with the objects.
- Keep object order meaningful across scenes: the engine moves object `i` to its next place, so the viewer can follow it.
- Use `lift` and `spread` for scene changes and short, plain moves (under 0.7 s) for responses to a click.
- Break a multi-step action into `later()` steps with about a second between them, and change the caption at each step.
- `cam` is `[x, y, z, radius, yaw, pitch]`: the engine fits that radius beside the text. Objects need to fit inside it, labels included. A flat field wants a pitch near 0.8, a tower near 0.1.
