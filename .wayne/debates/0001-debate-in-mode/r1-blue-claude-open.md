# Blue opening: wire wayne-debate into wayne-mode

**The proposal, narrowly.** Add one row to wayne-mode's Route table. When the existing Autonomy stop fires ("a costly choice has no clear winner") and the bet's budget is not urgent, start a debate in the background, carry on with scopes that don't depend on it, and bring the user `summary.md` instead of a raw question. No new trigger is added; an existing one is changed.

## Criterion 1: attention

1. **The interruption already exists.** `wayne-mode.md` already says: "Stop and bring the evidence to the user when … a costly choice has no clear winner." The motion fires at exactly that point. The number of interruptions stays the same; what changes is what the user gets when interrupted.

2. **Interruptions are expensive, so each one should carry more.** In Gloria Mark's field work, interrupted work was resumed after 23 minutes 15 seconds on average, and after 20 minutes of interrupted work people reported significantly higher stress, frustration and effort ([Mark, Gudith & Klocke, CHI 2008](https://www.ics.uci.edu/~gmark/chi08-mark.pdf); [Gallup interview](https://news.gallup.com/businessjournal/23146/too-many-interruptions-work.aspx)). If the user pays that cost anyway, a one-page summary that ends with "the questions only the user can answer" (`wayne-debate.md`) is the cheapest thing to hand them. Today the stop hands them one model's unsorted evidence, and they do the sorting.

3. **The manual path costs two interruptions; the wired path costs one.** Today the agent stops, the user reads, the user decides a debate is worth it, the user invokes it, waits, and returns. Wired in, the debate runs while the user is elsewhere and they arrive once. Interruptions delivered at good moments cause less resumption lag and annoyance than at bad ones ([Iqbal & Bailey, CHI 2005](https://www.interruptions.net/literature/Iqbal-CHI05-p1489-iqbal.pdf)). A finished summary at a bet boundary is such a moment; a mid-task "should I run a debate?" is not.

4. **The budget line is the guard against unwanted debates.** Every bet already states how much attention it may take (`wayne-bet.md`). "Urgent. The user is waiting." means no debate, stop as today. "No rush" means the debate's minutes cost the user nothing, because they are not watching. This is reasoning, but it rests on a mechanism that already exists.

## Criterion 2: complexity

5. **Complexity for the user goes down.** Kept separate, the skill adds a standing job for Wayne: notice, mid-session, that a decision is debate-worthy, remember the skill exists, and call it. Wired in, that becomes one line in a table the agent already reads. `wayne-debate.md` already assumes this integration: its own example is "During export-pdf, a debate on rendering on the client or the server," cited from the bet's `log.tsv`. The skill was written to be reached from a bet.

6. **It is the pattern wayne-mode already uses.** The Route table sends "an unknown that running would answer" to a spike with "Don't ask." A debate is the same move for an unknown that running cannot answer. That is one more row and no new concept.

## Criterion 3: it gets used when it would help

7. **Opt-in tools go unused; defaults get used.** When one large company switched its 401(k) from opt-in to automatic enrollment with no other change, participation was significantly higher, which the authors attribute to inertia ([Madrian & Shea, NBER w7682](https://www.nber.org/papers/w7682)). The same inertia applies to a skill that must be remembered at the moment of greatest cognitive load, when Wayne is deep in a problem and torn.

8. **The agent is the one who knows it is torn.** Wayne often isn't watching, because wayne-mode proceeds without asking. The agent's uncertainty is invisible to him until the stop. A manual-only skill is triggered by the party with the least information about when it would help.

9. **Debate measurably beats one model's opinion for the person who judges.** With debate, non-expert human judges reached 88% accuracy against 60% without it, and beat the single-advisor "consultancy" setup at 78%. Judge accuracy fell as a single consultant became more persuasive ([Khan et al., ICML 2024](https://arxiv.org/abs/2402.06782)). The current Autonomy stop is that consultancy setup: one agent presents its evidence to Wayne. Multi-agent debate also outperformed single-model baselines, including reflection, across six tasks ([Du et al., ICML 2024](https://arxiv.org/abs/2305.14325)). Bet 0007 names this baseline itself: "a single model's taste goes unchecked."

## Answering the obvious objections in advance

10. **"Not here: cross-judges. Ask before starting one."** That line guards against ceremony on ordinary work. The trigger here is the rare case where wayne-mode has already decided it must stop. The intake rule already shows the pattern: tell the user in a line, then start.

11. **Cost.** Eight calls and the shared five-hour claude limit (`wayne-models-clis.md`) are real. But the trigger is narrow (costly, no clear winner, non-urgent budget), and a wrong costly choice is by definition more expensive than one debate.

12. **"Not routed from wayne-mode yet."** The no-go says "yet." It scopes bet 0007 and is not a verdict on the design. The motion is the next bet.
