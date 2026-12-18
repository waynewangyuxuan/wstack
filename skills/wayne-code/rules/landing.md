# Find where a change belongs

Where would a maintainer put this change, and what must still be true afterward?

## When

Every change or review in an existing project. For a familiar local edit, the applicable rules and a nearby example can be enough. Look again when you cross a boundary or learn something that changes your decision.

## Do

1. Check project rules, including architecture and compatibility commitments. Use `.wayne/steering/product.md` and the open bet's `Context` in `bet.md` when available. Check conflicting notes against their sources. Trace one affected case from caller to decision and check local conventions along the way.
2. Find a current example that serves the same purpose. Notice how it is structured, what it calls and what changes with it, including tests and migrations. If examples disagree, check who uses each one. Look at recent history when you need to distinguish the current design from a legacy exception.
3. Decide where the change belongs. Scan [all four concerns](../../wayne-verify/rules/evidence.md) for constraints to preserve. Include other features bound by the same rule, even when they share no code. Carry those constraints into verification. When building a bet, update its [Context](../../wayne-bet/SKILL.md) as you discover what the goal depends on.
4. If the existing design falls short, name the constraint and reshape the affected part. For a consequential choice, share the precedent and what must stay true in the usual update before editing. Label assumptions. Routine edits need no extra report.

## Example

“`room_counts()` looks similar, but it counts every import for staff. Attendees need the same sessions they see in `titles()`. I'll put `track_counts()` beside it in `programme.py` and leave visibility to `schedule()`. A cancellation must remove the session from the total.”

## Check

Can you point to the code or project rule that explains the choice? Compare the diff with that precedent and account for any departure.
