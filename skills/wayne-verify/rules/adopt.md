# Keep a check worth repeating

## When

An experiment, script or manual step exercises a real path or dependency and a later change could break it. Review these at [bet close](../../wayne-bet/rules/close.md).

## Do

1. Find the check's owner. A regression the project should catch belongs in its normal tests or tools. For a personal workflow, extend the verification recipe's command or add a step to the relevant feature entry.
2. Integrate the smallest repeatable check with the existing setup, isolation, evidence and cleanup. Use the project's own inputs or fixtures. A maintained check must work without the original bet, private outputs or temporary spike.
3. Make the result observable with an exit code or a literal expected result. Exercise a known failure and a valid case, then run again from a fresh shell. Register the command where its next user looks for it.
4. Leave the experiment in the bet's `notes/`. Only [disposable project files](../../wayne-git/rules/disposable.md) are removed at close.

## Example

An experiment fetches a video from the real upstream service. A personal check for later download work becomes `scripts/verify fetch-check <id>` in the recipe. A reproducible bug in the project's parser gets a fixture in its existing test suite. A one-time parser timing comparison stays with the bet.

## Check

The maintained check runs by its documented entry point. A personal check is listed in the recipe or feature entry. A shared check runs with the project's normal setup.
