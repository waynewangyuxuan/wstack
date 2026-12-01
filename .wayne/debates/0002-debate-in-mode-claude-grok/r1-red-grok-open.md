I'll argue against auto-starting debates from wayne-mode, and I'll pull sourced facts for attention cost, automation triggers, and workflow complexity before writing the opening.

# Against wiring wayne-debate into wayne-mode

wayne-debate should stay a skill the user calls by hand. A mode that starts a debate on its own when it feels torn spends attention the user did not offer, adds rules to a flow that already knows when to stop, and treats the model's own confidence as proof that a debate would help.

## 1. Attention

**Given in the brief.** A debate is eight model calls in two waves. The summary ends with questions only the user can answer. The budget line already bounds the user: "Urgent. The user is waiting" means take the default and do not stop; "No rush. Show the user when it is done" means one handover. One grok call at high effort took 17 minutes. Claude calls draw on the same limits as the user's Claude Code sessions.

**Facts.** In Gloria Mark's field study, resuming an interrupted task took 23 minutes and 15 seconds on average, and about 82 percent of interrupted work was resumed the same day. The people observed included software developers. Interrupted workers also showed more stress, frustration, mental effort, time pressure, and workload, and they worked faster to compensate ([Fast Company](https://www.fastcompany.com/944128/worker-interrupted-cost-task-switching); the resumption time is restated by her department at [UC Irvine](https://ics.uci.edu/2017/01/30/medium-bad-habits-you-need-to-kill-immediately-to-be-a-much-better-person-this-year-mark-cited/)). Leaving an unfinished task is difficult, and performance on the next task suffers ([Leroy, 2009](https://www.sciencedirect.com/science/article/abs/pii/S0749597809000399)). On Anthropic's paid plans, a session limit resets every five hours (verified Ultra accounts excepted) and weekly limits apply as well. Length, complexity, model, and effort level all consume that allowance. Higher effort uses more tokens. claude.ai, Claude Code, and Claude Desktop share one pool ([Claude Help Center](https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work)).

**Reasoning.** A debate the mode starts itself pauses an unfinished bet, then asks the user to read and decide. The resumption cost and the residue sit with the user even if only the one-page summary is read. An urgent budget already forbids that pause. Eight long, high-effort calls also draw down the Claude window the coding session needs. The user did not offer that spend.

## 2. A longer workflow

**Fact.** Automation changes the human's job and adds coordination demands. The primary test is human performance. Reliability and the cost of a wrong action come after that ([Parasuraman, Sheridan, and Wickens, 2000](https://pubmed.ncbi.nlm.nih.gov/11760769/)).

**Given in the brief.** Autonomy already says to stop and bring the evidence when a costly choice has no clear winner. "Not here" names design contests and cross-judges, and says to ask before starting one. An unknown that running would answer is a spike, done without asking. Reversible work goes ahead. Bet 0007's no-gos include "Not routed from wayne-mode yet."

**Reasoning.** A red-blue debate with a third model writing the summary is a cross-judge. Launching it from the mode requires a new policy: what "torn" means, how that differs from a spike and from reversible work, when the budget line forbids the wait, how the bet holds across two waves, where the folder lives, and what happens after the summary has handed the questions back. Those checks sit on intake for every request. A skill that runs only when called leaves that path as written. Criterion 2 is this extra policy, and the open bet already kept it out.

## 3. Used when it would help

**Facts.** Across 11 models, confidence exceeded accuracy on average, and overconfidence was greatest on hard tests ([Michael et al., arXiv:2605.23909](https://arxiv.org/abs/2605.23909)). On six open-weight models, instruction tuning increased expected calibration error by 13.1% in an MMLU comparison, and the models assigned up to 26% higher confidence to their own answers than to the same answers presented as a user's ([Sanz-Guerrero et al., arXiv:2606.03437](https://arxiv.org/abs/2606.03437)). Across 17 papers, clinicians overrode drug-safety alerts in 49% to 96% of cases. Low specificity and unnecessary workflow disruption were among the conditions tied to alerts being ignored ([van der Sijs, Aarts, Vulto, and Berg, 2006](https://repub.eur.nl/pub/60465)). People given a very reliable but imperfect automated aid did worse than people with no aid: they missed events the aid did not flag, and they followed the aid when it contradicted other valid indicators ([Skitka, Mosier, and Burdick, 1999](https://www.sciencedirect.com/science/article/abs/pii/S1071581999902525)).

**Given in the brief.** The skill runs when the user is torn or asks. Ordinary work under the mode proceeds, or becomes a spike.

**Reasoning.** The auto trigger is a model judging that its own plan has no winner. That is a hard judgment about its own answer, the case where these results put overconfidence at its highest, so the debate stays off when it would help. A wider trigger fires on ordinary forks. Alerts with low specificity are overridden most of the time, and the rare useful debate is skipped with the rest. An imperfect aid also draws misses and unearned obedience, while the summary still leaves the decision to the user. The mode already stops at "no clear winner" and puts that choice in front of the user. Calling the skill there is one line. That line costs less than eight calls, a shared rate limit, and a new policy.

Hand-calling meets the three criteria together. Attention moves after the user asks. The mode keeps the route it has: proceed, spike, or stop and show the evidence. A debate runs when the person who is torn requests it.
