---
name: wayne-models
description: Call other models through this machine's headless CLIs (claude, codex, grok), either one prompt or one fixed prompt over many items. Use when a task needs another model's view, such as an opposing review, or the same prompt run over a batch, such as labelling or auditing.
---

# Wayne models

`scripts/models` (relative to this skill) runs the headless CLIs on this machine under the user's own subscriptions, so no API keys are involved. The caller decides which model to use, how many to ask, and how to weigh their answers.

- `models list`: which CLIs are ready to call from here, with their models and effort levels.
- `models ask <cli> [--model M] [--effort E] [--read DIR] [--schema FILE] < prompt.txt`: one answer on stdout.
- `models batch <cli> --prompt prompt.txt --items items.jsonl --out out.jsonl [--schema FILE] [-j 4]`: sends the prompt followed by each item's JSON. Each item is an object with an `id`. The script appends one line per item to `out.jsonl`, holding `answer` or `error`. Rerun the same command to retry the failed items. Items that already have an answer are skipped.

Each call stops after `--timeout` seconds, 900 by default. Read [clis.md](clis.md) when choosing a CLI: what each one adds and how it behaves. Gemini's agy is left out: its terms do not allow calling it from a coding agent on a consumer plan.

## Run it outside the sandbox

Each CLI keeps its login in its own home folder and needs the network, so a sandboxed shell cannot run it. The script checks first and exits 3 with the reason. Run the same command again outside the sandbox.

Example. Inside Codex's sandbox, `models ask claude` exits 3 with "claude cannot write ~/.claude". The same command, run with the sandbox lifted, answers.

## The model sees only what it is given

Without `--read`, the model runs in an empty folder, so everything it needs goes in the prompt or the item. `--read DIR` lets it read files in DIR and never write. Every call can search and read the web.

Example. For an opposing review of a design, run `models ask codex --read . < review.txt`. The prompt names the files to read and asks what would break.

## A batch is a program: fix the prompt, then scale

Run three to five items first and read the answers. Then fix the prompt and run the rest. Give `--schema` a JSON Schema when the answer will be counted: each answer then comes back as a JSON object of that shape.

Example. Labelling 2,000 reviews: the first five came back as sentences, so the run now passes a schema whose `label` is one of `positive`, `negative` or `mixed`. The full run uses `-j 4`. If errors say a limit was hit, lower `-j` and rerun.
