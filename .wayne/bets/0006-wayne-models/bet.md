---
status: done
from: [user-request]
repo: https://github.com/waynewangyuxuan/wstack.git
branch: wayne-models
commit: 8d56b2d
opened: 2026-11-27
budget: No rush. The user reads the skill text before it is installed; usability is refined later through use.
---
# wayne-models

Goal: An agent that needs other models, for a batch over many items or for an opposing view, finds one skill that lists the headless CLIs on this machine and calls them through one script. We can see one prompt answered by claude, codex and grok, a sandboxed caller told to rerun outside the sandbox, and a batch of items labelled into JSONL that resumes after an interruption.
Baseline: Each session searches for how to call another model, or writes its own loop around one CLI.
No-gos: No API keys or paid API providers in this bet; subscriptions first. No dispatch policy (which model, how many, debate rounds); the calling agent decides. No write access for the called models.
Rabbit holes:
- Each CLI loads its own environment (skills, memory, tools), which costs context and can act on the repo. Patch: tools off for batch items; read-only for asks in a repo.
- CLIs take prompts differently (stdin, file, argument). Patch: the script owns that per CLI.
- Subscription rate limits under concurrency. Patch: a small default concurrency, failures recorded per item and retried on rerun.
- Model names go stale. Patch: pass `--model` through; the skill says how to list each CLI's models.

Scopes:
- ask-clis: downhill (agy removed: its consumer terms forbid calling it from a coding agent)
- sandbox-preflight: downhill
- batch-resumable: downhill
- models-and-efforts-list: downhill
- skill-text: downhill
- ~api-providers-with-keys

Outcome:
An agent can ask claude, codex or grok one prompt, or run one prompt over a batch that resumes, through `models`; `models list` shows each CLI's models and effort levels, and clis.md says what each CLI adds. Proven by real calls on all three, a resumed batch, and a fresh Codex session in its workspace-write sandbox that found the skill, got exit 3 and told the user the call must run outside the sandbox.
Cut: agy, because its consumer terms forbid calling it from a coding agent; API providers with keys; notes on how models differ in temperament, kept as an idea. Not tested: whether an interactive Codex asks to escalate after exit 3, since headless exec never asks.
Learned: callers run in sandboxes, so a CLI wrapper must say "run outside the sandbox" itself; the CLIs' own errors (not logged in, permission denied) point elsewhere. Each CLI also has one trap the docs do not stress: grok cancels a turn on any tool needing approval, claude ignores a bad effort, codex cannot turn tools off.
