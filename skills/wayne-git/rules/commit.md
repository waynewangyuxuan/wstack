# Commit at checkpoints

Each checkpoint has one reason to change and ends green.

## When

About to commit. Unsure whether the work so far is a checkpoint. Writing a commit message.

## Do

1. Commit only when green per wayne-verify. The marked regression test below is the sole exception.
2. One reason means the subject fits on one line without "and". If it doesn't, split the commit.
3. Keep refactors and behavior changes in separate commits. The refactor lands first, pinned by tests that pass before and after.
4. The subject says what changed and for whom, not how. Imperative, no trailing period.
5. The body, when there is one, says why. It does not restate the subject or list files.
6. Amend an unpushed commit for a correction that belongs to it. Preserve a marked regression test as its own commit.
7. If work stops with a broken tree, keep unfinished edits in the working tree and report the failure. A `wip:` subject grants no exception.
8. In a squash-merge repo, branch commits are the working record for you and later agents. The PR description is what the team keeps, per [pr](pr.md).

## Marked regression test

1. Start from green. Add only the regression test and any essential fixture, then run the checks. The new test must fail for the observed bug and everything else must pass.
2. Explain the expected and actual results in the body. End the message with `Expected-Failure: <test-id>`, using the test runner's identifier.
3. The very next commit fixes the bug. Rerun the unchanged test and all required fast checks. Keep the two commits separate. Never push or open a PR with the failing test at the tip.
4. On resuming, read `git log -1 --format='%(trailers:key=Expected-Failure,valueonly)'`. If it names a test, finish that fix before any other commit.

## Example

Good.
```
Keep showing the last report while a new one is generated
```
One behavior change, tests green.

Good, two commits.
```
Extract the retry policy shared by uploads and downloads
Retry uploads only on network errors
```
The refactor first, pinned by the existing download tests. The behavior change second.

Good. Commit the reproduction, then the fix.
```
Reproduce missing announcements in attendee totals

The list shows one announced session. The total is zero instead of one.

Expected-Failure: test_programme.Totals.test_announcement
```

```
Include announced sessions in attendee totals
```

Good.
```
Spike: call the payment sandbox end to end

Disposable: checkout-retry
```
A throwaway commit that only adds `spikes/checkout-retry/sandbox.py`, per [disposable](disposable.md).

Bad. `WIP`, `fix stuff`, `update files`. Nothing says what changed.

Bad. `Add export, refactor auth and fix README`. Three reasons in one commit.

Bad. Adding `Expected-Failure` to a change with a broken build, an unrelated failure or a half-finished implementation.

## Check

Every marked test reproduces its named failure and passes unchanged in the next commit. Every other commit is green.
