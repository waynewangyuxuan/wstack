<h1 align="center">wstack</h1>

<p align="center">
The agent skills I use and shape through everyday work.<br>
They reflect how I build software with agents, and what it takes for me to trust the work.
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/run-dark.svg">
  <img alt="A run, from State 1 to its final state. The codebase grows clean, one verified commit at a time. Beside it, the run's workspace fills with notes, scratch scripts and raw output. At close, what should last moves into the repo, and the rest is kept as the run's record." src="assets/run-light.svg">
</picture>

## The codebase is the memory

I don't ask an agent to keep a permanent memory of the whole repo. A document that tries to stand for the whole repo goes stale, and every run pays to read it. The codebase itself is the best memory: what was built and how lives in the code, and why lives in its history. One short page of the product's intent and decisions is all every run reads.

The agent works in runs, which these skills call [bets](skills/wayne-bet/SKILL.md). Each bet keeps rough notes, prompts, scripts and small results as written in its own `notes/` directory. Large datasets, model weights, compiled apps and runtime state can stay in `local/`. The record keeps the means to fetch or build them again.

At [close](skills/wayne-bet/rules/close.md), the agent asks what someone will need to do again. It integrates useful logic into the existing code, tools or tests and runs them without the bet's files. The originals stay with the bet. A short `summary.md` tells the story, links to the evidence and explains what can be recovered.

By default the agent reads only the current bet's record. I can go back to earlier bets to see what an agent did and why.

## Bets and workspaces

- **One bet, one goal.**
- **One workspace, one bet at a time.**
- **One project, multiple concurrent bets.**
- **One bet, as many scopes as needed.**

The main Git checkout and each linked worktree count as separate workspaces. If the goal is to send and receive a chat message, the UI and the API are two scopes of the same bet. An unrelated login fix that needs to run alongside chat gets its own bet in another worktree. I usually keep at most three or four goals in flight.

## Write your own skills

I don't install other people's skills as they are. Only skills I wrote and keep revising reflect how I actually work.

I can't follow every detail an agent produces, so I have to own the flow. When something breaks, I need to tell whether the code is wrong, the project is wrong, or the agent is not working the way it should, and with my own skills I know which rule to change. When I want to see what an agent just did, I know which folder to open and which file to read. I can't vouch for every line in it, but I know how it was made, where it may go wrong, and where I can trust it.

A skill copied from someone else may work, but you won't know why, and when it fails you won't know where. Build your own slowly, and make it yours. Every skill here has to be:

- **Hand-made.** I've rewritten, cut, and made the decisions myself.
- **Familiar.** I know when it runs and what it will do.
- **Controllable.** When it goes wrong, I know which rule to change.
- **Felt.** I can name the difference it made in actual use.

The set grows when a skill earns its place. Observations go into [inbox.md](inbox.md) and feed the next edit.

## Get started

Install:

```bash
npx skills add waynewangyuxuan/wstack
```

Start with `wayne-mode`. Give it the outcome, who it's for, and the constraints:

```text
Use wayne-mode. Let users export a note as Markdown.
This is for existing users. No rush, show me when it works.
Keep the current editor UI.
```

`wayne-mode` groups needs that serve the same goal into one **bet**. Its budget says how you take part and how urgent it is. Settle the risky parts first, build in checkable steps, and stop when the goal is proven or the bet needs more of you than the budget says. Work that can wait is saved as an idea for later.

Passing checks is **green**. Running the real user path and inspecting the result is **proven**. The agent sets up the repo's verification recipe so it can do both.

<details>
<summary><b>Use Wayne mode by default</b></summary>

To opt in across projects, put this short instruction in your agent's personal instructions. Codex reads <code>~/.codex/AGENTS.md</code> by default. Claude Code uses <code>~/.claude/CLAUDE.md</code>.

```text
Use wayne-mode by default in every project unless I opt out.
Read its SKILL.md once per session. Follow Intake on each new request,
including when a discussion turns into implementation.
```

</details>

## Skills

How a piece of work flows:

| Skill | Purpose |
|---|---|
| [wayne-mode](skills/wayne-mode/SKILL.md) | Choose the next action and route to the right skill. |
| [wayne-idea](skills/wayne-idea/SKILL.md) | Capture ideas with their source context; surface the ones ready to start. |
| [wayne-bet](skills/wayne-bet/SKILL.md) | Take one goal from a bounded commitment to a finished or dropped bet. |
| [wayne-verify](skills/wayne-verify/SKILL.md) | Run checks, drive the real app, and collect evidence. |
| [wayne-git](skills/wayne-git/SKILL.md) | Commit at checkpoints, remove throwaway work, and deliver one PR per bet. |
| [wayne-store](skills/wayne-store/SKILL.md) | Keep each project's `.wayne/` files and mirror them to one private repo. |

Craft and tools:

| Skill | Purpose |
|---|---|
| [wayne-code](skills/wayne-code/SKILL.md) | Keep data, boundaries, and code structure clear as the project changes. |
| [wayne-language](skills/wayne-language/SKILL.md) | Choose the right language and express ideas clearly in Chinese or English. |
| [wayne-models](skills/wayne-models/SKILL.md) | Call other models through headless CLIs, for one prompt or a batch. |
| [wayne-debate](skills/wayne-debate/SKILL.md) | Debate one decision between two models, swap sides, and summarize what survived. |

<details>
<summary><b>Where the working files live</b></summary>

Skills keep their main instructions short and load detailed rules when needed. Project context, bets, ideas, and verification live in `.wayne/`, excluded from the team's git through `.git/info/exclude`. `wayne-store` mirrors each project's `.wayne/` to one private repo, `~/wayne-store/`, so it has history and survives a lost machine. Add a private remote there to back it up:

```bash
git -C ~/wayne-store remote add origin <your private repo>
```

Each checkout refreshes its own files on sync. The [bet command](skills/wayne-bet/rules/open.md) coordinates concurrent opens on one machine. The store uses Git, rsync and Python 3.9+ on macOS or Linux. On a new machine, clone the private repo to `~/wayne-store`. Avoid simultaneous claims from separate machines.

The mirror skips all `local/` directories. Repos that track `.wayne/` themselves, including wstack, use project Git instead of the mirror. Check the destination and its ignore rules before saving.

</details>

<details>
<summary><b>Make changes</b></summary>

Edit `skills/`. Run [`scripts/check-links`](scripts/check-links) to check inline Markdown links to files in this README and the skills. Links from installed skills must stay within `skills/`. Pass one or more Markdown files to check just those files. The command flags links into `.wayne/**/local/` even when the target exists here. It skips external URLs and heading fragments.

To try a change from this checkout:

```bash
npx skills add .
```

After the change is merged, update from GitHub. This also restores GitHub as the source and installs skills added since. `npx skills update` would only refresh the skills already installed:

```bash
npx skills add waynewangyuxuan/wstack -s "*"
```

</details>

## What I took from pstack

Reading [pstack](https://github.com/cursor/plugins/tree/main/pstack) gave me a starting point I strongly agree with: **we should be able to trust an agent's work.** My reading of its many skills comes down to two commitments: reliable business behavior and a codebase that stays understandable as it grows.

**Verify the result.** An agent should be able to run the real application, exercise it as a user would, and inspect the outcome. That capability belongs to the repo: a verification skill that knows how to launch the app, drive its features, and collect evidence. It needs to evolve with the product, covering new behavior and correcting stale checks. Verification is part of the work, and maintaining the ability to verify is part of maintaining the repo.

**Always Day One.** With every new requirement, ask what the design would look like if that requirement had been known from the start. Reconsider the affected design as a whole, find where the behavior belongs, and reshape the code around it. Migrate the callers and remove the superseded paths. Each change should leave one coherent design. Accumulated patches and compatibility layers can turn a codebase into geological strata: every feature adds another layer that humans and agents must excavate to understand it.

Underlying this is a belief: **the codebase itself is context.** Names, data models, types, module boundaries, and existing patterns teach an agent how to make the next change.

- **Make the code carry its meaning.** A comment can become an escape hatch: the agent explains confusing code and leaves the confusion intact. Improve the names, types, or structure until the explanation is unnecessary. Keep comments for reasons the code cannot express.
- **Put knowledge into structures that can be checked.** Encode business concepts and valid states in the data model. Use types, lint rules, and tests to enforce constraints. Keep behavior traceable through meaningful interfaces; remove layers that add indirection without expressing domain knowledge. Markdown instructions should carry the judgment that these mechanisms cannot encode.

A codebase full of good patterns gives the next agent good examples to follow. The more knowledge its structure carries, the less we need to keep teaching the same engineering habits through extra context.

Every development task therefore carries another responsibility: **leave the codebase better than you found it.** Deliver the feature, improve the design you touch, and at minimum preserve its quality. Today's code becomes the context for tomorrow's work.

## Sources

[pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan (poteto, MIT) is a source of ideas. A reading snapshot lives in `upstream/pstack/`; its revision is recorded in `upstream/pstack.lock`. Run `scripts/sync-upstream.sh` to refresh it and review `upstream/last-sync.diff` when it changes.

Ideas enter wstack after being rewritten and tried in practice. The installed skills stand on their own, with no links into the upstream snapshot.

[Why is AI-generated language so hard to understand?](https://arxiv.org/abs/2610.29162) (Clark, Martin & Mahowald, 2026) informs `wayne-language`: preserve the wording that helps a reader follow relationships instead of minimizing tokens. The paper studies English. Chinese guidance separately draws on [HKBU’s applied Chinese writing guidance](https://resources.cie.hkbu.edu.hk/applied-chinese/learn_07/learn_07_36.html). The skill is an editorial application, not a validated intervention.
