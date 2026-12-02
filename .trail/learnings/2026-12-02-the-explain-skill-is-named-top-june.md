---
title: The explain skill is named top-down because most chats stop at the first level
author: June
date: 2026-12-02
branch: rename-explain-top-down
cost: { minutes: 2, tokens: 15816 }
id: l-4cebd7ee
scope: repo
status: active
src: agent
touches:
  - ".claude-plugin/marketplace.json"
  - README.md
  - plugins/develop/.claude-plugin/plugin.json
  - plugins/develop/skills/top-down/SKILL.md
  - plugins/develop/skills/troubleshooting/SKILL.md
---

## Decided
The explain skill was renamed to top-down. Its promise is: the big idea first, and deeper levels only if the user asks. Many conversations end after the first reply, so the name must not imply the answer always goes deep.

## Tried and ruled out
- drill-down, unpack, zoom-in: all imply going deeper every time, which is wrong when the chat stops at level one.
- discuss: too generic. It does not show the top-down shape, it could trigger on everyday "let's discuss this design" messages, and it suggests equal back-and-forth instead of the user steering the depth.
- gist-first, big-picture, talk-through: possible, but top-down matched the skill's existing title (Top-down explanation).

## Watch out
Renaming a skill breaks anything that loads it by name (other skills, personal rules, CLAUDE.md) until the plugin is updated locally. Search for the old `plugin:skill` name everywhere, and bump the plugin version because the slash command changes.

In the code:
- plugins/develop/skills/top-down/SKILL.md (was skills/explain)
- plugins/develop/skills/troubleshooting/SKILL.md loads develop:top-down
- develop 0.5.0 -> 0.6.0 in plugin.json and marketplace.json
