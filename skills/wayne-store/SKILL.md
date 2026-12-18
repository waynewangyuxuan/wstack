---
name: wayne-store
description: Where a project's private working files live and how they are saved. Each repo keeps its ideas, bets, debates, steering and verification in .wayne/, and one script mirrors that folder to a private repo with history. Use before reading .wayne/ for the first time in a session, after changing it, and when a repo seems to have none.
---

# Wayne store

A project's working files live in `.wayne/`. Usually `scripts/store` keeps it out of the team's Git through `.git/info/exclude` and mirrors the records to a private Git repo at `~/wayne-store/<owner>-<repo>/`. Projects that track `.wayne/` themselves use project Git. Check the destination before putting material there.

## What lives there

- `ideas/`: possible bets, one file each. Belongs to [wayne-idea](../wayne-idea/SKILL.md).
- `bets/<NNNN>-<name>/`: one folder per bet. Belongs to [wayne-bet](../wayne-bet/SKILL.md).
- `debates/<NNNN>-<name>/`: one folder per debate. Belongs to [wayne-debate](../wayne-debate/SKILL.md).
- `steering/`: what every bet reads when it opens. `product.md` holds project context. `baseline.md` holds what past bets took against their budget and how they failed. Both stay short.
- `verify/`: how to run the app and prove it works. Belongs to [wayne-verify](../wayne-verify/SKILL.md).

Nothing else goes in `.wayne/`.

## What stays on this machine

The mirror skips every directory named `local/`. Use it for things too costly to keep in Git, such as model weights, large datasets, compiled apps or a huge collection of generated files. Keep caches, installed dependencies, browser profiles and running instances there too. A bet can use its own `local/`, a verification run can use `verify/runs/<run>/local/`, and shared setup can use `verify/local/`.

Ordinary working files, including small raw results, belong in the bet's `notes/`. Save them as they are. Keep versions, sources and recovery scripts outside `local/`. Check what is allowed in the destination. Keep credentials and unauthorized material out of both histories.

## Project context

Keep `.wayne/steering/product.md` to about one page. Start with the product's intent. Record only confirmed constraints that change how future bets are built or checked. These can include architectural boundaries, compatibility promises, shared conventions and the direction of a migration. Point to the guidance, code or history behind each constraint.

Example. “New exports read the document model. Only v1 clients still use the DOM exporter (`docs/export-v2.md`).”

Keep the decision index on that page. Run and check commands belong in `.wayne/verify/recipe.md`.

## The store script

Run `scripts/store` (relative to this skill) from the checkout. It refreshes real files under `.wayne/` and saves local changes to the project's private Git history. It needs Python 3.9+, Git and rsync on macOS or Linux.

- **Before reading in a fresh checkout, resuming or relying on another bet's progress**, refresh here. A workspace has the last copy it synced.
- **After changing records**, pass what happened as the message, e.g. `scripts/store "verify export-pdf"`.

All worktrees on this machine share one store lock during sync. [Opening a bet](../wayne-bet/rules/open.md) refreshes and claims its sources under that lock. Keep one writer per bet. A remote backs up the store, but the local lock cannot coordinate simultaneous claims on different machines.

In a repo that commits `.wayne/` itself, the store skips mirroring. Check that project Git ignores `.wayne/**/local/` and inspect the staged paths. The bet command checks local worktrees and unmerged branches. Read progress in the owning checkout and commit records with the project.

If a save fails, name the failure. Keep independent work local and stop anything that needs a fresh claim or a shared result. A merge conflict leaves the local edit and the other version intact. Preserve the edit separately, compare the named paths against the store, sync the agreed base and reapply the resolution. Retry the save and check it from another workspace. Never force one copy over the other.
