# One workspace for a concurrent goal

## When

An independent goal must start while another bet is still open, or its worktree may be ready to retire. Keep scopes that need one proof together.

## Start

1. Check `git worktree list` and [open bets](../../wayne-bet/SKILL.md). Reuse the matching workspace after handoff. Keep the current checkout and its uncommitted work in place.
2. Use the host's worktree support when it owns the checkout. For a local Git workspace, create a sibling with `git worktree add -b <branch> <path> <base>`. Follow project naming. Start independent work from the intended integration branch. Use a dependency's commit only when needed and record the shared contract and proof in Context.
3. In that directory, confirm the branch and base, [refresh records](../../wayne-store/SKILL.md) and [open the bet](../../wayne-bet/rules/open.md). Keep ports, test data and caches separate. Report the path and who is working there. If no worker has started, say so.

## Finish

After the outcome is saved, confirm the work has been delivered or explicitly dropped, nobody still uses the checkout and no dependent bet needs it. Check `git status --short --branch` and inspect ignored files, including `.wayne/**/local/`, for anything that cannot be rebuilt. A clean Git status alone cannot prove that the workspace is disposable.

Keep the main checkout. Leave a linked worktree in place if any work or ownership is uncertain. Retire a host-managed worktree through its host. For an approved disposable Git worktree, run `git worktree remove <path>` from another checkout and verify the remaining list. Never force removal or delete the branch as a side effect.
