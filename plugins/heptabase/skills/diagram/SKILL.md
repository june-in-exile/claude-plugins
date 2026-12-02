---
name: diagram
description: Use when the user asks to draw an architecture or overview diagram on a Heptabase whiteboard out of shapes that link to existing cards, sections, and sub-whiteboards, such as a map of systems across whiteboards or an entry diagram at the top of a topic whiteboard.
---

# Overview Diagram on a Heptabase Whiteboard

## Overview

An overview diagram is a small flow of whiteboard shapes (text elements), one per component, joined by labeled arrows. It does not explain anything on its own: each shape names its component in a line or two and mentions the cards, sections, or sub-whiteboards that do the explaining. It sits at the entry of a whiteboard, so the reader sees how the parts fit together before reading any card.

How it differs from the `whiteboards` skill: `whiteboards` writes new explanation cards and lays them out. This skill draws a navigation diagram over notes that already exist. Use it when the content is already there and only the whole picture is missing.

## One altitude per diagram

- A diagram shows one level. A map across whiteboards shows systems; a topic whiteboard shows that one system's internals.
- Every shape is the same kind of thing as its neighbours. A part that lives inside another shape (a database's write-ahead log) gets no shape of its own on a systems map.
- Exception: an internal detail that is the interface between two systems goes on the connection label, not in a shape. For example, the edge from a database to a change-data-capture service is labeled "reads the WAL".
- Each level gets its own diagram. The map shows systems and links each one to its sub-whiteboard; the sub-whiteboard carries its own diagram of the internals. Never draw the same detail at two levels.

## Before planning

1. Read the manual pages `concepts`, `whiteboard_layout`, and `hepta_markdown`, and call `read_space_instructions`.
2. Call `read_whiteboard` (structure mode) on the target whiteboard and on each of its sub-whiteboards. Collect the title and ID of every card, section, and sub-whiteboard you may mention.
3. Call `read_whiteboard_layout` on the target and find free space at its entry (usually top-left, or beside the existing content). Don't move existing content to make room unless the user agreed. The user may rearrange the board between turns, so read the layout again before every later change.

## Mentions: largest scope first

- Scope order: whiteboard > section > card. When a sub-whiteboard covers a component, mention the whiteboard, not a card on the same topic. Mention a section when one covers it, and a card only when nothing broader does.
- Mention every component that has notes of its own. A shape without a mention is fine only for something with no notes, such as the client that sends requests.

## Shape content

Write in the user's language.

- First line: the component's name in bold, or the mention itself when its title is the name.
- Then one or two short lines saying what it does, in plain words.
- When a line names a mechanism, say what it decides and give a concrete example: "shard: picks the node by key (user 42 → shard C), using @consistent hashing so adding a node moves little data", not "key → node: @consistent hashing". A bare arrow between two abstractions is too vague to read.
- No implementation names (functions, fields, config keys).

## Shape kinds

A shape kind tells the reader what a component is before they read its text, so pick it by what the component is, not by how it looks.

| Component | Shape kind | Examples |
|---|---|---|
| Client or external caller | `roundedRectangle` | an app, a browser, another team's service |
| Service, process, or step that does work | `rectangle` | an API server, a router, a query executor, a worker, a CDN |
| Persistent data store | `cylinder` | a database, an object store, a data warehouse, a replica |
| In-memory structure | `internalStorage` | a buffer pool, a cache, a memtable |
| Queue or event stream | `horizontalCylinder` | a message queue, an event log broker |
| A single log or file | `document` | a write-ahead log, a config file |
| A set of files | `multipleDocuments` | sorted segment files, partitioned data files |
| The internet or an outside party you don't model | `cloud` | "the internet", a third-party API shown as one box |
| Decision in a flow | `diamond` | only in a step-by-step flow; a component that routes requests is a `rectangle` |

- One role, one shape kind, across the whole diagram and across sibling diagrams on related whiteboards. When a board already uses a kind for a role, follow it.
- When nothing in the table fits, use `rectangle`. Don't use a shape for decoration.
- Pick the kind by the component's role in this diagram, not by its brand image. A CDN is a caching service between clients and the store, so it is a `rectangle`, not a `cloud`.
- `cloud`, `diamond`, and other irregular outlines waste much of their box: text near the edges gets clipped. Use them only when their meaning is needed, and give them extra width and height.
- A component that lives in memory and on disk gets two shapes when the diagram is about where data sits (a buffer pool and the data files), and one shape otherwise.
- The table is standard flowchart vocabulary, so the diagram needs no legend. Add one only for a kind outside the table.

## Color by path

Shape kind says what a component is; color says which flow it belongs to.

- Pick 2 or 3 flows the diagram is really about, for example the metadata path, the data (bytes) path, and events or jobs. Give each one color from the tool's set (`update_whiteboard_objects_color`).
- Color every shape on a flow and every connection on that flow the same color. A component outside all the flows (the client) stays uncolored.
- Events, jobs, and other asynchronous hand-offs are their own flow with their own color. The tool cannot draw dashed connections, so color is the only way to tell an event from a request; don't leave event edges in the default color.
- Add a one-line legend as a text element inside the section, writing each color name in that color.

## Shape size and layout

- Width 280–300 for every shape.
- Starting heights, because some kinds lose room to their outline: `rectangle` and `roundedRectangle` 260, `cylinder` 300 (the caps take space), `document` 240 (the wavy bottom takes space), `internalStorage` 260–320, `cloud` at least 340×320.
- When text outgrows a shape, raise its height with `setSize`, then re-center it on its row with `align_whiteboard_objects` (`centerVertically`) so straight edges stay straight. Shapes in one row line up on their centers, not their tops.
- The main path runs left to right in the order a request or data moves. A branch (a log, a replica) goes on a second row under the shape it leaves from, centered on it.
- Leave 120–160 between shapes so labels don't cover arrowheads. Widen only the gap that lint flags.
- Wrap the diagram in a section titled "Overview" (or the user's own term) instead of adding a separate heading text.
- Split regions by meaning (for example "source of truth" and "derived data") with sections, and keep every shape fully inside or fully outside each one.

## Connections

- Draw every hand-off the notes describe, including the asynchronous ones (an upload-complete event back to the server). A missing event edge hides how state moves on.

- Neighbours: `straight`, with the facing sides set (`right` → `left`, `bottom` → `top`).
- One long route: `elbow`, with control points along an empty gutter.
- The label says what passes or happens, in a few words: "writes first", "reads/writes pages", "ships the log", "flushed at checkpoint".
- Labels are plain text and cannot hold a mention. When a label names something that has notes, also mention it in the source shape's text.
- Links to notes: place the sub-whiteboard shortcut directly under its shape, centered, and connect them with `direction: "none"` and the label the board already uses for such links.

## Check and report

Call `screenshot_whiteboard`, then `lint_whiteboard`. Fix any label covering an arrowhead, any shape partly inside a section, any row whose centers don't line up, and any off-center shortcut, then check again. Report in a few lines what was added and where. Leave out coordinates and IDs.
