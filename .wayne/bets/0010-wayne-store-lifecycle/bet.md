---
status: done
from: [user-request]
repo: https://github.com/waynewangyuxuan/wstack.git
branch: wayne-store-lifecycle
commit: acad1cf7dfc0
opened: 2026-12-18
budget: "No rush. Open the bet now. Discuss what to keep and how to recover it with Wayne before choosing a design or changing behavior."
---
# wayne-store-lifecycle

Goal: A reader in a fresh workspace can revisit a closed bet, understand the decision it was meant to inform and recover the work behind it. Closing stays lightweight.
Baseline: The store skips every local/ directory. The close rules remove notes/. In 0009 the reusable cases survived, but much of the reasoning, scripts and original results stayed in one checkout.
No-gos: Leave 0009 and its materials untouched. Keep private evidence and credentials out of project history. No automatic migration of existing local/ directories.
Context:
- Wayne's priority is the cost of keeping large artifacts in Git. Use model weights, large datasets and compiled app builds as examples for local/. Defer the separate private archive question.
- 0009-wstack-eval remains open on its own branch. Its working summary at c500c3b asks which tasks Wayne can delegate under a constrained model choice. That bet owns the trials. This one owns how their evidence survives.
- Leave ordinary notes and scripts as written. Add a short narrative and index in summary.md with a recovery table for experiments and omitted materials.
- Wayne's close question adds a second reader. A maintainer who has never opened the bet must be able to use the useful part through the project's own tools. Reconsider the affected organization under Always Day One.
- The [alternatives](../../debates/0003-bet-work-history/brainstorm.md), [debate](../../debates/0003-bet-work-history/summary.md) and [recovery checks](../../debates/0003-bet-work-history/checks.md) inform the choice.
- Most projects use a private store. wstack tracks .wayne/ in project Git. Check wayne-bet, wayne-git and wayne-store together. Verify what a fresh reader can actually recover in each case.

Rabbit holes:
- A model answer is the output of one prompt. Treat a small text reply like other working notes. Assess a large batch by its overall cost in Git.
- Keep the recovery method outside local/. Check that a reader can locate the exact model revision, fetch the dataset version or rebuild the app from a pinned commit. Flag any original artifact that a rebuild cannot replace.

Scopes:
- Preserve ordinary working material in the existing record and document recovery (downhill).
- Audit prior closes and integrate a recurring task where maintainers will find it (downhill).
- Check from a fresh workspace that the working notes and recovery steps travel without the large artifacts (downhill).

Outcome:
- A fresh reader can start at [summary.md](summary.md), find original material and run the recovery checks. Maintainers can check links or repeat the store test without this bet.
- Left 0009, older records and installed skills alone. No new mirror, automatic cleanup or numeric size cutoff. A rebuild cannot reproduce an earlier model answer.
- Repeated work belongs at the project's normal entry point. Keeping the rough experiment alongside the decision lets a later reader audit what happened.
