---
name: wayne-debate
description: Put one decision the user is torn about, a product idea or a major technical choice, to a red-blue debate between two models from different vendors, swap their sides for a second round, and summarize what survived. Use when the user wants to brainstorm or stress-test a decision, or asks for a debate.
---

# Wayne debate

A debate puts one motion to two models from different vendors. Blue argues for it, red against. The second round swaps the sides, so each model argues both, and what holds up in both rounds is not one model's taste. The models are called through [wayne-models](../wayne-models/SKILL.md).

## Each debate keeps a folder

A debate lives in `.wayne/debates/<NNNN>-<name>/`, numbered after the highest one. It holds `motion.md`, the eight transcripts and `summary.md`, and any other material the debate gathers. Save it per [wayne-store](../wayne-store/SKILL.md). What rests on a debate points to its folder.

Example. During export-pdf, a debate on rendering on the client or the server becomes `debates/0002-render-side/`. The bet's `log.tsv` row for that choice cites `debates/0002-render-side/summary.md` as evidence.

## The motion is one claim the user can decide

The user brings a question they are torn about. Turn it into one claim that blue can defend and red can attack, with the context and the criteria the user decides by, in `motion.md`. If the user gave no criteria, ask for them.

Example. "要不要自己做同步？" → "Notes sync through our own server instead of iCloud." Criteria: ships within two months, works offline, adds no on-call. Context: a team of two, iOS only today, Android next year.

## Judge by what survives the swap

A point weighs more when both models made it from the same side, and when it still stood after the rebuttal in both rounds. A point that one model made from one side only is that model's view.

Example. Both reds said iCloud cannot reach Android, and both blues conceded it in rebuttal. That decides more than codex's lone claim, as blue, that our own server costs $2,000 a month.

## Debaters bring evidence

Each debater searches the web and cites a source for each fact. A claim without a source counts as reasoning, not fact.

## Run it

The debaters are claude and codex unless the user names others. Every call uses `--effort high`. In each round both sides open, then each rebuts the other's opening. Run the four openings of both rounds at once, then the four rebuttals.

- An opening gets the motion and its side, and makes the strongest case it can.
- A rebuttal gets the motion, its side, its own opening and the other side's opening, and answers the other side point by point.

Each answer goes to `r<round>-<side>-<model>-<open|rebut>.md` in the debate's folder, such as `r2-red-claude-rebut.md`.

## The summary

claude writes it unless the user names another model, with `--read` on the debate's folder and `--timeout 300`. Its answer is saved as `summary.md`. It follows [wayne-language](../wayne-language/SKILL.md), so the summarizing model gets that skill's text too. One page:

- the lean and how sure, in one line
- the points that survived both rounds, each with its source
- where a model's view changed with its side
- the questions only the user can answer
