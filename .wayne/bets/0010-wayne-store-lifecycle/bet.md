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
No-gos: Leave 0009 and its draft untouched. Keep private evidence and credentials out of project history. No implementation before the design discussion.
Context:
- 0009-wstack-eval (wstack-eval at a50a47d) is an example. The question behind the trials was which tasks Wayne could delegate if the choice of model were constrained, and where he would still need to check the work himself.
- Could we leave notes and scripts as written and only add a summary.md at close? Try judging a short narrative and index by whether a reader can find each experiment's materials. A recovery table could name the script, prompt or source for each group, especially anything removed.
- Should small files in local/ have Git history during the bet? Where would it live? Most projects use a private store. wstack tracks .wayne/ in project Git. Check wayne-bet, wayne-git and wayne-store together.

Rabbit holes:
- Repeating a run can produce a different answer. Distinguish original evidence from inputs that can be fetched again.
- Size and sensitivity vary independently. Use small, non-sensitive examples to discuss what belongs in history before changing any exclusions.

Scopes:
- Agree with Wayne on what should survive a lost checkout and how much work closing should take (uphill).
- Check the agreed approach from a fresh workspace, including what should stay private (uphill).

Outcome:
