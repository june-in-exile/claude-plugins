---
name: experiment
description: Co-write an article whose claims are backed by experiments the user runs and screenshots, once the draft is finished. Use when the user wants to add experiments, runnable commands or screenshot evidence to an article, fill an experiment placeholder with commands, caption an experiment screenshot, write image-generation prompts for the article's figures, or set up or publish the experiment lab repo.
---

# Experiment article

The user is writing an article and wants its key claims backed by experiments they run on their own machine. You build each experiment, prove it works, put its commands into the article as **evidence blocks**, and write a short **caption** for every screenshot the user sends back. The user owns the prose; you write only each evidence block's lead-in and caption, plus image prompts, and you own that every command runs and every caption matches the numbers.

Write article text in the article's language and in the user's voice (see Editing the article).

## The article shape

1. **Background**: why the problem is worth discussing.
2. **Principle**: how the technique or architecture works.
3. **Experiment**: evidence blocks that test what the principle just claimed.

An article with several techniques repeats the last two: background → principle → experiment → principle → experiment… Each experiment sits right after the principle it tests and checks only claims made so far.

## The evidence block

Every piece of evidence in the article has the same three parts:

1. **Lead-in**: one sentence saying what is set up, ending with a colon.
2. **Commands**: a `bash` block holding only the commands, each group with a short `#` comment saying what it does. The user's screenshot carries the output, so the block stays commands-only. Start the block with the experiment's `reset` when its result depends on a clean state.
3. **Caption** (added once the screenshot arrives): one or two sentences under it, short enough to fit in three lines, stating what it proves with the concrete numbers, tied back to the claim above.

One block, one claim: when a run proves two things, split it into two blocks.

````markdown
I ran a small HTTP service locally and fetched the same 500 product pages twice, first with its in-memory cache off, then on:

```bash
# Fetch 500 pages with the cache off, then on
./bin/bench -cache=off -n 500
./bin/bench -cache=on -n 500
```

(screenshot)

With the cache off every request went to the database and the run took 4.1 s; with it on, only the first request per page did, and the run took 0.6 s.
````

## 1. Map claims to evidence

Start only from a finished draft, so the claims stay put. If sections are still unwritten, name them and wait.

Read the whole article. For each section, list its checkable claims (numbers, "X is slower than Y", "never repeats", an ordering) and the placeholders the user left, in whatever language the article uses: a bracketed note such as `[insert results]` or `(experiment 2)`, or an empty code block asking what to run. Group the claims into experiments. Where a claim compares things, build the experiment as a **contrast**: a baseline and a variant that differ in exactly one thing (cache off vs on, one connection vs a pool, gzip vs zstd). Other claims need only a run that would visibly fail if the claim were false.

Show the map as a table (section, claim, experiment, where the block goes), with concept figures listed separately (see Concept figures), and let the user cut experiments before you build anything. When the draft puts evidence before its principle, or a principle has no experiment after it, point it out in the map. When the user's placeholder numbers don't follow article order, show both orders and ask.

Once the user confirms the map, number the experiments 1, 2, 3… in article order, zero-padded in names (`01-name`), renumber the user's placeholders to match, and use those numbers everywhere: folder names, profiles, `results/` files, the README.

Done when the user has confirmed which experiments to build, where each block goes, and their numbers.

## 2. Set up the lab

The repo holds only the experiments: one entry point per experiment (`cmd/NN-name/`, `scripts/NN-name.sh`, whatever fits the stack), any services they need in a compose file with one profile per experiment, `results/`, and a README saying how to start and run each experiment. The article draft and any planning notes can sit in the same folder so everything is edited together, but they stay out of git: make sure `.gitignore` lists them.

## 3. Build each experiment, one at a time, in article order

1. **Design the data so the screenshot proves the claim at a glance.** Rows that should read as different must look different: `GET /cart user=mia → 200` vs `POST /checkout user=leo → 500`, where two log lines differing only by a timestamp would read as one request logged twice. Generate data deterministically so reruns give the same screenshot.
2. **Give the program a `reset`** that returns to a clean state, so the user can rerun any block in any order.
3. **Make the output screenshot-ready**: labels in the article's language, one line per event that matters, a summary table at the end, numbers rounded for reading (watch unrounded floats with long tails). Every printed line is for the reader of the article.
4. **Run every command exactly as it will appear in the article, twice.** Done when both runs support the claim and their numbers agree closely. When start order matters between concurrent processes, run a prebuilt binary (wrappers that compile before running spend a variable time first) and stagger the starts with `sleep`, kept visible in the commands and outside the measured time.
5. **Insert the evidence blocks** at the agreed spots.
6. **Write `results/NN-name.md`**: setup, every command, raw output, a numbers table, observations, contradictions. Screenshots are checked against this file.
7. **Report and wait**: a table of claim, evidence and measured result, then each claim the data contradicts, with the number and a suggested rewrite (see Measured data decides the wording).

## 4. Caption each screenshot

When the user sends a screenshot, first check it against `results/` (same shape, numbers in range) and say so when something looks off. Then write the caption from the numbers in *their* screenshot. When a later section introduces a variant, its numbers wait for that section.

## 5. Logic pass (when the user asks)

Check that the article follows the shape, that results cover every variant the section introduced, that terms stay consistent (one name per concept), that absolute words survived the data, and that every concept figure placeholder has a prompt under it. Report the problems as a numbered list with suggested rewrites, then edit what the user approves.

## Concept figures

Besides experiment screenshots, the article can carry **concept figures**: pictures the user makes to explain a principle (a flowchart, a before/after layout). They are not evidence, so they never map to experiments. The user marks one with a bracketed note in the article's language, such as `[image: flowchart of a cache miss]`.

- **Suggest figures**: when a principle has three or more moving parts, a flow, or a before/after contrast that words carry slowly, suggest a figure at that spot.
- **Write the prompt**: for each placeholder, and each suggestion the user accepts, put an image-generation prompt right under it, in a block the user can copy into an image AI:

  ````markdown
  [image: flowchart of a cache miss]

  ```image-prompt
  A clean flat diagram on a white background, left to right: "Request" → "Cache" → (miss) → "Database" → back to "Cache" → "Response". Label the miss arrow "miss". One accent color for the miss path, 16:9.
  ```
  ````

  Write the prompt in English and give the labels word for word in the article's language (keep them few and short, since image models garble long text). Name every element and arrow in order, and keep one style across all figures in the article. One figure explains one idea.
- **Clean up**: when the user drops in the finished image, remove the placeholder and its prompt block.

## Measured data decides the wording

- Absolute words are the usual casualties, in any language: always, never, strictly, "twice as big". Check each one against the data.
- When the local setup hides an effect (a loopback network hiding latency, a warm file cache absorbing disk reads), say so plainly and measure the quantity that still shows it, such as the number of round trips or the time spent waiting on one dependency, and note that real deployments differ. Keep the measurement honest: report what ran, with no artificial delays dressed up as results.
- Measure before you inspect: tools that read the measured object can move its counters (a profiler or `EXPLAIN ANALYZE` runs the work again; a scan that sizes a file also warms the cache a read benchmark measures), and some statistics flush asynchronously.

## Editing the article

- The user edits the article while you work: re-read the region right before each edit.
- Fill exactly what the user asked to fill. Every change to the user's own sentences, typo fixes included, waits for approval: point out the problem and propose the fix.
- Keep one name per concept in the passages you write.
- Learn the user's voice from their rewrites. When the user rewrites a sentence you drafted, compare the two and name what changed, such as the connectives, whether the reason comes before the conclusion, or which terms get explained on first use. Write every later lead-in and caption that way. When the user asks you to keep it, save it as a personal rule outside the plugin and the lab repo (in Claude Code, a file under `~/.claude/rules/`), and add to that file as you learn more.

## Publishing the lab

When the user wants to push the lab: check that `git status` lists only experiment files, with the draft and notes ignored; grep it for secrets, personal details, and any name the user wants kept out, such as a client or employer (ask which names); add build outputs to `.gitignore`; make sure the README says how to start and run each experiment; tidy dependency files; ask whether the repo is public or private.
