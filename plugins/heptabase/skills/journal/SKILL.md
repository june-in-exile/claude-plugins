---
name: journal
description: Write a short recap of what was done in this conversation into today's Heptabase journal, as quick-scan bullets that mention the whiteboards, sections, and cards touched. Use whenever the user types /heptabase:journal, or asks to write, log, or record today's work "into the journal" or "into today's diary" (in any language), or to summarize "what we did today" into Heptabase, even if they don't say Heptabase explicitly.
---

# Heptabase Journal

One job: add a recap of this conversation's work to today's journal, so the user can glance at it later and remember "oh right, I did that today". It is a memory jog, not a summary. Write in the user's language.

## Before any Heptabase call

1. Read the manual pages `concepts` and `hepta_markdown` with `read_system_manual_page` (once per conversation).
2. Call `read_space_instructions` once and follow it. Space Instructions beat this skill's defaults.

## Steps

1. **Read today's journal** with `read_object` (`objectType: "journal"`, the date as `YYYY-MM-DD`). Use the user's local date.
2. **List what this conversation did.** Walk the conversation and collect every concrete action: lessons read, cards created or edited, whiteboards drawn, connections added, things renamed or removed. Skip discussion that changed nothing.
3. **Turn each action into one bullet** using the rules below.
4. **Write it.**
   - The journal already has a heading for this topic (e.g. `## Gardening`): add the bullets under it, after its existing bullets.
   - No such heading: add a new `## <topic>` section.
   - Never change or reorder existing lines. Use `edit_journal_content` with a `replace` anchored on the last existing bullet of that section, or `append` for a new section. If the journal does not exist yet, `edit_journal_content` creates it.
5. **Report in one or two lines** what was added. If you made a judgment call (see "Nested scopes"), say it in one sentence so the user can undo it.

## Bullet rules

- **One action per bullet, about 10 characters.** No full sentences, no trailing period.
- **Mention the object instead of describing it.** If an action produced or changed a Heptabase object, the bullet is just its mention, with no explanation. Mention syntax and IDs follow `hepta_markdown`; IDs come only from tool results.
- **Largest scope wins: whiteboard > section > card.**
  - The work lives on a whiteboard → mention the whiteboard.
  - Otherwise, it lives in a section → mention the section.
  - Only a loose card → mention the card.
  - A card that is already on a whiteboard is covered by that whiteboard; don't list the card too.
- **No object to mention** (e.g. read a lesson, renamed something, fixed a connection label): describe it in 10–20 characters.
- **No duplicates.** If an object is already mentioned in today's journal, don't add it again.

## Nested scopes

When the work touched a whiteboard and also its sub-whiteboard (e.g. a card on `Garden` and a diagram on `Tomatoes`, which sits inside `Garden`), the rule says the parent covers it. If the two were clearly separate pieces of work, it is fine to list both; say so in the report so the user can drop one.

## Example

Conversation: read a guide on soil pH, added a card to the Garden whiteboard, drew a watering schedule on the Tomatoes whiteboard.

```
## Gardening

- (existing bullets stay as they are)

- Read soil pH guide

- <hepta-mention type="whiteboard" id="…">Garden</hepta-mention>

- <hepta-mention type="whiteboard" id="…">Tomatoes</hepta-mention>
```
