# Show recent work across open bets

## When

The user asks what is open or which bets have moved recently.

## Do

1. Run `scripts/bet list` from [wayne-bet](../../wayne-bet/SKILL.md). It reads local records without switching workspaces. Use the owning checkout for each log. Flag unknown paths or records you could not refresh.
2. Take the later of the last substantive log entry and the last commit for that goal. Use either source when the other is unavailable.
   - In `log.tsv`, count a decision, verification result or newly identified blocker. Ignore routine saves.
   - In Git, use the branch from `bet.md` if it still contains the opening commit. Inspect `git log --first-parent --no-merges --date=short-local --format='%ad %h %s' <commit>..<branch>`. Skip inherited history, branch syncs and unrelated changes.
3. Show **Active** bets first, with the latest work and its date. Work dated today or either of the previous two local calendar days counts as active. Give older **Inactive** bets one line each, including any known blocker.
4. If neither source shows work, say “no recorded activity”. Flag missing history and uncommitted edits separately. Leave the activity date unknown until there is evidence of work.

## Example

The PDF branch synced today, but its last export change was eight days ago. It stays inactive. A search bet with a verification result logged yesterday is active even without a commit.

## Check

Compute activity on each overview. Keep `bet.md` status limited to `open`, `done` or `dropped`. Recent activity alone cannot establish that an agent is running. Age alone never closes a bet or removes its worktree.
