# Match evidence to the change

Take the expected outcome and each constraint the change must preserve. What would you observe if the implementation got one of them wrong?

## When

Every change or review. Revisit the affected concerns when you find a new caller, cross a boundary or learn that an assumption was wrong.

## Do

1. Start with the repo's required checks and the constraints found during Landing. Consider all four concerns for the affected area. For each credible risk, ask what would expose a mistake and whether an existing check covers it. One check can cover several risks. Routine changes need no four-part report.

   | Concern | What to check |
   |---|---|
   | Behavior | Drive the affected path and a case that distinguishes the intended result from a plausible mistake. Inspect side effects. |
   | Non-functional requirements | Measure the relevant property under a comparable workload. Use a project budget or a baseline. Report the measurement if no limit is agreed. |
   | Architecture | Check ownership, allowed dependencies and compatibility against the current contract. Run existing boundary checks. Where none exist, trace the changed callers and show where the decision lives. |
   | Code organization | Run the project's formatter in check mode, lint and types where available. Compare names and abstractions with a current local example. |

2. Fill gaps with the smallest useful test, measurement or code inspection. Check the local path first. Group affected paths by the guarantees they rely on. Cover each distinct failure mode, including separate implementations of a shared rule. Widen the check if you cannot bound the impact.
3. Rerun affected checks on the integrated version. Before closing a bet as done, match each constraint under `Context` in `bet.md` to evidence from that version. Drive the real user path before claiming it is proven.
4. If the result contradicts an assumption, revisit the affected decision with [wayne-code](../../wayne-code/rules/landing.md). When [encoding a rule](../../wayne-code/rules/encode-lessons.md), try a known violation and a valid variation before trusting the new check.

## Example

Publish a session and then cancel it. The attendee total should be zero and the staff report should count both updates. To check who controls visibility, trace the list and the totals back to `schedule()`. Both could call it and still disagree if one filters the result again.

## Check

In the normal handoff, connect each consequential decision to a result or a specific gap. Link the relevant code or check. Distinguish what ran from what the diff supports. A missing check for a required outcome keeps that outcome open.
