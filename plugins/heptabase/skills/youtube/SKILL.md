---
name: youtube
description: Turn a YouTube video into a Heptabase note card: get its transcript (captions, or the original-language audio run through local speech-to-text), summarize it, and write the card. Use whenever the user types /heptabase:youtube, or gives a YouTube link and asks to summarize it, take notes on it, or save it into Heptabase or a card, in any language.
---

# Heptabase YouTube

Turn one YouTube video into one Heptabase note card. The pipeline is **source → transcript → summary → card**; each stage has a done-check, and the card is only as good as the transcript under it. Reply in the user's language.

The tooling for the first two stages changes often (YouTube breaks downloaders, new browser extensions appear), so this skill names what each stage must deliver and how to check it, not which tool to run. Use whatever this session has; the tools named below are examples.

## 1. Metadata

Collect, before anything else:

- title, channel, upload date, duration
- the description: speaker names and roles usually live here, spelled correctly
- the audio tracks and their languages, when the video has several

Done when you know the video's **original spoken language** and its duration.

## 2. Transcript

Take the first source that works, in this order:

1. **A transcript tool already in this session**: a browser extension, an MCP connector, or a project script the user keeps for this. Check for one before downloading anything.
2. **Captions the creator uploaded in the original language.** Auto-generated captions are a fallback only: on dubbed videos they can be machine translations, and their download is often rate-limited (HTTP 429).
3. **Original-language audio + local speech-to-text.**
   - Download audio only, with the downloader at hand (e.g. `yt-dlp`). Run its newest release (e.g. through `uvx`): an outdated one is the usual cause of HTTP 403.
   - **Pick the original track by its language tag, never the default track.** Many videos carry YouTube auto-dubs (another language, sometimes the default), and one original variant can return 403 while another works: try the next variant with the same language.
   - Transcribe locally with a Whisper-family model (`whisper.cpp`, `openai-whisper`, `mlx-whisper`, …). Look for one already installed first, including models bundled inside other apps; a large-v3-turbo-class model is fast and accurate on a laptop GPU. Downloading a model is a download: ask first.
   - Set the language explicitly, and give an initial prompt in the target script (e.g. a sentence in Traditional Chinese) so the output doesn't drift into Simplified or another script. Convert to 16 kHz mono WAV first if the tool needs it.

Done when all of these hold:

- the transcript is in the original language: read the first lines, and if it's a dub, go back and pick another track
- it covers the whole video: the end of the talk, not a cut-off middle
- Whisper artifacts are stripped: a fake credit line at the start (e.g. `字幕:…`), and the same closing phrase repeated many times at the end

Keep the transcript as a file (the scratchpad is fine) and tell the user where it is.

## 3. Summary

Read the whole transcript before writing. Speech-to-text gets names, products, and jargon wrong, so:

- take people's names and roles from the description, not from the transcript
- fix misheard terms from context (a product name, a regulator, an acronym); when a term stays unclear, leave it out or hedge it rather than guess
- keep what the speaker claims and decided; drop greetings, thanks, and asides about time

Done when every section of the talk is covered and every name in the summary is checked against the description or context.

## 4. Card

Write and place the card with the `card` skill of this plugin (its style, placement, and connection rules). For a video, these override its single-article defaults:

- **Title**: the video's own title, without series or channel suffixes (`Talk title | Series name` → `Talk title`). Not the URL.
- **Under the title**: the speaker's name and role, then the video embedded on its own line: `<hepta-video src="https://youtu.be/<id>"></hepta-video>`.
- **Then the core idea in one line**, then the talk's sections as `##` headings with nested bullets. A table fits a framework the speaker compares side by side.
- The speaker and organization are the source's own public attribution, so name them; de-identify only third parties the speaker uses as examples (customers, colleagues).

Several videos from one event or series: one card per video, placed together (a sub-whiteboard per event when the user asks for one), connected where they answer the same question.

Done when the card is created, placed, and rendered (or outlined in text).

## Files

The audio and transcript are by-products. Leave them in the scratchpad unless the user names a folder; when they do, name each file after the video title.
