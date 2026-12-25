---
name: start-here
description: Picks the right a-dev skill when several could fit, and gives the order from idea to release. Use when unsure which skill to use, or when two skills overlap.
---

# Start here

Use the smallest set of skills that covers the task. A one-line fix does not need the whole chain.

## Order for a feature

1. `brainstorming`, then `writing-plans`
2. `executing-plans`, or `subagent-driven-development` when tasks are independent
3. `test-driven-development` while coding, plus `stack-guide` for your language
4. `blast-radius` and `requesting-code-review`
5. `verification-before-completion`
6. `finishing-a-development-branch`, then `shipping-and-launch` for production

For a bug, start with `systematic-debugging`, then go to step 3.

## When two skills overlap

| Situation | Use | Instead of |
|---|---|---|
| The user's intent is unclear | `interview-me` | `brainstorming` |
| New project, or a spec others must sign off | `spec-driven-development` | `brainstorming` |
| Two sides share an API | `contract-first` | `api-and-interface-design` alone |
| Tests pass but a real flow breaks | `click-path-audit`, then `e2e-testing` | more unit tests |
| A fix keeps coming back elsewhere | `module-regression` | a one-off test |
| Nothing can drive the real app yet | `create-verification-skill` | manual checking |
| The root cause of a bug is unknown | `systematic-debugging` | `debugging-and-error-recovery` |
| The change depends on language-specific behaviour | the `stack-reviewer` agent with `stack-guide` | `code-review-and-quality` alone |
| You are the one reviewing a diff | `code-review-and-quality` | `requesting-code-review` |

## When skills disagree

The user's request comes first, then the project's CLAUDE.md or AGENTS.md, then the skill. If two skills still conflict, follow the one more specific to the task and say which one you followed.
