# claude-plugins

Claude Code plugins by [june-in-exile](https://github.com/june-in-exile), published as the marketplace `june-in-exile`.

## Install

```bash
claude plugin marketplace add june-in-exile/claude-plugins
claude plugin install heptabase@june-in-exile
claude plugin install develop@june-in-exile
claude plugin install writing@june-in-exile
claude plugin install saidwhere@june-in-exile
claude plugin install diagram@june-in-exile
claude plugin install slides@june-in-exile
```

Install only the plugins you want. Inside Claude Code you can run the same commands as `/plugin marketplace add june-in-exile/claude-plugins` and `/plugin install heptabase@june-in-exile`.

To get later versions:

```bash
claude plugin marketplace update june-in-exile
claude plugin update heptabase@june-in-exile
claude plugin update develop@june-in-exile
claude plugin update writing@june-in-exile
claude plugin update saidwhere@june-in-exile
claude plugin update diagram@june-in-exile
claude plugin update slides@june-in-exile
```

## Plugins

### heptabase

Skills for working with [Heptabase](https://heptabase.com). They need the Heptabase MCP connector to be connected in Claude.

- `/heptabase:card` — create a note card from what you describe (for example, "summarize this article"), or update an existing card by title to match the progress in your conversation (for example, `/heptabase:card update "Working Schedule" to current progress`). It shows the planned changes before writing, asks which card you mean when several share a title, and suggests where a new card should go. When it meets the same uncovered situation more than once, it proposes an addition to itself; its log lives in the plugin's data folder, not in this repo.
- `/heptabase:find` — find a card, section, or whiteboard by name and summarize it in the conversation: a digest rather than the original text, folding in its linked cards, images, tables, and PDFs, with a diagram when the structure is hard to follow in prose (for example, `/heptabase:find Troubleshooting notes`). Nothing is written to Heptabase.
- `/heptabase:flow-whiteboard` — explain how something works (a system, codebase, protocol, or process) on a Heptabase whiteboard: components as cards, laid out like an architecture diagram, with labeled connections colored by flow.
- `/heptabase:map-whiteboard` — map a topic (a field, a book, a set of concepts) on a Heptabase whiteboard as a concept map: a hierarchy of cards from the topic down to its details, plus labeled cross-links wherever concepts in different branches or levels relate. Drawn with cards and connections rather than Heptabase's mind map, whose nodes can't take cross-links.
- `/heptabase:diagram` — draw an overview diagram on a whiteboard out of shapes that link to the cards, sections, and sub-whiteboards you already have: one level per diagram (a map of systems, or one system's internals), shapes picked by what each component is (data store, in-memory structure, queue, log), and the largest scope mentioned first (whiteboard > section > card).
- `/heptabase:youtube` — turn a YouTube video into a note card: get a transcript (an extension or captions if available, otherwise the original-language audio run through a local Whisper model), summarize it, and write and place the card with `/heptabase:card`. The download tooling is left open, since it changes often; the skill checks each stage instead (original language, not an auto-dub; whole video covered; names taken from the description).
- `/heptabase:journal` — add a quick-scan recap of this conversation's work to today's Heptabase journal: one short bullet per action, mentioning the whiteboard, section, or card it touched (largest scope wins), under the topic's heading, without touching existing lines.

### develop

Skills I use while developing.

- `/develop:gogogo` — take one feature from an idea to implementation-ready slices: grill the idea and record decisions (glossary, ADRs), write it up as an [OpenSpec](https://github.com/Fission-AI/OpenSpec) change, get your approval on the decisions and test seams, slice the tasks, then print one prompt per slice to paste into a new session. It runs only when you call it.
- `/develop:top-down` — explain anything top-down, in any field: a PR or code, but also cryptography, psychology, biology or hardware design. The first reply is a plain definition, why it matters to you, and at most a few key points. Details come only when you ask, one level at a time, with diagrams built up step by step. It draws on the `teach` skill from pstack. Claude also uses it on its own whenever you ask it to explain something.
- `/develop:poteto-review` — after you finish a feature, review how it was built (not just the code) through the agent-first ideas poteto (Lauren Tan) has shared publicly: which corrections should become lint rules, types or tests, whether agents can verify their own work, and what to change so more of the next feature can go to agents in parallel. It runs only when you call it.
- `/develop:handoff <session-name> [focus]` — summarize what this session did, what is in progress, what is waiting on your answer, and what comes next, then send it to another open Claude Code session by name. It checks git instead of trusting memory, references commits and docs instead of copying them, and asks the receiver to verify the state before starting. If no session has that name, it asks which one you mean, or gives you a file path to paste into the new session. Based on the `handoff` skill from mattpocock-skills. It runs only when you call it.
- `/develop:troubleshooting` — troubleshoot something that doesn't work, in any system, even one you don't know well. Claude reproduces the problem, draws the path it runs on, finds a way to measure each segment (from OS tools like process and port listings up to the system's own health checks and logs), and bisects until it finds where things break. It predicts each result before measuring, treats error messages as leads rather than conclusions, tests new pieces on their own before the full path, and confirms the fix with the original reproduction. Replies follow `/develop:top-down`: where it broke and why first, the checks only when you ask. Claude also uses it on its own when you report that something fails or won't connect.

`/develop:gogogo` builds on other skills, so install these too:

- the `mattpocock-skills` plugin from the `claude-plugins-official` marketplace (grilling, domain-modeling, to-tickets, tdd, code-review)
- the `pstack` plugin from the `cursor-plugins` marketplace (`/pstack:poteto-mode`, which implements each slice)
- the OpenSpec CLI and its Claude skills (`openspec init --tools claude`), which provide `openspec-propose`, `openspec-update-change`, and `/opsx:archive`

### writing

Skills for writing articles and resumes. Formerly `article`: if you installed it under that name, run `claude plugin uninstall article@june-in-exile`, then install `writing@june-in-exile`.

- `/writing:experiment` — co-write an article whose claims are backed by experiments you run yourself. Start it once your draft is finished. Claude maps each claim to an experiment, numbers the experiments in article order, builds and runs it twice in a local lab folder, puts only the commands into the article as evidence blocks (a lead-in sentence plus a `bash` block), and writes a one- or two-sentence caption for each screenshot you send back. For concept figures (diagrams that explain an idea rather than prove it), it suggests where one would help and writes an image-generation prompt under each placeholder. When a measurement contradicts the text, it tells you and suggests new wording instead of rewriting your sentences. Claude also uses it on its own when you ask to add experiments or screenshot evidence to an article.
- `/writing:resume` — rewrite resume bullets, project entries or a summary so real work reads as strong as it is. Claude reads your career database if you keep one, asks once for the evidence a bullet is missing (what a metric measures, the eval set, the baseline, users, scale), then rewrites with a strong verb, the mechanism, a result against a baseline, and bold key numbers. It never invents a number: it flags any claim stronger than what happened and lets you decide, fits the bullets to the page, and records the final wording and your decisions back in the database. Give it a job description and it first picks the experiences that match. Claude also uses it on its own when you ask to write, review or tailor a resume.

### saidwhere

The skill lives in the [Saidwhere repository](https://github.com/june-in-exile/saidwhere), next to the web page that shares its summary screen, and this marketplace installs it from there. Formerly `/writing:saidwhere`: if you used it, run `claude plugin install saidwhere@june-in-exile`.

- `/saidwhere:saidwhere` — turn a meeting transcript into a summary you can check: one offline HTML page where every point is linked by a line to the exact sentence and time it came from (for example, `/saidwhere:saidwhere` with a transcript file). Any transcript works, with or without timestamps. With only a recording, Claude makes the transcript first with a speech-to-text program on your computer, and asks before downloading one. The page is built only if every quoted excerpt matches the transcript word for word, and doubtful points are flagged. The page opens with the conclusion, then the actions, then the summary by topic. In the page you can load the recording and play from any sentence, tick points off, edit, reorder, nest, add or delete them, turn any of them into a large or small heading, plain text, a bullet or a number, drag in new sources, choose from ten colors in light or dark, then copy or download clean minutes, in full or only what you checked. The page's buttons are in English; the summary keeps the transcript's language. Your edits stay in your browser. The file contains the whole transcript, so think before sharing it.

### diagram

Skills that draw how a system works. Every component shows its insides (a B+ tree in the index, memory slots in the cache, locked rows in the database), one real example walks through all of them, and the heading states the one claim the picture proves. Comparisons become step strips, architectures become tier maps with one lit request path, and races become timelines with one lane per request. The command picks the style; the drawing rules are shared in `plugins/diagram/principles.md`.

- `/diagram:html` — a polished dark HTML page with a glowing lit path, ring gauges and slot grids (for example, `/diagram:html why memcached is faster than MySQL`). The default when you ask how something works without naming a style.
- `/diagram:excalidraw` — an Excalidraw scene you can keep editing at excalidraw.com, plus a PNG preview.
- `/diagram:animation` — a short MP4 in which one example moves through the parts, splitting, merging and changing value on screen.

Either one can go into a Heptabase card as an image.

### slides

Skills that make presentations people want to click through.

- `/slides:standard` — turn an article, paper or topic into an interactive deck: one offline HTML file with a WebGL stage where a single set of 3D objects acts out the whole story, and the viewer clicks, drags and slides to find the answer (for example, `/slides:standard` with a link to a paper). Claude picks a question, a cast and a world that fit the subject, storyboards 6 to 9 scenes, builds them on a dependency-free engine, then checks every scene at desktop and phone sizes. For a single still picture, use `diagram`.
- `/slides:creative` — turn an article, paper or topic into a free-form, cinematic deck: one offline HTML file where a narrator's sentences on screen carry one argument from start to end and every scene is its own full-window picture, in whatever medium makes that sentence clearest (for example, `/slides:creative` with a talk outline). Claude writes the narration first, so the deck can be followed without a speaker, finds a picture for each step in it, then builds them on a shell that handles narration, beats, transitions, overview, speaker notes and phones and has no look of its own. Scenes are made one by one, so it takes longer than `standard`.

## License

MIT. See [LICENSE](LICENSE).
