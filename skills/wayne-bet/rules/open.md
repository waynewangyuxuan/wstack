# Place and open a bet

A bet starts from what the user wants and what is known now, writes down the goal and the budget, and names the traps before any code.

## When

Starting a bet from one or more ideas, or from a request made on the spot.

## Do

1. Pick the source. One idea, several ideas that share one goal, or a new request. For an idea, check its drift first: `git log --oneline <its commit>..HEAD` and the files it concerns. Recheck the idea if they moved a lot.
2. Create `.wayne/bets/<NNNN>-<name>/`, numbering after the highest existing bet. Move the chosen idea files into it as `notes/from-<idea>.md`, so they leave `ideas/`.
3. Read `steering/product.md` and `steering/baseline.md` if present. If `product.md` is missing, start it with what you can confirm from project guidance and the code you need for this goal. Use the baseline to list likely failures. Check the verification recipe against the code per wayne-verify's drift rule.
4. Write `bet.md` in the format below. The goal names what you will look at to see it working. The budget is the line you read from how the user asked. Baseline is how the user handles this today, the bar the result must beat. Each rabbit hole says how it is handled: patched with a decision now, declared out of scope, or cut.
5. Start `log.tsv` with the header `ts	decision	why	evidence	result`. One row per decision: a fork chosen, a checkpoint verified, a pivot or revert, a blocker. Evidence is a pointer such as a commit, a path or a command, never prose. Then save per [wayne-store](../../wayne-store/SKILL.md).
6. In one message, tell the user the budget as you read it and ask every product question the bet depends on, each with a default. Go on with the defaults unless the budget says to wait.
7. Parallel lanes only when the user asks for them. Split by user-visible feature, not by layer. Each lane owns its files, its proof and the evidence it returns. Remove shared state between lanes first: separate worktrees, data and ports. Two lanes editing one file means the shared contract lands first; serialize writes only where one writer is a real requirement.

## Format

```
---
status: open
from: [export-pdf]
repo: git@github.com:acme/notes.git
branch: export-pdf
commit: 3f2a91c
opened: 2026-10-26
budget: No rush. Show the user when it is done.
---
# export-pdf

Goal: The user can export a note with its images as a PDF, and we can see the
file open with every image in place.
Baseline: Users screenshot notes by hand.
No-gos: No custom page layouts. No batch export.
Context:
- Image order must match the preview (preview/blocks.ts) even when it
  differs from upload order (storage/images.ts).

Rabbit holes:
- Images load lazily, so a PDF may capture placeholders. Patch: wait for every
  image before rendering.
- Very long notes. Out of scope; one note per export.

Scopes:
- render-pdf: downhill
- ~export-button-shortcut

Outcome:
```

`status` is `open`, `done` or `dropped`. A `~` marks a scope that is nice to have. Context can start empty. Outcome stays empty until close.

## Check

`bet.md` has a goal with something observable, a budget, and a handling for each rabbit hole before the first non-spike commit.
