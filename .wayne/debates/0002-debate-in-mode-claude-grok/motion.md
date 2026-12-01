# Motion

wayne-debate should be wired into wayne-mode's flow, so that wayne-mode starts a debate on its own when it meets a product or technical decision it is torn about, instead of wayne-debate staying a separate skill that the user calls by hand.

Blue argues for the motion. Red argues against it.

Asked by the user: "用 wayne-debate 辩一下：wayne-debate 要不要接进 wayne-mode 的流程（比如 wayne-mode 在遇到举棋不定的产品或技术决定时主动发起辩论），还是一直作为用户手动调用的单独 skill？"

## Criteria the user decides by

1. The user's attention is scarce and should not be spent on debates they did not want.
2. The workflow should not get more complex.
3. A debate should actually get used when it would help.

## Context

- wstack is one person's (Wayne's) set of skills for coding agents such as Claude Code. Skills are markdown files an agent reads; there is one user, Wayne, working with agents across his own repos.
- wayne-mode (`context/wayne-mode.md`) is the working style that is on during most sessions. It routes each request into a bet (`context/wayne-bet.md`) or an idea, and goes ahead with reversible work without asking. Its Autonomy section says: stop and bring the evidence to the user when a costly choice has no clear winner. Its "Not here" section says: design contests, cross-judges, long specs, mandatory delegation; ask before starting one.
- Each bet has a budget line that says how much of the user's attention it may take (for example "Urgent. The user is waiting." or "No rush. Show the user when it is done.").
- wayne-debate (`context/wayne-debate.md`) is new, being built in bet 0007 (`context/bet-0007-wayne-debate.md`), whose no-gos include "Not routed from wayne-mode yet." It is used when the user asks for a debate.
- One debate is eight model calls (four openings, then four rebuttals, run in parallel) plus a summary by a third model. Each call can take several minutes; grok at high effort once took 17 minutes. Calls run under the user's own subscriptions; claude calls draw on the same five-hour limit as the user's own Claude Code sessions (`context/wayne-models-clis.md`).
- The result of a debate is a folder with the motion, eight transcripts and a one-page summary; the summary ends with the questions only the user can answer.
