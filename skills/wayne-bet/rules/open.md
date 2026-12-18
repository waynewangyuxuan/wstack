# Place and open a bet

## When

Starting a new goal from a request or one or more ideas that share a single proof.

## Do

1. [Check for an existing bet](../SKILL.md). Start a new goal in a free checkout on a named branch. If another bet must continue here, [prepare a sibling worktree](../../wayne-git/rules/worktree.md) first.
2. Pick the source. For each idea, check `git log --oneline <its commit>..HEAD` and the files it concerns. Recheck the idea if they moved a lot.
3. In the target checkout run `scripts/bet open <name> "<goal>" "<budget>" [<idea> ...]` (script relative to wayne-bet). Use lowercase words joined by dashes for names. Omit the final arguments for a direct request. The command claims the workspace and ideas, assigns the number and prints the new folder. On failure check `scripts/bet list` and resolve ownership. Never allocate a number or move ideas by hand.
4. Read `steering/product.md` and `steering/baseline.md` if present. Start a missing product page with what the project guidance and code confirm. Use the baseline to list likely failures. Check the verification recipe per [drift](../../wayne-verify/rules/drift.md).
5. Complete the generated `bet.md`. Baseline is how the user handles this today. Record dependencies in Context. For each risk decide how to handle it now or what to cut. Mark optional scopes with `~`.
6. Append decisions, checkpoints, reversals and blockers to the generated `log.tsv`. Give a commit, path or command as evidence. For a direct request, create `notes/` on the first working file. Save per [wayne-store](../../wayne-store/SKILL.md).
7. Tell the user the budget as you read it. Bundle any product questions the bet depends on, each with a default. Go on with the defaults unless the budget says to wait.

Within a bet, use parallel lanes only when the user asks for them. Split by user-visible feature. Each lane owns its files, proof and evidence. Isolate worktrees, data and ports. If two lanes need to edit the same file, settle the shared contract first.

## Example

To take an existing idea named `export-pdf`, run this in its workspace. The final argument claims that idea. Its original text stays in `notes/from-export-pdf.md` after close.

```sh
scripts/bet open export-pdf "The user can export a note with all its images as a PDF." "No rush. Show me when it works." export-pdf
```

Fill in the parts that need judgment.

```
Baseline: Users screenshot notes by hand.
No-gos: No custom page layouts. No batch export.
Context:
- Image order must match the preview (preview/blocks.ts) even when it
  differs from upload order (storage/images.ts).

Rabbit holes:
- Images load lazily, so a PDF may capture placeholders. Wait for every
  image before rendering.
- Very long notes are out of scope. Export one note at a time.

Scopes:
- render-pdf: downhill
- ~export-button-shortcut
```

## Check

Before the first implementation edit, the workspace owns the open bet, its goal is observable and each risk has a decision. Keep `status: open` and Outcome empty until close. The only final states are `done` and `dropped`.
