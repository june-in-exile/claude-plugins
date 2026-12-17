---
name: map-whiteboard
description: Use when the user asks to break down, organize, or map a topic by level on a Heptabase whiteboard (a field, a book, a body of knowledge, a taxonomy, a set of related concepts): a hierarchy of cards from the topic down to its details, with labeled cross-links wherever concepts in different branches or levels relate. For how a system works, meaning components and what flows between them, use flow-whiteboard instead.
---

# Mapping a Topic on a Heptabase Whiteboard

## Overview

A map board is a concept map: the topic at the top, each level below it more specific, one card per concept. The hierarchy is the trunk; labeled cross-links join concepts in different branches or levels wherever one depends on, contrasts with, or is an instance of another. Draw everything with cards and `create_connections`. Never use Heptabase's mind map object: its nodes cannot be connection endpoints, so it cannot hold a cross-link.

| | `flow-whiteboard` | `map-whiteboard` |
|---|---|---|
| The board answers | How does it work? | What is in it, and how do the parts relate? |
| Main axis | The path data or requests travel | Level of abstraction, general to specific |
| Edges | Every edge is labeled with what passes along it | Hierarchy edges are plain lines; cross-links are labeled |

When the topic is mostly a flow (cross-links would outnumber half the hierarchy edges, or every concept hands something to the next), stop and suggest `flow-whiteboard`.

## Before planning

1. Read the manual pages `concepts`, `whiteboard_visualization`, `whiteboard_layout`, and `hepta_markdown`.
2. Read `../flow-whiteboard/SKILL.md`: its Card content section (including the mention pass) and its legend format apply here. On a map, a card's Relationships part says what sets it apart from its siblings and what its cross-links mean.
3. Work out the reader from the conversation. Ask at most one question, and only if the reader's goal would change which concepts exist or how they group.
4. Find the target with `list_whiteboards`. For a new board, call `create_whiteboard` under the parent that holds related boards, titled with the topic. If a sibling board already maps something, call `read_whiteboard_layout` on it and copy its geometry and color meanings.
5. Gather evidence for every cross-link: the source passage, or the code, that states the relationship. Draw only the cross-links you can cite.
6. Search the space (`search_by_keyword`, `search_by_semantic`) for every planned concept, and for related cards the new ones will lean on. A concept that already has a card goes on the board as that card, never as a second one; if its content falls short of the plan, ask before editing it. Keep the related cards' ids for the mention pass: a mention may point to a card on another board.

## Plan the hierarchy

Write the plan as an indented outline first, then as a table: each card with its parent, level, and position, and each cross-link with its endpoints, label, and kind.

- **Root**: one card for the topic itself, at level 0.
- **Size**: 3 to 7 first-level branches, 2 to 4 levels deep, 3 to 7 children per parent. Stop splitting when a level would add names without adding understanding.
- **Siblings are parallel**: children of one parent sit at the same level of abstraction and are split by one criterion (by kind, by stage, by layer). Mixing criteria under one parent ("B+ tree", "LSM tree", "Write amplification") is the warning sign: the odd one out belongs elsewhere, often as a cross-link target.
- **One instance per concept**: a concept that fits under two parents goes under the one where a reader looks for it first. The other parent gets a cross-link to it.
- **A grouping node is a section**: a node that only names a category, with nothing to explain beyond its name, becomes a section around its children instead of a card. The hierarchy edge from its parent ends at the section.
- **Hierarchy edges mean one thing**: by default, a child is a part or a kind of its parent, and the legend says which. Label only a hierarchy edge whose meaning differs from the rest.

## Cross-links

A cross-link joins two cards that are not parent and child, and says what the hierarchy cannot.

- Label it with a verb phrase of 12 characters or fewer, read as "<source> <label> <target>": "depends on", "replaces", "contrasts with", "is an instance of".
- Give each relationship kind one color, 2 to 4 kinds per board. A link that fits no kind is black.
- `oneWay` when the relation has a direction; `twoWay` when it holds both ways (a contrast); one edge per pair, both halves in its label if both hold.
- Skip a link to a card's own ancestor or descendant unless it says something the hierarchy does not.
- Route with `curve`, or `straight` when the two ends face each other across one gap. When a curve would cross a card, use `elbow` with control points.
- The gutters between rows belong to the hierarchy edges. A cross-link that spans several subtrees runs below the bottom row instead: down from its source, along a line 120 under the lowest cards, then up to its target.
- No cross-link passes through another edge's label, which sits at that edge's midpoint. Move the control points until the screenshot shows it clear.

## Layout

Top to bottom, one row per level, each parent centered over its children.

Order the first-level branches so that branches joined by cross-links sit next to each other: most cross-links then span one gap instead of the whole board.

| Setting | Value |
|---|---|
| Card | 520×520, `setSize` |
| Row y | 240 + 800·level (a 280 gutter between rows for the hierarchy edges) |
| Gap between siblings | 160 |
| Gap between neighbouring subtrees | 360 |
| Parent x | centered over the span of its children |

Compute subtree widths bottom up: a leaf is 520 wide; a parent's subtree is the sum of its children's subtrees plus the gaps between them. Then place left to right from the root.

With more than 5 first-level branches, the board turns into a long strip. Put the root in the middle instead and send half the branches left and half right, each level one column further out (column pitch 800), siblings stacked vertically with the same gaps.

Hierarchy edges: `elbow`, from the parent's bottom to the child's top (its outer side in the two-sided layout), `direction: "none"`, black. The siblings' edges leave the parent together and split, so each family reads as one branch.

## Color

- Cards stay white, except the root, which takes one color to mark the entry.
- Hierarchy edges are black, the default, so they need no color call; cross-links take the color of their kind.
- One legend text element above the top-left corner, in `flow-whiteboard`'s heading-line format: what a hierarchy edge means, then one line per cross-link color.

## Build order

1. `create_object` for every new card with its title only. Keep the ids.
2. Write each card's full content in one `edit_note_card_content` overwrite, with its mentions already in place (the mention pass, done once per card): with every id known up front, no card needs a second edit.
3. One `place_whiteboard_objects` call that puts all cards at one point.
4. One `resize_whiteboard_objects` call: `setSize` 520×520 for every card.
5. One `move_whiteboard_objects` call with a `point` destination per card from the plan.
6. `create_section` for each grouping node, around its children.
7. Hierarchy edges with `create_connections`, one family per call.
8. Cross-links, one verification group at a time, each followed by `screenshot_whiteboard` and `lint_whiteboard`.
9. `update_whiteboard_objects_color` for the root and the cross-links, then `create_text_elements` for the legend.
10. A final `screenshot_whiteboard` and `lint_whiteboard` over the whole board. Repair until no edge crosses a card, no label covers an arrowhead, and every section fits its members.
11. Describe how to read the board in your reply in one or two lines.

Create and place calls are not idempotent. After a failure or timeout, call `read_whiteboard_layout` before you retry.
