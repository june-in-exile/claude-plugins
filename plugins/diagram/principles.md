# Explain-diagram principles

Shared by every style in this plugin (`/diagram:html`, `/diagram:excalidraw`, `/diagram:animation`). The style's own SKILL.md says how to render; this file says what to draw.

A component drawn as a labeled box leaves the reader to imagine the concept from its name. Draw its **insides** instead, so the reader sees the mechanism: the index is a B+ tree with the path to the row lit up, the cache is a grid of memory slots with one slot lit, the database holds rows with one locked.

Write every label in the user's language.

**Show, don't write.** The drawing carries the point; text stays a small share of the picture. Labels, a short callout, and a necessary note or an unobtrusive one-line footnote are fine. Explanations, reasons and trade-offs that would take a box of sentences go in the card or the reply instead. When a point seems to need a sentence, draw it first (a dimmed card for what cannot run, a pin for where it runs, a chart for how it changes).

## Steps

1. **Thesis.** Write the one sentence the diagram proves, short enough for a heading: "MySQL takes 4 steps, memcached takes 1", "Scale the cache like the web tier: add one more". Every element that follows either supports the thesis or is cut. Done when the sentence names a contrast or a change the reader can see.

2. **Specimen.** Pick one real piece of data that walks through every component: the query `SELECT name FROM users WHERE id = 4`, the key `user:4:name`, the value `Alice`. Every card shows what happens to that same specimen, so the reader follows one thing through the system instead of reading descriptions. Done when each component has a concrete state for the specimen.

3. **Shape.** Choose by the question:
   - **Step strip** for "how does X work" and "X vs Y": one row per system, one card per step, the step count in the row's heading ("4 steps"). Stack the rows so their lengths compare at a glance.
   - **Tier map** for architecture and scaling: tiers left to right as dashed frames, each with a name, a subtitle (what it is · which tech), and an instance count (×4). Instance cards sit inside; thin wires run between tiers.
   - **Timeline** when the point depends on ordering or concurrency (races, cache consistency, retries, timeouts): one horizontal dashed lane per request or actor, with its label card at the left; each action is a small chip on its lane, placed at the x of the moment it happens, so interleaving between lanes is visible; a "time →" axis along the bottom; the final-state stores (a DB card, a cache card showing the actual value) on the right, with curved wires from the action that wrote each value to the store it lands in. Stack a second panel with the fix under the broken one.

4. **Insides.** Draw each component's internal structure, using the specimen. A card that shows only a name and an icon is not done.

   | Component | Draw |
   | --- | --- |
   | Parser | The statement split into token chips |
   | Index | A small B+ tree, the path to the specimen lit |
   | Cache / memory | A grid of slots, the specimen's slot lit; fill level as how many slots are used |
   | Database / table | Rows, the specimen's row shown; a lock on it when contention matters |
   | Disk | A platter and head, with the latency (≈ a few ms) |
   | Queue / log | A stack of messages, the newest highlighted |
   | Server / instance | Chips for the software it runs (Apache, PHP), a ring gauge for load |
   | Function / worker | A dot grid for concurrent executions, a status dot |
   | A quantity over time (expiries, load, traffic) | A small chart on a time axis: bars for how many events land at each moment, a line for load, a dashed line for the limit |

   For a component not in the table, ask what its internal structure is and draw a simplified version of that.

5. **Contrast.** Make the thesis visible without reading:
   - Light one path (the specimen's route) in color; keep the other wires faint.
   - Draw the new or changed piece dashed, with a short tag ("new · empty").
   - Put a cost annotation where the cost lives ("≈ a few ms" on the disk card).
   - On a timeline, glow the culprit action and the wrong final state (amber), put a short callout chip beside the culprit that states the race ("sent first, written last"), and badge the stale store with ≠. In the fix panel, dash the wire of a write that no longer matters, color the fixing action teal, and bracket the wait it needs.
   - Mark invented numbers (gauges, counts, timings) as illustrative in a footnote.

6. **Render** in the style's own way (its SKILL.md).

7. **Check.** Screenshot the result and confirm, item by item: the thesis is in the heading, every card shows insides, the specimen is the same in every card, exactly one path (or, on a timeline, the culprit and its wrong result) is lit, nothing overlaps or clips, illustrative numbers are marked, and text takes only a small share of the picture. Fix and re-screenshot until every item holds, then send it.
