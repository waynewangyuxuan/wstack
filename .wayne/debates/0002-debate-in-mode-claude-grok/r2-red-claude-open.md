# Red opening: keep wayne-debate a skill the user calls

**Position.** The motion asks wayne-mode to start a debate *on its own* judgment of being "torn". That trigger is unreliable, the cost falls on the user's attention and quota, and the gap it claims to close is already covered by one existing rule.

## Criterion 1: attention should not go to unwanted debates

- **Fact:** A debate is eight model calls plus a summary, each call can take minutes, and Claude calls draw on the same five-hour limit as Wayne's own sessions (`context/wayne-models-clis.md`, motion context). Anthropic confirms that usage across Claude surfaces counts "towards the same usage limit" ([support.claude.com](https://support.claude.com/en/articles/11647753-rate-limits)).
- **Fact:** The summary "ends with the questions only the user can answer" (motion context). An auto-started debate therefore always ends with a reading task and open questions for Wayne.
- **Fact:** The trigger is the agent's own sense of being torn, and the evidence on that is poor. Xiong et al. (ICLR 2024) found LLMs "tend to be highly overconfident when verbalizing their confidence" ([arXiv 2306.13063](https://arxiv.org/abs/2306.13063)).
- **Reasoning:** A miscalibrated trigger fails both ways. It fires on choices Wayne finds obvious and stays silent on confident-but-wrong choices, where a debate would help most.
- **Fact:** Gloria Mark measured that interrupted work was resumed "on average, in 23 minutes and 15 seconds" ([Gallup](https://news.gallup.com/businessjournal/23146/too-many-interruptions-work.aspx)).
- **Reasoning:** An unrequested debate folder is an interruption Wayne did not schedule. A bet budgeted "Urgent. The user is waiting." cannot absorb it, and Wayne may find his five-hour window spent on a debate he never asked for.

## Criterion 2: the workflow should not get more complex

- **Fact:** wayne-mode already says what to do when torn: "Stop and bring the evidence to the user when … a costly choice has no clear winner." It also lists "design contests, cross-judges" under "Not here … Ask before starting one" (`context/wayne-mode.md`). Bet 0007 lists "Not routed from wayne-mode yet" as a no-go (`context/bet-0007-wayne-debate.md`).
- **Reasoning:** The motion reverses two written rules and needs new machinery:
  - a definition of "torn";
  - a rule for how debates interact with each budget line;
  - a quota guard;
  - a rule for who supplies criteria.
- **Fact:** wayne-debate says "If the user gave no criteria, ask for them" (`context/wayne-debate.md`).
- **Reasoning:** A self-started debate must either interrupt Wayne for criteria, which is the manual flow with extra steps, or invent criteria. Inventing them means the debate is judged on standards Wayne never set.
- **Fact:** Anthropic's agent guidance recommends "finding the simplest solution possible, and only increasing complexity when needed", and notes agentic systems "trade latency and cost for better task performance" ([anthropic.com](https://www.anthropic.com/engineering/building-effective-agents)).
- **Fact:** Claude Code's docs single out workflows "with side effects or that you want to control timing" as ones where "Claude can't invoke the skill on its own" is the right setting ([code.claude.com](https://code.claude.com/docs/en/skills)).
- **Reasoning:** A slow, quota-spending, nine-call job is such a workflow.

## Criterion 3: a debate should get used when it would help

This is Blue's best ground, and it has three weaknesses.

**1. Discovery is already solved without wiring.**
- **Fact:** In Claude Code, a skill's description "helps Claude decide when to load the skill automatically" ([code.claude.com](https://code.claude.com/docs/en/skills)). wayne-debate's description already reads "Use when the user wants to brainstorm or stress-test a decision" (`context/wayne-debate.md`).
- **Reasoning:** When wayne-mode stops on a costly no-clear-winner choice, as it must, the agent can add one line: "Want a debate on this?" That is "ask before starting one", the status quo. It gets every debate that would help, with one keystroke of consent, and none that would not.

**2. "Would help" is unproven.**
- **Fact:** Zhang et al. evaluated five multi-agent debate methods on nine benchmarks. They found the methods "often fail to outperform simple single-agent baselines such as Chain-of-Thought and Self-Consistency", even with more compute ([arXiv 2502.08788](https://arxiv.org/abs/2502.08788)). The same paper finds that mixing different models helps, which is wayne-debate's design.
- **Fact:** Bet 0007 is still open, with an empty Outcome (`context/bet-0007-wayne-debate.md`).
- **Reasoning:** Heterogeneity is a reason to build the skill. It is not evidence that an agent can pick the right moments for it. No debate has yet been shown to change one of Wayne's decisions. Wiring an untested tool into the always-on mode automates before there is anything to learn from. Manual calls first show which motions were worth the wait.

**3. Over-triggering destroys use.**
- **Fact:** In a three-year inpatient study, "73.3% of patient allergy, drug-drug interaction, and duplicate drug alerts were overridden" ([JAMIA 2018](https://academic.oup.com/jamia/article/25/5/476/4569609)).
- **Reasoning (analogy):** Advice that arrives unrequested and often gets skimmed, then ignored. A debate Wayne asked for gets read. The fifth one he did not ask for does not, and by then the summaries he needs have lost their weight.

## What should survive

- The motion's benefit is that Wayne does not forget debate exists. A one-line offer at the existing stop point delivers that at near-zero cost.
- The motion's distinctive feature is starting without asking. That adds only minutes of latency, shared quota, invented criteria and unrequested reading, all triggered by a signal the literature says is miscalibrated.
- On all three criteria, the separate skill plus the existing "ask first" rule does better.
