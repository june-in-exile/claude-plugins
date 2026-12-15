---
name: html
description: Draw how a system works as a polished dark HTML page, with each component's insides drawn (a B+ tree in the index, memory slots in the cache) and one real example walking through them, a glowing lit path, ring gauges and slot grids. Use when the user types /diagram:html, or asks how something works, why one system is faster than another, or for an architecture or scaling picture meant to teach, and names no other style.
---

# HTML style

Follow the steps in [principles.md](../../principles.md); this file is step 6 for the polished style: dark background, monospace headings, glowing lit path, ring gauges, slot grids. It can go anywhere: the conversation's side panel, an article, or a Heptabase card as a screenshot.

## Build

1. Copy [template.html](template.html) next to where the user works, named after the subject (`mysql-vs-memcached.html`). It holds the styles, the ring gauges and the wire drawing; fill in `#stage` and leave the script as it is.
2. Put the thesis in `.callout`. Build the shape:
   - **Step strip**: per row, a `.rowhd` (title, `.steps` count, optional `.time` pill) and a `.row` with `grid-template-columns` sized to the cards. Chain the cards with `data-links`.
   - **Tier map**: a `.row` of `.tier` frames (`h3` with the instance count in a `span`, then `.sub`), instance `.card`s inside. Add faint links between tiers and one lit chain for the specimen's route.
   - **Timeline**: position by time, not by grid. Start from [timeline-example.html](timeline-example.html) (two writers racing on a cache, then the delete-instead-of-update fix; its `draw()` takes the lane positions, so add or remove lanes freely): each panel is a fixed-height box with absolutely positioned lane cards, chips whose `left` is the moment they happen, and stores on the right; its own script draws the curved wires from a writing chip to its store.
3. Draw the insides with the template's parts: `.tok` for parsed tokens, inline `<svg>` for a tree or a disk, `.slots` with one `.on` slot (and `.used` for fill level), `.lock` for a locked row, `.chip` for software, `.ring` for load, `.cost` for a latency note. Give each lit card the matching `.lit-*` class.
4. Colors carry meaning, one per tier or per system: blue for the edge or the first system, violet for compute or the fast path, teal for data and results, amber for cost and the thesis's numbers, red for contention. Keep the rest gray.

## Check

Open the file in the browser pane at about 1320 px wide, screenshot it, and run principles step 7. The preview may have no network, so missing icons or fonts there are not a fault in the file. Then send it with `SendUserFile` and `display: "render"`.

## Into Heptabase

Export a PNG with headless Chrome at twice the pixel density:

```bash
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars \
  --force-device-scale-factor=2 --window-size=<page width + 72>,<height> --virtual-time-budget=4000 \
  --screenshot="$PWD/<name>.png" "file://$PWD/<name>.html"
```

The window height is the image height: too short cuts off the footnote, too tall leaves a dark band at the bottom. Render once with a generous height, look at the PNG, then render again at the height where the footnote is the last thing in the image. Upload the PNG and put it in the card under its opening line. Keep the HTML file: changes are made there and exported again.
