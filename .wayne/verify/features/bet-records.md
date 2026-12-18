# Bet records

A reader can recover a closed bet in a fresh checkout. A maintainer can use tools that came out of it without the bet.

## Sub-features

- `private` restores a saved experiment from a separate store.
- `tracked` keeps a project's own records usable after delivery.
- `links` catches references that work only in the author's checkout.

## How to get to it

Follow [close](../../../skills/wayne-bet/rules/close.md) and [store](../../../skills/wayne-store/SKILL.md). Run the commands below at the checkout root. Use a fresh clone for the tracked record.

## Driving it

- `private` — Run `python3 -B .wayne/verify/scripts/test_parallel.py -v Worktrees.test_recover_closed_bet_in_fresh_clones`. The original idea, attempts, script and summary must match in independent clones. The build must be absent until rebuilt, then identical.
- `tracked` — Run `scripts/check-links .wayne/bets/0010-wayne-store-lifecycle/summary.md`. Follow the links to the original experiments and the maintained checks. Expect zero errors. Follow the recovery table and verify each stated dependency.
- `links` — Run `scripts/check-links` with just the README, its targets, the skills and this command present. Expect exit 0. Run `python3 -B .wayne/verify/scripts/test_links.py -v` to check a missing file, a link outside the installed skills and a link to an existing local-only file. Each invalid example must make the command exit 1.

## Gotchas

The store test supplies the closed record. An agent decides what to keep and integrate. Inspect a real close to judge that choice. The link checker checks paths, so it cannot prove the linked content is complete or a command still works.
