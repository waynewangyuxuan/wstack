---
status: open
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
No-gos: Leave 0009 and its materials untouched. Keep private evidence and credentials out of project history. Agree on the design with Wayne before implementation.
Context:
- Wayne's priority is the cost of keeping large artifacts in Git. Use model weights, large datasets and compiled app builds as examples for local/. Defer the separate private archive question.
- 0009-wstack-eval remains open on its own branch. Its working summary at c500c3b asks which tasks Wayne can delegate under a constrained model choice. That bet owns the trials. This one owns how their evidence survives.
- Could we leave notes and scripts as written and only add a summary.md at close? Try judging a short narrative and index by whether a reader can find each experiment's materials. A recovery table could name the script, prompt or source for each group, especially anything removed.
- The [alternatives](../../debates/0003-bet-work-history/brainstorm.md), [debate](../../debates/0003-bet-work-history/summary.md) and [recovery checks](../../debates/0003-bet-work-history/checks.md) inform the choice. No policy adopted yet.
- Most projects use a private store. wstack tracks .wayne/ in project Git. Check wayne-bet, wayne-git and wayne-store together. Verify what a fresh reader can actually recover in each case.

Rabbit holes:
- A model answer is the output of one prompt. Treat a small text reply like other working notes. Assess a large batch by its overall cost in Git.
- Keep the recovery method outside local/. Check that a reader can locate the exact model revision, fetch the dataset version or rebuild the app from a pinned commit. Flag any original artifact that a rebuild cannot replace.

Scopes:
- Agree with Wayne on what should survive a lost checkout and how much work closing should take (uphill).
- Check from a fresh workspace that the working notes and recovery steps travel without the large artifacts (uphill).

Outcome:
