---
name: troubleshooting
description: Troubleshoot something that doesn't work by measuring along the path it runs on, one segment at a time, until you find where it breaks. Use when the user reports that something fails, won't connect, errors out, hangs or behaves differently than expected, in any system, including ones neither of you knows well.
---

# Troubleshooting

Find where the problem disappears along the path, by measuring, not by guessing. Every claim about the cause rests on something you observed. Error messages, status lights and your own expectations are leads, not evidence.

You don't need to understand the whole system before you start. The map gets drawn while you troubleshoot, and wherever it turns out wrong, that is information too.

Reply in the user's language.

## 1. Reproduce it first

Trigger the problem yourself and pin down how to trigger it. Every later check needs that trigger as its baseline, and the same trigger is how you confirm the fix at the end.

If a step needs the user's hands, such as a desktop app you can't drive, say exactly what to do and what to report back. Move everything you can run yourself ahead of those steps.

## 2. Draw the path

- Start with the coarsest version: who is trying to talk to whom. Leave the middle blank.
- Fill in the middle from the system's own docs, such as the README or install guide. They are a map the author already drew.
- List the candidate hypotheses. Don't lock onto the first plausible one.

## 3. Find an observation point for each segment

Look for observation points in this order, from most to least reliable:

1. **The operating system.** Every program is a process, opens ports, and reads and writes files. Process lists, port and connection listings, and file access are always there, whoever wrote the software.
2. **The protocol.** If it speaks a standard protocol such as HTTP, you can talk to it directly and impersonate any client, headers included.
3. **The software's conventions.** `--help`, `doctor` or `status` subcommands, health endpoints, logs, verbose flags. Common, but check that they exist.
4. **The system's specifics.** What a field in a health response means, or when a particular message is shown. Only here do you need the docs or the source.

When the state of a segment is unclear and none of these show it, add logging and read it. Don't guess.

## 4. Narrow it down

- **Predict before you measure.** Before each check, say what the result should be if your map is right. A check without a prediction teaches you little.
- **Bisect.** Prefer checks that are cheap and cut the remaining possibilities roughly in half. One check that proves the request never left the client clears the whole far side of the path at once.
- **Treat error messages as leads.** Find out under what condition the message is shown. Many messages are catch-all buckets that only say "it failed", not why. Read the source that produces it when you can.
- **Say what each check proved and what it didn't.** A test that passed with your own certificate, your own client or your own config does not prove the real client will pass.

## 5. Know when to doubt the map

Stop following the path and go back to your map when:

- **A prediction misses.** That is the map telling you where it's wrong.
- **Two measurements contradict each other.** Under your map they can't both be true, so one of them doesn't mean what you think. Ask what it actually reports. It may belong to a different path.
- **A fix that should work changes nothing at all.** A fix aimed at the right place usually changes something, even if it doesn't solve everything: a different error, or getting stuck one step later. No change at all suggests you're working off the path.
- **You keep checking but the suspects don't shrink.** Every segment passes and the whole still fails, so the map is missing a segment.

When you can't observe a segment directly, use the closest indirect evidence and remember it is weaker. "No connection seen" is weaker than "connection refused".

## 6. Fix and verify

- **Trust new pieces least.** Anything you just wrote or added has no evidence behind it yet. Test it on its own before putting it into the full path, so that if the end-to-end run fails, only the parts you couldn't test remain as suspects.
- **Run cheap local checks before expensive end-to-end ones**, especially when the end-to-end run needs the user's hands or gives vague errors.
- **Revert what a refuted hypothesis motivated.** A change that "might help" but didn't is not a fix. If you can't revert it yourself, such as a system setting, tell the user what to undo.
- **Confirm with the original trigger.** The fix is done when the reproduction from step 1 now passes. A passing unit test or a different scenario is not the same.
- **Watch for the next problem.** Fixing one break often lets the flow reach the next one. Treat it as a new round, not a failure of the fix.

## Shared environments

If someone else, another session or another process, is changing the same system while you measure, predictions stop meaning anything: you can't tell a wrong map from a changed state. Agree on who owns which part before you continue, and don't restart things another party is relying on.

## Reply

Load the `develop:top-down` skill before you write the reply, and follow its top-down shape: the smallest complete answer first, details only when the user asks, one level at a time.

The first reply covers only the top level:

1. **Where it broke and why**, in a sentence or two, in words the user already knows.
2. **The fix and how you confirmed it**, tied to the original reproduction.
3. **Anything left for the user**: changes that should be undone, and anything you could not verify.

Leave the full path of checks, the refuted hypotheses and the commands for the next level. End with one line naming what they could dig into, such as how a segment was measured or why a hypothesis was ruled out.

While the troubleshooting is still in progress, the same rule applies to progress updates: say where the suspects stand now, not every check you ran.
