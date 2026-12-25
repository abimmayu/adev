---
name: start-here
description: The main adev workflow, from idea to release, with four gates that show what is still open. Use at the start of any feature, fix, refactor or release, and when unsure which skill to use or two skills overlap.
---

# Start here

Use the smallest set of skills that covers the task. A one-line fix goes straight to the change and its check.

Two rules apply at every step:

- **Prefer deleting to adding.** Follow `less-code`.
- **Stop only for a human decision:** money, naming, brand, permissions, access, destructive or outward-facing actions, or something neither the code nor the docs can answer. Settle everything else yourself and state what you chose.

## Flow

| Step | Do | Skills and agents |
|---|---|---|
| 1. Understand | Find the goal and what already exists | `interview-me` or `brainstorming` |
| 2. Research | One `researcher` per open question, at most 3 at once | `dispatching-parallel-agents`, `source-driven-development` |
| 3. Plan | One page: steps, files, checks, open decisions | `writing-plans`, or the `planner` agent |
| **Gate 1** | **Ready to build** | |
| 4. Build | Small steps, test first, deletions first | `executing-plans` or `subagent-driven-development`, `test-driven-development`, `stack-guide`, `less-code` |
| **Gate 2** | **Fixed everywhere** (bug fixes) | |
| 5. Review | Read the diff yourself, get a fresh reviewer, then look for security holes | `blast-radius`, `requesting-code-review`, `stack-reviewer`, `security-gate` |
| **Gate 3** | **Really works, and is secure** | |
| 6. Finish | Commit, open the pull request | `finishing-a-development-branch` |
| **Gate 4** | **Safe to release** (deploys only) | |
| 7. Release | Deploy, then watch it | `go-live` for a first launch or major release, `shipping-and-launch`, `observability-and-instrumentation` |

A bug starts with `systematic-debugging` and joins at step 4.

## Gates

A gate passes on evidence from this session, not on belief. If an item does not apply, say why.

### When a gate does not pass

Gates inform the user. They do not lock them out.

1. Say what is open, most serious first. For each, give what could happen, in plain words, and the quickest fix.
2. Recommend whether to go on.
3. If the user still wants to go on after hearing this, that is their decision. Use your judgement for the rest: which quick fixes to do first, how to limit the damage, what to watch, and what to come back to. Do not ask the same question again.
4. Record what was left open, and never report the gate as passed.

Asking to deploy is not yet a decision to accept a problem the user has not heard about. If the project's own pipeline or rules block the release, do not work around them.

### Gate 1: ready to build

- [ ] Every open question is answered with a source, or listed as a human decision
- [ ] Every step has a check that can be run
- [ ] The plan says what can be deleted or reused before what gets added
- [ ] For costly or hard-to-undo choices, `doubt-driven-development` has been run

No human decision left: say what you will do and continue, without asking for approval. One left: ask only that.

### Gate 2: fixed everywhere

- [ ] The root cause is named
- [ ] The whole codebase was searched for the same pattern, not only the reported screen
- [ ] Every match is fixed or listed with a reason
- [ ] A test, lint rule or shared function now stops it from coming back

Usual repeat offenders: time zones, raw codes shown to users, rounding, currency, null handling, and permission checks.

### Gate 3: really works, and is secure

- [ ] The real user flow was run from start to finish in the running app, not only in tests
- [ ] The result was checked after a reload, or in the stored data
- [ ] A number, status or label shown in several places matches in all of them, and comes from one source
- [ ] Modules that depend on the change were checked (`module-regression`)
- [ ] `verification-before-completion` was followed
- [ ] `security-gate` passed for this change: the scan is clean and every checklist item has a status with evidence

Nothing can drive the app yet: use `create-verification-skill`. A button does nothing or the state is wrong: use `click-path-audit`.

### Gate 4: safe to release

- [ ] CI is green on the exact commit being released
- [ ] `security-gate` passed for the whole app on this commit, and the user confirmed the settings you cannot see
- [ ] The main pages pass the Lighthouse limits, if there are web pages
- [ ] For a first launch or major release, `go-live` answered go, or go with conditions the user accepted
- [ ] A recent backup exists, if the release can touch data
- [ ] The rollback steps are written down
- [ ] A human has approved this release

Run the release gate script described in `shipping-and-launch`. If it fails, tell the user what is open before anything is deployed.

## Delegating

- `worker` for mechanical pieces, `senior-worker` for logic and debugging.
- At most 3 agents at once, and only on pieces that share no files.
- Give each one its files, what counts as done, and the command that proves it.
- Read the diff and rerun the check before accepting. A report is not evidence.

## When two skills overlap

| Situation | Use | Instead of |
|---|---|---|
| The user's intent is unclear | `interview-me` | `brainstorming` |
| New project, or a spec others must sign off | `spec-driven-development` | `brainstorming` |
| Two sides share an API | `contract-first` | `api-and-interface-design` alone |
| Writing new code | `ponytail` | `less-code` alone |
| Deciding what to remove, or which principle wins | `less-code` | `ponytail` |
| Making existing code easier to read | `code-simplification` | `less-code` alone |
| The root cause of a bug is unknown | `systematic-debugging` | `debugging-and-error-recovery` |
| The change depends on language-specific behaviour | the `stack-reviewer` agent with `stack-guide` | `code-review-and-quality` alone |
| Asking whether a site is ready for the public | `go-live` | `shipping-and-launch` alone |
| Checking whether an app is safe to merge or launch | `security-gate` | `security-and-hardening`, which explains how to build and fix |
| You are the one reviewing a diff | `code-review-and-quality` | `requesting-code-review` |

## When skills disagree

The user's request comes first, then the project's CLAUDE.md or AGENTS.md, then this workflow, then the other skill. Say which one you followed.
