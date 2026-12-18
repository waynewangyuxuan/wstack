---
name: wayne-bet
description: Run one bet from start to close. Turn ideas, or a new request, into a bet with a goal and a budget, settle risks first, build in proven checkpoints, stop when the budget is spent, and package what was learned. Use whenever starting or running a piece of work with a goal.
---

# Wayne bet

A bet is one run of agent work toward one goal. It opens with a goal you can see working and a budget, and closes when the goal is proven or the budget is spent. Keep work that needs one end-to-end proof together as scopes, even across several layers. Split only when each bet has a useful outcome and its own criteria for closing.

Example. `export-pdf`: the user can export a note with its images as a PDF, and we can see the file open with every image in place. It closes once a real note exports that way, even if the keyboard shortcut is not built.

## Budget

The budget is one line saying how the user takes part in this bet and how urgent it is. It governs what the bet asks of them: how often it asks, how often it stops and waits, and how much it hands them to read. Agent effort is cheap by comparison, so spend it to save the user's attention: run the check instead of asking, and hand over a result they can read in five minutes.

Read the line from how the user asks, and say it back when the bet opens so they can correct it.

- "The demo is at three and export is broken." → `Urgent. The user is waiting.` Make the smallest change that proves the goal. Take the default at every open point and don't stop to ask.
- "Add PDF export." → `No rush. Show the user when it is done.` Prove more, and try a second approach when the first is shaky. Take defaults, log them, and show everything once at the end.
- "Let's rework the export flow. Show me before you build." → `The user decides each design.` Show each design and wait before building on it.

A real limit of money or time goes into the line as a number: `No rush, at most $60 of model runs.`

The budget is spent when reaching the goal would take more of the user than the line says: the urgent fix turns out to need a library swap, or the $60 is gone. Stop there and tell them what it needs. If they don't give it, close the bet as dropped.

## One bet per workspace

The main checkout and each linked worktree are separate workspaces. An open bet keeps its workspace until it closes, even when inactive. Switching branches in the same directory does not free it.

Run `scripts/bet list` from the project to see each open bet, branch, workspace and goal. Paths to scripts are relative to this skill. Match the request to that list before opening or resuming. If the path is unknown, the branch has changed or another agent is working there, resolve ownership before editing.

- During export-pdf, "Export the captions too." → a scope of this bet. It serves the goal.
- During export-pdf, "Dark mode would be nice." Or you notice the image cache never empties. → an idea each, per [wayne-idea](../wayne-idea/SKILL.md). The bet goes on.
- During export-pdf, "Start tag search while the export is underway." → a separate bet in its own worktree. Leave the export in place.

Refresh the target checkout per [wayne-store](../wayne-store/SKILL.md) before reading its records. Open new bets through the [open rule](rules/open.md). Read only the current bet in detail unless asked for a [project overview](../wayne-mode/rules/project.md).

## What stays with a bet

Under `.wayne/bets/<NNNN>-<name>/`, keep the goal and outcome in `bet.md` and decisions in `log.tsv`. Use `notes/` freely from the first experiment. Keep rough notes, prompts, scripts, small inputs and original results as written. Save them as you go. Put bulky or machine-specific material in [local/](../wayne-store/SKILL.md) and keep the means to get it back in the record.

At [close](rules/close.md), integrate useful work into the project and write a short `summary.md` to guide a future reader through the originals. Read past summaries and notes only when a question calls for them.

## Bet context

Use a few lines under `Context` in `bet.md` for constraints someone needs to finish this goal. Name the paths that must agree even if they share no code. Point out deliberate differences and where to check. Update or remove a line when the facts change. Keep decisions and evidence in `log.tsv`.

For related bets, name the other bet in `Context` and say what each needs from the other. For a shared contract, identify its owner, the source both use and the check to rerun when it changes. Verify the dependency in this checkout before relying on it, even if the other bet is done.

On resuming, work in the owning checkout. Read `.wayne/steering/product.md` if present, the bet's `bet.md` and the last substantive entry in `log.tsv`. Check the diff and recheck any constraint whose source changed. If `Context` is missing, fill it as you learn.

## Read when

| When | Read |
|---|---|
| Starting a bet; picking which ideas it covers; writing `bet.md` | [open](rules/open.md) |
| Starting or resuming work on an open bet | [build](rules/build.md) |
| The goal is proven or the budget is spent | [close](rules/close.md) |
