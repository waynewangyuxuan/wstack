---
name: wayne-verify
description: Choose evidence for a change, run the real path and decide what is green or proven. Use when planning checks, verifying a result, setting up verification, fixing a bug or writing a test.
---

# Wayne verify

Work is done when you have run the real thing and read the real result. This skill defines green and proven; wayne-git and wayne-mode use them and never redefine them.

Use the project's tests and tools. Keep the recipe for running them and any personal checks in `.wayne/verify/`. Check [where the record is saved](../wayne-store/SKILL.md) before capturing evidence. If the [recipe](rules/recipe.md) is missing, build it before the first claim that something works.

## Always

1. **Own the loop.** You start, check and stop an instance yourself, apart from any copy the user is running, and drive the real path on real data. A step the user must do for you each time is a missing script.
2. **Green** means the repo's fast checks pass: the build, type check, lint and unit tests named in `.wayne/verify/recipe.md`, minutes not hours.
3. **Proven** means the real user path ran on real data and left evidence: the action, the resulting state, and its side effects such as files written or rows stored. A proxy, a self-report or "it compiles" is not proof.
4. **Blocked?** Prove the blocker with one direct check before acting on it. Then ask the user once for the unlock or decision. Never route around it with fakes, copies or steps handed to the user.
5. **Root cause.** Reproduce before fixing, and fix where the cause is. Two failed fixes that share a premise mean the premise is wrong.
6. **Check the decision.** Use [evidence](rules/evidence.md) on every change or review. Consider all four concerns before editing and when the scope changes. Keep required checks and add targeted verification where a real risk remains. Before closing, check the final change against the constraints you identified. Report gaps.

## Read when

| When | Read |
|---|---|
| `.wayne/verify/` is missing or its launch no longer works | [recipe](rules/recipe.md) |
| Opening a bet in a repo that has `.wayne/verify/` | [drift](rules/drift.md) |
| A bet touches a user-facing feature; closing a bet | [features](rules/features.md) |
| Something is broken and the cause is not known | [bug](rules/bug.md) |
| Writing, changing or keeping a test | [tests](rules/tests.md) |
| A check from an experiment or bet should run again | [adopt](rules/adopt.md) |
