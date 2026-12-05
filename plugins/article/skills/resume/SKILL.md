---
name: resume
description: Rewrite resume bullets so real work reads as strong as it is, using evidence-first packaging (baselines, scale, mechanism, bold numbers) without inventing anything. Use when writing, rewriting, reviewing or tightening resume bullets, project entries or a resume summary, when tailoring a resume to a job description, or when comparing the user's resume with someone else's.
---

# Resume packaging

Recruiters skim. They rarely judge technical difficulty; they judge **evidence**: what was built, for whom, at what scale, and how much it improved against what. A simple task with evidence beats a hard task described vaguely. Packaging means surfacing evidence that already exists, never manufacturing it.

Reply in the user's language; write the resume text in the resume's language.

## Steps

1. **Collect the facts.** Read the user's career database first if one exists (a single file collecting every role's facts and bullet variants), then the bullet being rewritten. When the user gives a target job description, first pick the experiences, projects and keywords from the database that match it, and decide what to lead with before rewriting. For each bullet, list what you know and what is missing from the evidence checklist below. Done when every checklist slot is either filled from a source or written down as a question.
2. **Ask for the missing evidence.** Ask the user the open questions in one message (what the metric measures, the eval set, the baseline, users, scale). A slot the user cannot fill stays empty; the bullet is written without it.
3. **Rewrite** each bullet with the evidence checklist and the techniques below.
4. **Run the honesty check** on every rewritten bullet. Raise each flag to the user in one line and let them decide; record their decision next to the bullet in the database.
5. **Fit the space.** Keep the page count; a bullet whose last line holds one or two words gets tightened until it ends on a fuller line. Done when every bullet passes the checklist, the honesty check, and the layout.
6. **Record** the final wording, and any new fact the user supplied, in the career database, following its layout below.

## Career database layout

Keep the database's existing sections; add to them rather than inventing a new layout. Each experience or project holds, in this order:

- **Facts**: dates, role, stack, scale, and the user's own account of how it worked.
- **Bullet variants**: one line each, labelled by angle or by resume version (`Full`, `Short`, `<target role> version (current, YYYY-MM-DD)`), in every language the user's resumes use.
- **Decisions**: a dated line beside the bullet it concerns, recording a wording the user chose against a flag (and what actually happened).

Claims that were retired or found wrong go in the database's consistency section (one line each: the old wording, why it is retired, which versions still carry it), never deleted silently.

## Evidence checklist

Every bullet should answer as many of these as the facts allow:

- **Action**: a strong past-tense verb for finished work (*Designed, Built, Owned, Found, Cut*); present progressive (*Building*) for ongoing work.
- **Mechanism**: how it works, in concrete nouns a peer recognises (*moved filtering from the cache into the SQL query*, *batched embeddings into a vector store*), not adjectives (*robust, scalable, advanced*).
- **Result with a baseline**: from X to Y, or X vs. a Y baseline. A lone percentage ("improved accuracy by 35%") is weak because the reader cannot tell what it was measured against.
- **Scope of the measurement**: the eval set and its size ("on 200 tickets sampled from 10,000+"). This turns a number into a claim someone can check.
- **Scale and users**: who uses it and how much ("~50 requests a second for three internal teams").
- **Difficulty signal**: why it was hard, stated as a fact (in another team's code, against adversarial test data, from scratch without a framework).

## Techniques

- **Bold the key numbers** so a skimming reader lands on them first. Costs no space.
- **Pipeline arrows** compress a multi-stage system into one readable line: *ingest → classify → retrieve → route → report*.
- **Name the components and give each a role** ("a Planner that splits the request and a Verifier that rejects unsupported answers"); named parts read as architecture, not as a script.
- **Count what you found or handled**: "surfaced 40+ data-quality issues", "found two security vulnerabilities".
- **Show engineering judgement**: guardrails, fallbacks, read-only modes, uncertainty flagging, human-in-the-loop. These read as maturity, not as limits.
- **Honest status words keep the claim strong and safe**: *designed to*, *internal beta*, *under review*, *in development*.
- **Project sub-headers with a tech-stack line** (`Python · LangGraph · MCP`) map skills to evidence; use them when the format has room, since each costs a line.
- **One idea per bullet**, two lines where possible, three at most.
- **Vary the opening verbs**: bullets under the same job or project, and adjacent bullets anywhere, start with different verbs.

## Honesty check

Every claim must survive the follow-up question an interviewer would ask about it. Flag, then let the user decide:

- a number with no source in the facts: leave it out and ask;
- a verb or noun stronger than what happened (an attack described but never reproduced, a customer that does not exist yet, a sole author when it was a team);
- a confidential employer, product or repo name;
- a claim an earlier version used and the user has since retired (check the database's consistency notes).
