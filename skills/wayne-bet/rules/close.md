# Close a bet

A future reader should be able to follow the work. The next person doing the same task should be able to use what it taught us without opening the bet.

## When

The goal is proven or the budget is spent. Check the original goal against the evidence, including any later corrections. A pilot can be a checkpoint while the bet stays open.

## What belongs in the project?

Review the work in a separate pass, ideally with a fresh subagent given `bet.md`, `log.tsv` and the diff. Look through the notes, experiments and commands that actually worked, including anything easy to miss outside the diff.

1. Name a concrete task someone will do again. Look for reusable logic, an explanation worth keeping near the code, or a script or check you had to recreate. Leave one-off material in `notes/`. A bet can have nothing to integrate.
2. Find how the project handles that task today. Apply [Always Day One](../../wayne-code/rules/day-one.md). If both needs had been known at the start, where would they live? Bring the useful part up to the project's standards there. Reshape the affected tools or directories when needed, combining overlap and updating callers, docs and tests together. Keep unrelated areas alone. For checks, follow [wayne-verify](../../wayne-verify/rules/adopt.md).
3. Use the normal project entry point without the bet's files or the author's private setup. Check the new use and any existing use you changed. Record the destination, command and result in `log.tsv`, or briefly say why nothing needed integrating.

Example. A scratch script retries failed imports. The project already has an importer. Share its parser and add retry to the existing command, then run both a normal import and a retry. The original experiment can stay in the bet. No project code imports it.

## What stays with the bet?

Keep working notes, source ideas and small results in their original form. Preserve useful evidence from [disposable project files](../../wayne-git/rules/disposable.md) before removing them. Leave bulky resources in [local/](../../wayne-store/SKILL.md) as needed. Keep recovery steps outside it. Check recovery before any cleanup. Flag the only copy of an irreplaceable input and leave it intact.

Write `summary.md` for someone returning months later. A small fix can take a few sentences.

- Tell the reader what decision or problem started the work, what changed the answer, the outcome and any limits.
- Link from the questions they might ask to the original notes, evidence and maintained tools. Mention what was integrated and why. Leave the files where they are.
- For experiments or omitted materials, include a recovery table. Group related files. Give the purpose, original location or version, and the exact command, prompt or source to use. Distinguish retrieving an original, producing a new result and a gap that cannot be filled.

| Material | What to keep or run | What comes back |
|---|---|---|
| Large model in `local/` | Run `python3 notes/fetch.py` with the revision and checksum pinned in the script | The same weights while the source is available |
| Trial answers | See `notes/replies.jsonl` and `notes/prompt.md` | The file preserves the originals. Rerunning gives new answers. |

## Finish

1. From a fresh reader's perspective, follow the important links and try the recovery steps without relying on the old checkout. Name unavailable inputs. A commit on a discarded branch alone is insufficient.
2. Update touched [feature entries](../../wayne-verify/rules/features.md). Put only confirmed constraints and decisions future bets must respect in `steering/product.md`. Give each decision a number, date, short title, status and link to its PR or commit. Mark reversed decisions superseded and point to their replacements. Add one line to `steering/baseline.md` on budget, user involvement and the main pitfall. Carry the team's reasoning into the PR.
3. In `bet.md`, write what the user can do now, what was cut and what was learned under Outcome. Set `status: done` for a proven goal or `status: dropped` for an exhausted budget. Reshape any further work on a dropped goal as a new idea or bet. Leave other bets and queued ideas intact. Retire only ideas fulfilled or withdrawn. Save per [wayne-store](../../wayne-store/SKILL.md).
4. Run `scripts/check-disposable` from wayne-git. Check that it exits cleanly and the saved record contains the summary and supporting files. Check whether to [keep the worktree](../../wayne-git/rules/worktree.md). Hand the outcome and remaining dependencies back to wayne-mode.
