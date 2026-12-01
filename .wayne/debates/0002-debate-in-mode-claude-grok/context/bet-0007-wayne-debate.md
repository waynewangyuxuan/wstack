---
status: open
from: [user-request]
repo: https://github.com/waynewangyuxuan/wstack.git
branch: wayne-debate
commit: 2f42856
opened: 2026-11-29
budget: No rush. The user decides the design with me and reads the skill text before it is installed.
---
# wayne-debate

Goal: When the user is torn on a product idea or a major technical decision, an agent runs one red-blue debate between two models from different vendors, swaps their sides for a second round, and hands back a one-page summary. We can see a real motion debated by claude and codex with web sources cited, eight transcripts in its folder under `.wayne/debates/`, and a summary by grok that separates what survived both rounds from one model's view.
Baseline: The user asks one model, or asks two by hand and compares; a single model's taste goes unchecked.
No-gos: No third group of models and no four debaters. No script or per-side prompt files; the skill text guides the calls. No more than two rounds. Not routed from wayne-mode yet.
Rabbit holes:
- wayne-models turns web search off on every CLI. Patch: turn it on for every call; spike showed claude (WebSearch, WebFetch), codex (`--search`) and grok (web_search, web_fetch) all search headless.
- Deep research is not reachable headless. Patch: web search at the debater's effort stands in for it.
- The agent that starts a debate is often Claude, the same vendor as one debater. Patch: a model that did not debate writes the summary; the starting agent writes it only when every ready model debated.
- Eight calls take long in sequence. Patch: both rounds run in parallel; openings first, then rebuttals.

Scopes:
- models-web-default: downhill
- debates-folder: downhill
- skill-text: uphill

Outcome:
