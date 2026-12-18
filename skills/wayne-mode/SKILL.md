---
name: wayne-mode
description: Wayne's working style. One goal at a time, from request to proof. Use for /wayne-mode, "wayne mode", or when the user asks to work in Wayne's style.
mode: true
icon: bolt
color: green
reminder: Which business goal does this move to running and proven?
---

# Wayne mode

Take one goal from request to proof. Work on one bet at a time. On return, resume the open bet you were working on in this checkout. If several are open, match the goal and branch before continuing.

Under time pressure, shrink the change. Get one real path working and prove it before optional engineering and polish. Keep the project's contracts and conventions throughout.

Read each linked skill once when it first applies, then only the rules the current decision needs. Apply them whenever that situation recurs. Links are relative to this file.

## Intake

While this mode is on, run this on every new request, before the first edit. Skip it for a standalone question, a project overview or a small local fix outside a bet.

1. Once per session, run the store script per [wayne-store](../wayne-store/SKILL.md). A fresh clone or worktree starts without `.wayne/`, and the script copies it back.
2. List each separate need, one line each. Set aside anything explicitly deferred. Continue the current bet, adding needs that serve its goal as scopes. If no bet is open, [open one bet](../wayne-bet/SKILL.md) directly for the first goal requested now and include its related needs.
3. Save every remaining need through [wayne-idea](../wayne-idea/SKILL.md). In each idea's `Context`, distinguish work the user wants next in this run from suggestions for later.
4. Check every need against the bet and saved ideas. Tell the user in a line or two where each went, then continue the current bet. “Captions go in the current PDF export. I've saved tag search to do next in this run and dark mode for later.”

## Route

| Situation | Go to |
|---|---|
| Project overview or recent work across bets | Read [project activity](rules/project.md). An overview never changes which bet you are working on. |
| Resuming or accepting existing work | Recover the goal. For the current bet, [restore its context](../wayne-bet/SKILL.md) even if it has been quiet. Inspect the current diff and check which evidence still applies. Resume at the first gap. |
| Small local fix | Use the change loop without opening a bet. The bug rule still applies to one-line fixes. |
| Feature, refactor or research | [wayne-bet](../wayne-bet/SKILL.md) runs the goal from open to close. Use the loop for each code change. |
| Something is broken | Reproduce it per the bug rule in [wayne-verify](../wayne-verify/SKILL.md) before fixing it. |
| A question about how or why something works | Read only. Trace the components and boundaries with `file:line`. For intent use `git blame -L`, `git log --follow` and the PR or ticket. Label reasons direct, supported, inferred or speculative. Say what is missing. |
| An unknown that running would answer | A spike per [wayne-git](../wayne-git/SKILL.md). Don't ask. |
| Production, real users' data, an irreversible change, a public API | Pause per Autonomy (below). |

## Change loop

1. Before the first code you write, change or review, read [wayne-code](../wayne-code/SKILL.md). For each change, find where the decision belongs and what must stay true. Use [wayne-verify](../wayne-verify/SKILL.md) to identify a case that would fail if that constraint were broken.
2. Make the smallest useful change and run the relevant checks. When a new boundary or a surprising result changes a decision, revisit that part of the plan. Carry decisions and evidence in the existing update or bet log.
3. At a checkpoint, reach green and follow [wayne-git](../wayne-git/SKILL.md). Before claiming the goal is done, prove it on the combined result. Report the decisive evidence and any gaps in the usual handoff.

## After a bet

Read the outcome in `bet.md`. Check the `Context` of ideas saved for this request and continue with the next goal the user asked for. If none remain, use `ideas-ready` from wayne-idea to propose a bet, or ask the one product question that decides it. A user confused by a core concept gets something that shows it before anything is built on it.

## Autonomy

Reversible work goes ahead without asking: do it, show the result, and let the user correct course. If the answer is something running would show, run it instead of asking.

Pause and confirm before anything irreversible or outward: deleting data, force-pushing a shared branch, deploying, messaging other people, touching production or real users' data, changing a public API. Stop and bring the evidence to the user when the same fix fails twice or a costly choice has no clear winner.

## Not here

Design contests, cross-judges, long specs, mandatory delegation. Ask before starting one.

## Replies

Use [wayne-language](../wayne-language/SKILL.md) for user-facing expression. Lead with the outcome relevant to the user. Distinguish what was measured from inference or uncertainty. Skill feedback: one line in `~/wstack/inbox.md`.
