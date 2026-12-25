---
name: less-code
description: Prefers deleting code over adding it, and settles which clean-code principle wins (KISS, DRY, YAGNI, SOLID, Clean Architecture). Use when changing, refactoring or reviewing existing code, when tempted to add a layer, helper or abstraction, or when a diff keeps growing.
---

# Less code

Every line has to be read, tested and maintained. Try to solve the problem by removing code. Add only what is left over.

## The ladder

Stop at the first step that fully solves the task.

1. **Do nothing.** The behaviour already exists, or nobody needs it.
2. **Delete.** Removing a special case, dead branch, duplicate or pass-through layer fixes it.
3. **Reuse.** Call what the codebase, standard library or an installed dependency already has.
4. **Change in place.** Edit the existing function instead of adding a second one beside it.
5. **Add.** Write the least code that works, and say in one line why steps 1 to 4 were not enough.

When a change needs both, delete first and build on the smaller base.

## Safe to delete?

Delete only with evidence:

- Search for every use: callers, exports, config, templates, tests, reflection, string lookups, scheduled jobs, other repos that import it.
- Read `git log` or `git blame` for why it exists.
- Published API, stored data, wire formats and feature flags may have users you cannot see. Ask, or deprecate first (`deprecation-and-migration`).
- Tests pass before and after. If nothing covers the behaviour, add a test first.

Never delete these to make a diff smaller: input validation at trust boundaries, error handling, security checks, accessibility, tests of real behaviour, or comments that explain why.

Keep unrelated cleanup out of the task's diff. Remove what your change makes unused. List anything else you found.

## When principles conflict

Higher rows win.

| Order | Principle | In practice |
|---|---|---|
| 1 | Correct and safe | Fewer lines never justify a bug |
| 2 | Project conventions | Follow the structure that is there, unless changing it is the task |
| 3 | YAGNI | No options, layers or hooks for a future nobody has asked for |
| 4 | KISS | The version a new reader understands fastest |
| 5 | DRY | One source for each business rule. Similar-looking code with different reasons to change is not duplication |
| 6 | SOLID and Clean Architecture | Add a boundary when there is a real second implementation, an outside system to isolate, or rules worth testing alone |

Three similar lines are better than a wrong abstraction. If a shared helper keeps gaining flags for each caller, inline it and let the callers differ.

A business rule is different: compute a number, status or label in one place, even if only two screens show it.

## Go deeper

Open only what you need:

- [Principles](references/principles.md): what each one means, and how it is misused
- [Refactorings](references/refactorings.md): which move fixes which smell, those that remove code first
- [Architecture](references/architecture.md): how much structure a project needs

## Report

End with the net change in product code and tests, listed separately:

```
Product code: +12 -48. Tests: +20 -0.
Added because: <reason, or "nothing added">
```

A positive number is fine when the task needs it. Never trade clarity, tests or safety for a better number.
