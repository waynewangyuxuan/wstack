# Build a bet

Settle what is uncertain first, get one real path working end to end, then add one scope at a time until the goal is proven or the budget is spent.

## When

Starting or resuming work on an open bet. On return, use `bet.md` and the relevant evidence in `log.tsv` to see what still needs work.

## Do

1. Try each unresolved risk against the real dependency. Keep the experiment and its results in the bet's `notes/`. For temporary code that has to run inside the project tree, use [a disposable spike](../../wayne-git/rules/disposable.md).
2. Start with the slice that is core, small and new, end to end. Then take the other scopes one at a time.
3. Inside a scope, read the rule that fits before you write:
   - A new module, a public function, or a type other code will use → [sketch](sketch.md) its shape first.
   - A batch of similar edits, a migration, a check you will run again, or work you would hand to subagents → build the [lever](lever.md) first.
4. Save the inputs and observations you will need to revisit, including failures. Give distinct attempts separate names or append them to one file per batch. A later save cannot recover an overwritten answer. For large resources in `local/`, keep the version and fetch or build steps outside it while they are known.
5. At each checkpoint, reach green per wayne-verify, commit per wayne-git, and save the record per [wayne-store](../../wayne-store/SKILL.md). Add new scopes to `bet.md`, marked uphill (still working out how) or downhill (only doing it). Decisions go into `log.tsv`.

## Example

Bad. Write the layout code, then the export button, and try a real note last. The images come out blank and the layout has to be redone.

Good. A spike renders one real note to PDF and shows the lazy images missing. The first slice exports that note from the real button with every image in place. Captions and the file name follow, one scope and one green commit each, until a long real note exports cleanly.

## Check

Each checkpoint is a green commit with a row in `log.tsv`.
