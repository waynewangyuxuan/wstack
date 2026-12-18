---
name: wayne-git
description: How changes are recorded and delivered with git, in any repo, including ones you don't own. Use whenever you commit, mark throwaway work, or open a PR.
---

# Wayne git

Git is the history. Keep checkpoints easy to review and revert. Deliver one PR per bet and leave no throwaway work behind. Everything here uses plain git and local scripts, so it works in a team repo without asking the team to adopt anything.

## Always

1. **Commit at every checkpoint.** A checkpoint is a green state, as wayne-verify defines green, reached by a change with one reason. The only commit allowed to fail is a [marked regression test](rules/commit.md) immediately followed by its green fix. The pair makes one checkpoint.
2. **The subject says what changed.** For whom, not how. One line, no "and".
3. **Isolate disposable project files.** Temporary project spikes get their own commit with a `Disposable: <bet>` trailer and are gone before the PR. Bet notes and evidence stay with the [record](../wayne-bet/SKILL.md) in ordinary history.
4. **One bet, one PR.** Open it once wayne-verify has proven the bet's goal, and carry its evidence into the description. With squash merge, the PR description is the permanent record of why.
5. **Never rewrite shared history.** No force-push to a branch someone else uses.

## Read when

| When | Read |
|---|---|
| A second goal needs its own checkout, or a bet's worktree may be ready to remove | [worktrees](rules/worktree.md) |
| About to commit; unsure whether this is a checkpoint; writing a message | [commit](rules/commit.md) |
| Deciding what belongs in the project tree temporarily, closing a bet or preparing a PR | [disposable](rules/disposable.md) |
| Opening or updating a PR | [pr](rules/pr.md) |
