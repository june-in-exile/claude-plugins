---
name: flow-whiteboard
description: Use when the user asks to explain or visualize how something works (a software system, codebase, architecture, protocol, process, or a paper's mechanism) on a Heptabase whiteboard: its components and what flows between them, using cards, connections, and colors. For breaking a topic down by level, use map-whiteboard instead.
---

# Explaining a Concept on a Heptabase Whiteboard

## Overview

A whiteboard explanation is one card per component, laid out the way an architecture diagram of the subject would draw it, so every important relationship is a short, straight, labeled arrow between neighbours, with sections framing each boundary and color marking which flow each connection belongs to. A good board explains itself through section titles, card titles, edge labels, and one color legend; it has no overview card. The Heptabase manual owns the general layout rules. This skill is a house style that overrides some of the manual's defaults on purpose:

| Manual default | This style | Why |
|---|---|---|
| `fitToContent` cards | Entity cards a fixed 520×520; concept cards folded | Equal entity boxes keep the main path straight; folded concepts sit on the links they explain, like labels on a diagram. |
| Build one region at a time | Build all cards in one pass (up to about 20 cards) | The layout plan already fixes every position. Above about 20 cards, build region by region. |
| Use `point` only for the first anchor | One `point` move per card | The layout plan gives exact top-left corners. |
| Labels are uncommon | Label every edge | The labels carry the explanation: what passes from A to B. |
| An Orientation Card anchors the board | No overview card | The layout, sections, and labels already show the reading path; an overview card only retells them and goes stale. |

## Before planning

1. Read the manual pages `concepts`, `whiteboard_visualization`, `whiteboard_layout`, and `hepta_markdown`.
2. Work out the reader from the conversation. Ask at most one question, and only if the reader's goal would change which cards exist.
3. Find the target with `list_whiteboards`. For a new board, call `create_whiteboard` under the parent that holds related boards, titled with the subject. If the user names a reference board, or a sibling board already explains something, call `read_whiteboard_layout` on it and copy its card size, spacing, and color meanings instead of the defaults below.
4. Gather evidence for every edge and every label. For code, the evidence is an import or call you grepped. For a paper, it is the section that states the relationship. Draw only the edges you can cite. The evidence stays in your working notes; the card carries the relationship it proves (see Card content).
5. Trace each component past the subject's own boundary: read the sibling boards and the neighbouring repos that consume it. Where it feeds another system, that hand-off is a relationship the card states, and an edge to that system's board (see Links to other boards).

## Edge labels

A label is a verb phrase of 12 characters or fewer naming what passes between this one pair. The source card's whole role lives in the source card's text, not in the label.

A label is a claim of its own: read it as "<target> gets <label> from <source>" and find that in the target's code. An edge can be real while half its label belongs to a different pair.

An "and" in a label (or its equivalent in the user's language) is the signal to check each half on its own:

- Both halves hold at the target: keep one edge and keep both in the label. Two straight edges between the same pair overlap, so never split them into two.
- One half belongs to another pair: drop it from this label. That pair gets its own edge, or already has one.
- The halves run in opposite directions: one `twoWay` edge whose label names both.

## Plan the layout like an architecture diagram

Lay the cards out the way an architecture diagram of the subject would draw it, so the board's shape is the system's shape. If the board already has an overview diagram (for example one drawn with the `diagram` skill), copy its relative positions: each card goes where its component sits in that diagram. Every shape in that diagram gets a card, including the ones that seem obvious (the outside network, the final server a request reaches); a shape with no card is a gap the reader notices. Once every shape and every edge label is covered by the cards and connections, offer to remove the diagram, since the board now says the same thing. Write the plan as a table first: each card with its kind, position, and size, and each edge with its endpoints, sides, and route.

- **Entities and concepts.** An entity is a thing that exists on its own and that data or requests pass through: a client, a gateway, a service, a database. A concept is an idea that lives on or around entities: a protocol, an addressing scheme, a rule, a failure mode.
  - Entity: an open card, `setSize` 520×520.
  - Concept that is itself the link between two entities (the protocol a client uses to reach a gateway, when that protocol is the whole connection): folded (`setFolded`) and placed on that link, between the two entities, so the main-path edges run entity → concept → entity. The reader sees the chain at a glance and opens the concept when needed.
  - Not every concept near a link is the link. When the link is a physical medium or a port, or the diagram labels it with one (a cable, a bus, a port), keep that as the edge label and join the two entities directly. A concept that explains a boundary (inside versus outside) goes beside the section edge it explains, not on the link: inserted on the link, it reads as a device the data passes through.
  - Concept that supports one card (a rule the gateway enforces, a cause that slows one link): an open card, `setSize` 520×520, placed one column out beside that card and centered on it, joined by one labeled edge. A concept that supports another concept chains further out on the same side.
  - A concept that sits between two cards as the step that joins them (a transformation applied on the way from one to the other, a policy the hop must pass) is a link too: fold it and place it on that link.
  - A concept that supports a folded link concept (a sub-detail of the link, such as a setting the link depends on) is folded too, beside the link concept and joined to it. Open, it would outweigh the link it belongs to.
  - Fold a card only when it sits on a link or hangs off a folded one. Folded, it reads as that link's label, and the reader can still open it to learn the concept. Beside an entity it is not standing in for a label, so it stays open.
  - Why fold: the main path should read as a chain of stops. When every link is a full card, the path alternates stop, link, stop, link, looks twice as long, and the reader can no longer tell where data stops from where it only passes.
- **Legend.** One text element above the top-left corner of the board lists the connection colors (see Color by flow).
- **Main path.** It runs in the direction of the diagram kind: top to bottom for a system architecture (the caller first, dependencies last), left to right for a data flow. Entities and link concepts alternate along one column (or one row).
- **Fan-out.** When the path splits at its end (one hop that reaches several backends), put the targets on one row under the last main card: the middle one straight below it, the others one column to each side, reached with `elbow` edges.
- **Sections for boundaries.** Wrap every boundary the diagram draws as a container (a private network, a subsystem, a trust zone) in a section titled with the region's name, using `create_section`. Every member sits fully inside. A concept that is the crossing itself (the link that leaves the private network) sits just outside the section edge, on the edge that crosses it. When the diagram has a container and the board has no matching section, the two read as different models.
- **Edge direction.** An arrow points the way the thing it names moves: data, a call, a token, a dependency. A support card points to the card it serves. An edge into or out of a folded link concept may go unlabeled: the concept's title is the label.
- **Edges join neighbours.** If an edge would cross other cards, move cards first: put a card that talks to two others where both are its neighbours.
- **One instance per component.** A second instance makes a component read as a second step or a second system, so the reader sees the flow pass through it twice. A shared component (a registry, a store, a scheduler) goes in the middle as a hub, with one edge per relationship.
- **A card has more than four partners.** A card's four sides do not cap how many cards it connects to. Never merge independent concepts into one card, or leave one out, to stay within four edges: each concept that a reader could ask "what is this?" about gets its own card. Branch instead:
  - Put the partners that share a side in one row (or column) beside that side, centered on the card.
  - Connect them all from that one side with `elbow` edges. The edges leave the side together and split toward each partner, like the branches of a tree, so the reader sees one trunk fanning out.
  - Use `curve` instead when one clean arc per partner reads better than right angles, for example two or three partners at different distances.
  - Group partners by relationship: the ones that feed the card on one side, the ones it hands off to on the opposite side, the ones that constrain it on a third.
- **Edges that cannot be neighbours.** Three mutually connected cards cannot all be neighbours. Route the extra edge as an `elbow` with control points along an empty gutter around the cards in the way, for example under a row and up the next column gap. A second instance of a component is a last resort; say why in that card's text.
- **Links to other boards.** A component that hands off to a system explained on another board gets an edge to that board: place a whiteboard shortcut (`create_whiteboard_shortcut`) beside the component, then connect the card to the shortcut with a labeled edge.

**Default geometry (no reference board).** A `point` destination is the card's top-left corner.

| Setting | Value |
|---|---|
| Entity card | 520×520, `setSize` |
| Link concept | folded with `setFolded`; 520 wide, about 62 high, midway along its link |
| Side concept | open, 520×520, `setSize`; folded when it hangs off a folded link concept |
| Column x | 240 + 880·n, so 240, 1120, 2000, 2880, … (gap 360). The main path takes one column; support concepts go one or two columns out. |
| Gap along the main path | about 240 between two entities joined by a labeled edge. When side cards on the same side of two neighbouring main-path cards would come closer than 240, lengthen the main-path gap (a folded link concept stays midway) rather than shifting a side card off center. |
| Fan-out row | about 360 below the last card on the main path |
| Side concept y | the served card's center minus 260, so the edge is level |

The gaps leave room for labels: at 160 the labels cover the arrowheads. If a label still covers an arrowhead, widen that gap with a `delta` move and keep the label. `screenshot_whiteboard` may draw folded cards at an estimated height ("unmeasured"); plan with the height `read_whiteboard_layout` reports for a folded card, and ask the user to glance at short edges in the app.

## Card content

Write every card in the user's language. The title is an H1 with the thing's own name: the term the team actually uses. No parenthetical translation; explain the term in the summary instead. Use a translated title only when no such term exists. The body runs from summary to detail, in this order, and ends on the last detail bullet:

1. **Summary**: one or two sentences saying what entity or concept this card IS, with one concrete example from the subject. The reader should be able to stop here and still place the card.
   - Define the concept on its own terms, not from one viewpoint: what it is, and what sets it apart from its alternatives. "An open-source VPN protocol and software, faster, leaner and easier to set up than OpenVPN or IPsec", not "the layer X runs on". The card must make sense away from this board; how the board's system uses the concept is only one of its uses.
   - Don't repeat the title. The reader has just read it, so start straight with what it is: "a record of who to notify when an event happens, …", not "A webhook is a record of …".
   - When the title is an abbreviation, the first line is its full name alone, and the definition follows on the next line:
     ```
     # CDN

     Content Delivery Network

     A fleet of servers spread around the world that serve a site's files from the one nearest the user, for example…
     ```
   - These opening lines carry no trailing period.
2. **Naming caveat**, when the code name misleads or the thing goes by another name elsewhere: map every name the reader will meet (UI label, code name, the card title) and say what the thing really is, as a short paragraph right after the summary. For example, a Webhook card the UI lists under INTEGRATIONS, or a Delivery card whose UI tab is Activity. A reader who knows the product from its UI cannot place a card titled with a code name until the UI name is on it.
3. **Relationships**: how this card relates to its neighbours, stated with cardinality and trigger. Cardinality: "one webhook has many deliveries; each delivery sends one event to one URL." Trigger: what sets it in motion (a scheduler, a button, another card). This is the part the reader came for; the edges show that a relationship exists, the card says what shape it has.
4. **Detail**: what it holds or does, as bullets in the reader's words, each one placed under the sentence that introduces it. List the common uses first; the board's specific use goes last, as a nested *e.g.* sub-bullet:
   ```
   - wrapped in a management tool that hands out keys and exchanges addresses automatically
     - *e.g.*, @Tailscale
   ```

Cards stay **conceptual**: architecture and ideas, the altitude a person explains at a whiteboard. Each sentence says what a part is, why it exists, or how it relates to another part. The evidence behind a card (file paths, line numbers, ADR and issue numbers, commit hashes, function, field and config names, environment variables, exact table counts) stays in your working notes: it goes stale with every commit, and the reader never opens it. When a detail matters to the idea, say it as a concept: "the secret is stored encrypted", not the field that stores it.

Every card is **grounded**: each term it uses is either defined on this card or is the title of another card on the board. Mention that card (syntax in `hepta_markdown`) instead of re-explaining it, which also shortens the sentence: "it only says where to send; sending is @Delivery's job". A term that is neither, cut, together with the sentence that needs it. An implementation detail the reader cannot place (an internal cache table, a field path whose parent was never introduced) is noise, however true.

**Don't retell the board.** Any text on the board, the legend and any overview card the board already has included, says only what the board cannot show: what a part is, why it sits where it does, what a color means. A sentence that restates a connection already drawn ("BFF, linked down to @Architecture") or describes where something sits ("in the lower-right section") repeats what the reader sees at a glance; cut it. To point at a section, mention it (`type="section"`) instead of naming it in bold with its position: the mention lets the reader jump there.

**Mention pass after creating.** Cards made in the same run cannot mention each other while you write them, because their ids do not exist yet. A keyword left as plain text when it has a card is a broken link in the user's knowledge base. So once every card exists:

1. List every card title on the board, the existing cards and the ones just made, with every name each goes by (abbreviation, full name, other spellings). Add the titles of whiteboards in the space (`list_whiteboards`): a product or topic named in a card often has a board of its own, and a whiteboard mention (`type="whiteboard"`) links to it. Add the board's section titles too: a section named in a card or the legend gets a section mention (`type="section"`).
2. Read each card and find every place one of those names appears in another card's body.
3. Turn each into a mention: one `edit_note_card_content` call per card, with `replace` edits. Skip the card's own title, and a term already mentioned earlier in the same paragraph or bullet. The summary line counts: a name in a card's opening is the first place a reader meets it, so it gets the mention. Where the sentence would read oddly with the mention inline, add `(see @Card)` after the term instead.
4. When a card with the same title also exists elsewhere in the space, mention the one on this board.
5. A term that recurs across cards but has no card stays plain text. List it in the report as a candidate for a card of its own.

Run the same pass when you add cards to an existing board, because a new card's title may already sit as plain text in the old cards. Run it again on any card whose text you rewrite (a new opening, a merged card, a reworded paragraph), because the rewrite can move a term's first appearance onto plain text.

Grow detail progressively: introduce a concept in a sentence first, then expand it in bullets right after that sentence. A bullet may also define a term the sentence above just used, when no card on the board defines it.

**Nest a list only under another list item, never under a paragraph.** Heptabase cannot hang a list under a plain paragraph: an indented `  - ` line after a paragraph shows its `- ` as literal text instead of a bullet. A side note to a paragraph is its own paragraph. To nest, make the parent a bullet first, then indent the child bullet by 2 spaces under it.

A grounded card, for reference:

```
# Webhook

A setting that says who to notify when an event happens, for example telling the warehouse system when an order is placed

The name misleads: the UI lists it under INTEGRATIONS, not as Webhook.

- One setting can produce many @Delivery records, each sending one event to its URL.
  - An event is something that happens in the system, such as an order being placed.

Clicking Add webhook creates a setting that records three things:

- the URL to notify
- which events are selected
- the signing secret, stored encrypted

It only describes where to send; it does not send anything itself.
```

## Build order

1. `create_object` for every card. Keep the ids.
2. The mention pass (see Card content) over every card on the board.
3. One `place_whiteboard_objects` call that puts all cards at one point.
4. One `resize_whiteboard_objects` call: `setSize` for entities and side concepts, `setFolded` for link concepts.
5. One `move_whiteboard_objects` call, with a `point` destination per card taken from the plan.
6. `create_section` for each boundary in the plan, around its members.
7. `create_connections` in batches of at most 6. Each connection sets the facing `from.position` and `to.position` and the label from the plan. It uses `routeType: "straight"`, except the `elbow` edges in the plan, which get their gutter control points.
8. `update_whiteboard_objects_color` for the cards and the connections, using the connection ids returned in step 7, then `create_text_elements` for the color legend.
9. Call `screenshot_whiteboard`, then `lint_whiteboard`. Repair and check again until lint reports no issues and the screenshot shows no edge crossing a card and no label covering an arrowhead, and every section fits its members.
10. Describe the reading path in your reply in one or two lines.

Create and place calls are not idempotent: each place call adds a new instance. After a failure or timeout, call `read_whiteboard_layout` before you retry.

## Color by flow

Open versus folded already says entity versus concept, and sections already say which region a card sits in, so color by role would only repeat them. Color marks the one thing the layout cannot show: which flow a connection belongs to. This is the same rule the `diagram` skill uses, so a board and its diagram share one legend.

- Pick 2 to 4 flows the board is really about (for example the request path, a lookup path, an encrypted tunnel, an admin path). Give each one color from the tool's set: yellow, red, blue, green, black, orange, purple, white.
- Color every connection with its flow's color. A connection between concepts that is not part of any flow (one concept causes or limits another) is black.
- Entity cards on the main path, which every request passes through, take the main flow's color, so the path reads as one colored spine. After the path splits, each entity takes the color of the flow that reaches it (the server only the lookup path reaches).
- Concept cards stay white.
- Put the legend in one text element above the top-left corner of the board, naming each color and its flow. The legend lives on the board even when the board has an overview card: a reader looking at the colors should not have to open a card to decode them. An overview card may restate the legend, but never replaces the text element.
- Write every legend line as a level-1 heading (`# `), one color per line, with a blank line between lines. Split the legend into two groups, card colors and then connection colors, each opened by its own heading line. Write each color as the color name, a space, and what it marks, with a short parenthetical when the meaning needs one; no colon after the color. When a sibling board already has a legend, copy its wording and order so the boards read alike. Body text in a text element is too small to read at the zoom where the whole board fits, and a legend is read from that zoom. For example:

  ```
  # Card colors:

  # Blue entities on the main path (what requests pass through)

  # Green mechanisms

  # Connection colors:

  # Black relations between concepts
  ```
