# Blue opening: wire wayne-debate into wayne-mode

## The claim, read narrowly

The motion's trigger is "a product or technical decision it is torn about." wayne-mode already names that moment: its Autonomy section says to "stop and bring the evidence to the user when … a costly choice has no clear winner" (`context/wayne-mode.md`). Wiring the debate in adds no new interruption. It decides what the user is handed at an interruption that already happens.

## Criterion 3: a debate should get used when it would help

**Fact.** wayne-mode goes ahead with reversible work without asking, and tells the user "which need went where, then start. Don't wait for approval" (`context/wayne-mode.md`).

**Reasoning.** So the agent meets most decisions mid-bet and the user often never sees them. A skill only the user can call relies on the person least likely to know the decision exists.

**Fact.** People see bias in others' judgment and miss it in their own; the original studies had people rate themselves less susceptible than average ([Bias blind spot](https://en.wikipedia.org/wiki/Bias_blind_spot)).

**Fact.** Defaults drive use. Countries with an opt-out organ donation default have, on average, six times higher registration rates ([PNAS Nexus, citing Johnson and Goldstein](https://academic.oup.com/pnasnexus/article/4/10/pgaf311/8303887)).

**Reasoning.** Manual-only is opt-in. The debate gets used when Wayne both notices he is torn and remembers the skill, which is the baseline bet 0007 set out to fix: "a single model's taste goes unchecked" (`context/bet-0007-wayne-debate.md`).

**Fact.** That unchecked taste is a measured problem:

- LLM judges rate their own output above other models' and humans' ([Panickssery et al., NeurIPS 2024](https://arxiv.org/abs/2404.13076)).
- Five assistants consistently tailored answers to the user's stated views ([Sharma et al., ICLR 2024](https://arxiv.org/abs/2310.13548)).

**Reasoning.** An agent weighing its own design, for a user whose leanings it has read all session, is exposed to both effects. That is the moment a second vendor arguing the other side is worth the most.

## Criterion 1: attention is scarce

**Fact.** wayne-bet says "Agent effort is cheap by comparison, so spend it to save the user's attention: run the check instead of asking, and hand over a result they can read in five minutes" (`context/wayne-bet.md`).

**Fact.** A debate ends in a one-page summary whose last part is "the questions only the user can answer" (`context/wayne-debate.md`).

**Reasoning.** Compare what Wayne gets at the stop under each design:

| | Manual (today) | Wired in |
|---|---|---|
| Handed to the user | Raw evidence and an open question | One page: lean, surviving points, the questions left |
| Next step | Decide alone, or call the debate and wait | Answer the questions |
| User turns | Two or more | One |

The wired design spends machine minutes, not his attention. The debate runs before he is pulled in, and it can run while the bet carries on with work that does not depend on the choice.

**Fact.** Debate improves the reader's judgment, not only the debaters'. Non-expert human judges reached 88% accuracy reading a debate against a 60% naive baseline ([Khan et al., ICML 2024](https://arxiv.org/abs/2402.06782)). Multi-instance debate also improved reasoning and factual validity, though that study used instances of one model ([Du et al., ICML 2024](https://arxiv.org/abs/2305.14325)).

**Reasoning.** "Debates they did not want" is handled by the control that already exists, the budget line. Under `Urgent. The user is waiting.` the bet takes "the default at every open point" (`context/wayne-bet.md`), so no debate starts. Under `No rush`, a debate is what "prove more" means for a choice that running cannot settle.

## Criterion 2: the workflow should not get more complex

**Reasoning.** The change is one row in wayne-mode's Route table, something like "A costly choice with no clear winner, and the budget allows → wayne-debate, then bring its summary." There is no new concept, file type or script.

- **The motion comes free.** wayne-debate needs a claim, context and criteria, and asks the user when criteria are missing (`context/wayne-debate.md`). Inside a bet, the goal, no-gos and budget are already written, so the agent can draft the motion without a question.
- **The evidence slot exists.** wayne-debate's own example has the bet's `log.tsv` row cite `debates/0002-render-side/summary.md` (`context/wayne-debate.md`). The skill was written to be used from inside a bet.
- **The workflow gets shorter for the user.** Manual-only makes Wayne the router: he must notice, phrase the motion and wait. Wiring it in removes those steps.

## The costs

**Fact.** A debate is eight calls plus a summary, each call can take minutes, and claude calls draw on the same five-hour limit as Wayne's own sessions (`motion.md`, `context/wayne-models-clis.md`).

**Reasoning.** These are real, and three existing features bound them:

1. The trigger is rare by construction: costly and no clear winner. Reversible choices still just proceed, and unknowns that running would answer still go to a spike.
2. Both rounds run in parallel (`context/bet-0007-wayne-debate.md`), so the wait is roughly two calls deep.
3. A budget line can carry a number, such as "at most $60 of model runs" (`context/wayne-bet.md`); the same line can cap debates per bet.

**Reasoning.** "Not here" lists design contests and cross-judges, and the bet's no-go says "Not routed from wayne-mode *yet*." That defers the routing until the skill is proven; it does not decide against it. Once proven, leaving the skill manual means it fires least where it helps most.

## Sources

- [Bias blind spot](https://en.wikipedia.org/wiki/Bias_blind_spot)
- [PNAS Nexus on opt-out defaults](https://academic.oup.com/pnasnexus/article/4/10/pgaf311/8303887)
- [Panickssery et al., LLM Evaluators Recognize and Favor Their Own Generations](https://arxiv.org/abs/2404.13076)
- [Sharma et al., Towards Understanding Sycophancy in Language Models](https://arxiv.org/abs/2310.13548)
- [Khan et al., Debating with More Persuasive LLMs Leads to More Truthful Answers](https://arxiv.org/abs/2402.06782)
- [Du et al., Improving Factuality and Reasoning through Multiagent Debate](https://arxiv.org/abs/2305.14325)
