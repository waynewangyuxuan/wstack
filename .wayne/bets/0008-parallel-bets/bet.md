---
status: done
from: [user-request]
repo: https://github.com/waynewangyuxuan/wstack.git
branch: parallel-bets
commit: ed50fe8
opened: 2026-12-18
budget: Work independently. Show the four-workspace proof and any limits before installation.
---
# parallel-bets

Goal: Three or four people or agents can each open, save and resume a different bet in one project. Four simultaneous opens yield four unique numbers and owners. A second claim on an idea is refused. A conflicting save keeps both versions available.
Baseline: Two checkouts could both choose 0008, overwrite a shared line or report success after a Git lock error. The project overview already distinguishes recent work from open status.
No-gos: No automatic worktree creation or removal. No new agent scheduler. Do not change global T3 settings.
Context:
- One goal per bet, one open bet per workspace. Related scopes share a goal. Keep dependencies and their checks in bet.md.
- Keep real files under each checkout. Preserve private store history, ignored local data and existing calls to scripts/store. wstack tracks .wayne itself.
- The immediate target is linked worktrees on one machine. Distinguish local coordination from cross-machine sync.

Rabbit holes:
- Two writers racing for the same idea or checkout. Exercise the real opener from simultaneous processes.
- Merging shared records. Try a conflicting line, a deletion and independent writes against real Git repositories.
- An older checkout missing a bet. Verify discovery and resumption from a different worktree without switching the current one.

Scopes:
- keep-saves-safe: downhill
- claim-bets-once: downhill
- route-work-by-workspace: downhill
- prove-four-worktrees: downhill

Outcome:
Four simultaneous CLI writers claimed distinct goals, saved progress and restored all four logs. Concurrent claims for the same workspace or idea produced a single winner.
Kept scheduling, cross-machine locking and automatic worktree removal out of scope. Users can opt into a default mode in their provider's instructions.
Independent review uncovered four edge cases, now covered by regression tests. All 17 cases passed on two clean clones with Python 3.9 and 3.15.
