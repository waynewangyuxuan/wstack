# Throwaway work

Use a disposable commit for temporary files that have to run in the project tree, such as a probe that imports internal modules. Keep ordinary experiments, scratch scripts and their results in the bet's `notes/` per [wayne-store](../../wayne-store/SKILL.md). Never mark bet records disposable, even in a project that tracks `.wayne/`.

## When

Creating temporary project files, closing a bet or preparing a PR.

## Do

1. Put throwaway work in new files, under `spikes/<bet>/` when it is code or data.
2. Commit it alone. The commit contains only throwaway files, adds them and changes nothing that already exists, and carries the trailer `Disposable: <bet>` as the last line of its message.
3. Product code never imports or calls throwaway files. Because they are deleted before the PR, any such dependency breaks the build.
4. Before deleting a spike, preserve its useful evidence with the bet. Integrate any reusable part through the [close rule](../../wayne-bet/rules/close.md) in a normal commit. Delete the throwaway files in their own commit, named for what it removes and where the result went.
5. Run `scripts/check-disposable` (relative to this skill) from the repo root. It lists every file a `Disposable:` commit on this branch added that still exists, and every `Disposable:` commit that changed an existing file. Fix each line it prints, then run it again until it prints nothing but the clean summary.

## Example

Good.
```
Spike: call the payment sandbox end to end

Disposable: checkout-retry
```
Adds only `spikes/checkout-retry/sandbox.py` and `spikes/checkout-retry/results.md`.

Good, at bet close.
```
Remove checkout-retry spike; record sandbox limits in the PR
```
Deletes both files after the limits it found are written into the PR description.

Bad. A `Disposable:` commit that also edits `checkout/retry.py`. The script reports it, because git can no longer tell throwaway work from real work.

## Check

`check-disposable` exits 0 before every PR. Its base defaults to the merge base with `origin/HEAD`, `main` or `master`; pass a base ref as the first argument when the branch starts elsewhere.
