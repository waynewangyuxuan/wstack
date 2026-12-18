Checked at: ea099c3

# wstack verification

## Green

Run from this checkout.

```sh
scripts/check-links
git diff --check
python3 -B -m unittest discover -s .wayne/verify/scripts -v
```

## Launch

The test command starts each CLI in its own temporary Git repository with a private HOME and WAYNE_STORE. It waits for Git to create real linked worktrees. There is no server.

## Doctor

Run `command -v git && command -v rsync && command -v python3 && test -x skills/wayne-store/scripts/store`. The suite resolves skill paths from this checkout.

## Drive

Use [bet records](features/bet-records.md) to check a saved experiment, rebuild a local artifact and test the installed skills' links.

Run `python3 -B .wayne/verify/scripts/test_parallel.py -v Worktrees.test_round_trip` to save a record, restore it elsewhere, delete it and verify independent additions survive. Run the full suite for record handling changes.

## Evidence and cleanup

Read the named results, errors and process exit code. Tests compare files and Git state, then remove their own fixtures. Keep the outcome in the bet log. Never point these experiments at a personal store.
