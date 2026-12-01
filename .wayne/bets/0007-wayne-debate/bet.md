---
status: done
from: [user-request]
repo: https://github.com/waynewangyuxuan/wstack.git
branch: wayne-debate
commit: 2f42856
opened: 2026-11-29
budget: No rush. The user decides the design with me and reads the skill text before it is installed.
---
# wayne-debate

Goal: When the user is torn on a product idea or a major technical decision, an agent runs one red-blue debate between two models from different vendors, swaps their sides for a second round, and hands back a one-page summary. We can see a real motion debated by claude and codex with web sources cited, eight transcripts in its folder under `.wayne/debates/`, and a summary that separates what survived both rounds from one model's view.
Baseline: The user asks one model, or asks two by hand and compares; a single model's taste goes unchecked.
No-gos: No third group of models and no four debaters. No script or per-side prompt files; the skill text guides the calls. No more than two rounds. Not routed from wayne-mode yet.
Rabbit holes:
- wayne-models turns web search off on every CLI. Patch: turn it on for every call; spike showed claude (WebSearch, WebFetch), codex (`--search`) and grok (web_search, web_fetch) all search headless.
- Deep research is not reachable headless. Patch: web search at the debater's effort stands in for it.
- Who writes the summary. Patch: claude unless the user names another; the user found it does not matter, and grok took 7 to 15 minutes.
- Eight calls take long in sequence. Patch: both rounds run in parallel; openings first, then rebuttals.

Scopes:
- models-web-default: downhill
- debates-folder: downhill
- skill-text: uphill

Outcome:
An agent can put a decision the user is torn about to claude and codex, swap their sides, and hand back a Chinese one-page summary written by claude, with each debate kept in `.wayne/debates/`; every wayne-models call now searches the web. Proven by two real debates run by fresh agents from the skill text alone: 0001 (claude vs codex, grok summary) and 0002 (claude vs grok, codex summary), plus a claude summary of 0002 in 143s.
Cut: a debate script and per-side prompt files, since the skill text guides the calls; a fourth debater; routing from wayne-mode, which both debates advised against, kept as the idea mode-offers-debate. Not tested: a full debate with the final defaults in one run.
Learned: grok is slow at high effort (3 to 5 minutes per turn, 7 to 15 for a summary) because it reads files in many small tool calls, and its web_fetch cancels the turn unless allowed; codex searched a stale cached index unless live search is set.
