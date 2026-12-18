# Build it as if it were day one

If each requirement adds a new design on top of the last, the code accumulates like geological strata. A maintainer has to understand every past design to change today's behavior. Reconsider the old and new requirements together. Reshape the smallest part that can serve them in one coherent design.

## When

A new requirement lands in existing code. Replacing an API, a data model, a schema or a module boundary. A rewrite or migration with phases.

## Do

1. Identify what the existing design still needs to support. If we had known all these requirements on day one, what would we build?
2. Reshape toward that design. Don't add a branch, a flag or a parallel path that keeps the old shape and bolts the new one beside it.
3. When replacing an internal API whose callers can move together, migrate them and remove the old API in the same change. Move tests to the new contract and drop tests that only guarded the old internals.
4. Keep compatibility paths required by external callers or an active migration. Follow the project's deprecation policy. Identify who owns removal and when it is due.
5. In a phased migration, aim each phase at the target design. Don't spend effort making intermediate states smooth with code that will be thrown away. Say up front where temporary breakage is acceptable, keep checks running on the areas being touched, and run the full static and runtime checks when the migration completes.
6. Carry the change through every reference: types, call sites, configs, docs and examples.
7. Persisted data and public APIs change in steps: add, migrate, then remove. Never drop them in one step.

## Example

Bad. Orders gain a "draft" state, added as an `is_draft` flag beside the existing `status` field. Every reader now has to check both.

Good. `draft` becomes a value of `status`. Readers handle one field, and the type checker points at every match that misses the new value.

Bad. `fetch_user_v2` is added and `fetch_user` is kept because three callers still use it.

Good. The three callers move to the new function in the same change, and `fetch_user` is deleted.

## Check

Remove layers that exist only because of the order in which requirements arrived. Search for the old API. Each remaining use must be covered by the migration plan. After removal, none remain. The type checker's exhaustiveness check flags every unhandled new variant.
