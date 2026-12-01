# The CLIs

What each CLI adds and how it behaves under the script. Model names and effort levels come from `models list`, which reads them from the CLIs.

## claude

- It draws on the same subscription limits as the user's own Claude Code sessions, so a large batch can use up the five-hour limit those sessions need. Seen in a labelling run on 2026-11-27.
- Its login lasts about a week. When calls fail with "Not logged in", the user runs `claude auth login`; unattended jobs use a token from `claude setup-token`. From claude's own warning.
- It runs in safe mode: none of the user's CLAUDE.md, skills, hooks or MCP servers are loaded. [Headless docs](https://code.claude.com/docs/en/headless).
- It ignores an unknown `--effort` silently, so the script checks the value first. Tested.

## codex

- Its tools cannot be turned off. The read-only sandbox is what keeps it from writing, and a prompt that asks for the answer alone keeps it from exploring. [Non-interactive docs](https://learn.chatgpt.com/docs/non-interactive-mode).
- By default it uses gpt-6.2-sol with no reasoning effort and answers a short prompt in about five seconds. Tested.
- At `--effort ultra` it hands work to subagents on its own, which multiplies the cost of a batch. From `codex debug models`.
- It ignores the user's config, so the user's MCP servers and plugins do not start on every call.
- The script turns on live web search. Its default searches a cached index, which named an old Node.js line as the latest release. Tested on 2026-11-29.

## grok

- It is slow on hard prompts at its default effort, high. One design prompt took 17 minutes and 61,000 reasoning tokens; at `--effort low` it took 64 seconds. Tested on 2026-11-28.
- `grok-4.7-build-fast` is its fast model, at twice the price. From grok's model list.
- At `--effort high` one debate turn with web search took 3 to 5 minutes, and a summary of eight transcripts 7 to 15. Tested on 2026-11-29.
- Its `web_fetch` asks for approval, so the script allows it. Without that, debate 0002 lost two turns.
- A tool call that needs approval cancels its whole turn. The script gives it no tools, or only read tools with `--read`, so this does not happen. From grok's session records.
