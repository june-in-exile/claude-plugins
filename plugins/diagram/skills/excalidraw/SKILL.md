---
name: excalidraw
description: Draw how a system works as a hand-drawn Excalidraw scene the user can keep editing, with each component's insides drawn (a B+ tree in the index, memory slots in the cache) and one real example walking through them. Use when the user types /diagram:excalidraw or asks for an Excalidraw or hand-drawn diagram.
---

# Excalidraw style

Follow the steps in [principles.md](../../principles.md); this file is step 6 for the hand-drawn style. The user opens the result at excalidraw.com and keeps editing it; it gives up the glow and the dark background, not the insides.

## Build

1. Write a `.excalidraw` file: Excalidraw's JSON scene (`type: "excalidraw"`, `version: 2`, an `elements` array, `appState` with a white `viewBackgroundColor`). Name it after the subject.
2. Draw the principles with Excalidraw elements:
   - Cards and tiers are `rectangle`s; tiers use `strokeStyle: "dashed"`.
   - Insides are small shapes inside the card: rectangles for slots and tree nodes, `line`s for tree edges, an `ellipse` for a disk, `text` for tokens and the specimen.
   - Wires are `arrow`s bound to their cards (`startBinding` / `endBinding`), so they follow when the user drags a card.
   - The lit path and the lit slot get a stroke color and a light fill of the same hue; everything else stays black and white.
   - The thesis is a large `text` at the top.
   - A timeline's lanes are dashed horizontal `line`s with the actor's label card at the left; each action chip's x is the moment it happens, and a "time →" `arrow` runs along the bottom.
3. Keep every element's id unique and every bound arrow listed in its card's `boundElements`, or the arrows detach when edited.

## Check

Render a PNG preview from the same elements and run principles step 7 on it.

## Into Heptabase

Add the PNG to the card. Keep the `.excalidraw` file beside it and tell the user where it is: they open that file at excalidraw.com to edit, then export a new PNG.
