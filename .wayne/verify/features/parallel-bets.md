# Concurrent bets

A project can keep three or four independent goals moving in separate workspaces without losing the record of any goal.

## Sub-features

- Open a bet and claim source ideas once.
- Refresh progress and find the owning workspace.
- Keep conflicting edits recoverable.

## How to get to it

Use Wayne mode for the request, or run `scripts/bet list` and `scripts/bet open` from wayne-bet in a project checkout. Use `scripts/store` from wayne-store to save and refresh.

## Driving it

Run the following with `python3 -B .wayne/verify/scripts/test_parallel.py -v` followed by the named case. Each starts a clean fixture.

- `Worktrees.test_four_open_save_and_resume` opens four bets, logs progress and reads all four logs back from each checkout.
- `Worktrees.test_one_winner_for_a_shared_idea` starts four claims. Expect one winner, one copy of the source and three refusals.
- `Worktrees.test_conflict_keeps_both_versions` edits a single line from two worktrees. Expect a nonzero result, two intact versions and a successful resolution.
- `Worktrees.test_tracked_project_allocates_across_live_worktrees` checks a project that commits its own records. All four bets must be discoverable without a private mirror.

## Gotchas

These cases drive real CLI processes, not language models. Project routing and how an agent explains its choices need a conversation test. The four writers share one local Git repository. Testing a bare remote does not establish cross-machine locking.
