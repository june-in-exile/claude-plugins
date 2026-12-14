---
name: find
description: Find a Heptabase card, section, or whiteboard by name or topic and summarize it in the conversation: digest its content (including linked cards, images, tables, PDFs, and web links) into a clear explanation, with a diagram when the concept is complex. Use whenever the user types /heptabase:find, or asks to find, look up, open, read, or summarize a card / section / whiteboard ("find the \"Raft\" card", "what is the System Design whiteboard about", "summarize that section"), in any language, even if they don't say Heptabase explicitly.
---

# Heptabase Find

Find one object (card, section, or whiteboard) and explain it in chat. The output is a digest, not a transcript: the user should understand the content faster than by reading the original. Nothing is written to Heptabase. Reply in the user's language.

## Before any Heptabase call

1. Read the manual pages `concepts` and `hepta_markdown` with `read_system_manual_page` (once per conversation), so mentions, citations, and embedded objects in the content can be decoded.
2. Call `read_space_instructions` once; follow anything it says about reading or summarizing.

## 1. Find exactly one object

- Work out the target type from the request: card → `card` (plus `pdfCard`, `webCard`, `imageCard` if the name may be one of those); section → `section`; whiteboard → `whiteboard`. If unstated, search all three.
- Search with `search_by_keyword` (the quoted name, `objectTypes` set as above). Compare titles after removing Markdown escapes.
- **One clear match**: use it.
- **No match**: try `search_by_semantic`, and for whiteboards also `list_whiteboards`. Show up to 3 candidates and ask which.
- **Several matches** (same title, or a card and a whiteboard sharing a name): don't pick silently. Show a short table (# / type / whiteboard or parent / opening line) and ask. If one match is clearly what the user means from context (e.g. they said whiteboard), use it and say which in one line.

## 2. Read it completely

Gather the full content before writing anything; a summary built from search excerpts misses the point.

- **Card**: `read_object`, continuing with `offset` until the end.
- **Section**: `read_object` (`section`) for its members, then read each card in it. For more than ~12 cards, read titles plus opening lines first and read in full only the cards that carry the section's main ideas.
- **Whiteboard**: `read_whiteboard` in `structure` mode first (sections, cards, connections and their labels), then `content` mode or `read_object` for the cards that matter. Connections and their labels are part of the content: they say how the parts relate.

Then resolve what the content points to, because those are part of the meaning:

- **Mentioned cards** (`hepta-mention`): read the ones a sentence depends on, enough to explain them in a clause. Don't recurse more than one level.
- **Images**: `read_image` on each image's file URI and describe what it shows and what it proves (a chart's trend, a diagram's structure), not "there is an image".
- **Tables**: extract what the table says (the comparison, the winner, the outlier); reproduce a small table only if the comparison is the point.
- **PDF cards**: `read_pdf` the relevant pages. **Web cards / external links**: use the stored content; fetch the URL only if the card's argument depends on it.
- **Highlights**: `read_card_highlights` when the card is mostly highlights from a source.

## 3. Write the digest

Shape, top to bottom:

1. **One-line core**: what this object is about and its main claim, in one sentence.
2. **Key points**: 3–7 bullets, each a claim (not a topic label), in the order that builds understanding, which may differ from the original's order. Fold in what the images, tables, and linked cards contributed.
3. **Structure** (whiteboards and sections): how the parts connect — the main flow, the hub, what depends on what — drawn from the connections.
4. **Worth noting** (only if real): gaps, open questions, contradictions between cards, or unfinished todos in the content.
5. **Sources**: name the cards the digest drew on, as a short list. No IDs or file paths.

Rules:

- Digest, don't quote. Rewrite in plain terms; quote only a phrase whose exact wording matters.
- Keep it short: a single card is usually 5–10 lines; a whiteboard rarely needs more than one screen.
- Explain jargon the content uses but never defines, in a clause.
- Don't add facts the content doesn't contain. When you add context of your own, mark it as such ("Note:", in the user's language).

## 4. Draw when it helps

Add a diagram when the concept has structure that prose flattens: a flow with several steps, a hierarchy, components and their connections, a state machine, a before/after comparison. Skip it for a single idea or a list.

- In a graphical client that renders widgets (Claude desktop), draw it as an inline visual widget (e.g. `show_widget`; read its guide first).
- Otherwise use a Mermaid code block, or a compact ASCII diagram for very small structures.
- One diagram, focused on the one structure that's hardest to follow in text. Label edges with what passes between the parts.

## After the digest

End with one line offering the natural next step only when it fits: read a linked card in more depth, or open the object in Heptabase (`navigate_heptabase`). Don't offer to write a card unless the user asks.
