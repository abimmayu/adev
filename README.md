# adev

Coding skills and agents for Claude Code that work in any language, from first idea to release.

53 skills and 11 agents. Most are picked from the best open collections, with one guide on which to use when.

## Install

In Claude Code:

```
/plugin marketplace add abimmayu/adev
/plugin install adev@adev
```

To take a single skill, copy its folder from `skills/` into `~/.claude/skills/`.

If you already have Superpowers or ECC installed, you will get some skills twice. Disable one of them.

## Where to begin

Ask Claude to use `adev:start-here`. It runs the workflow from idea to release and says which skill wins when two overlap.

## How it works

Two rules apply throughout: **delete before you add**, and **stop only for a human decision**. Four gates need evidence to pass:

1. **Ready to build:** questions answered, every step has a check.
2. **Fixed everywhere:** the same bug was searched for across the whole codebase.
3. **Really works:** the real user flow was run, not only the tests.
4. **Safe to release:** CI green, recent backup, rollback written. [A script](skills/shipping-and-launch/scripts/release_gate.py) checks this one.

## Skills

| Stage | Skills |
|---|---|
| Plan | [`brainstorming`](skills/brainstorming/SKILL.md), [`interview-me`](skills/interview-me/SKILL.md), [`spec-driven-development`](skills/spec-driven-development/SKILL.md), [`writing-plans`](skills/writing-plans/SKILL.md), [`planning-and-task-breakdown`](skills/planning-and-task-breakdown/SKILL.md) |
| Build | [`incremental-implementation`](skills/incremental-implementation/SKILL.md), [`api-and-interface-design`](skills/api-and-interface-design/SKILL.md), [`contract-first`](skills/contract-first/SKILL.md), [`constraint-driven-development`](skills/constraint-driven-development/SKILL.md), [`source-driven-development`](skills/source-driven-development/SKILL.md), [`executing-plans`](skills/executing-plans/SKILL.md), [`ponytail`](skills/ponytail/SKILL.md), [`less-code`](skills/less-code/SKILL.md) |
| Any language | [`stack-guide`](skills/stack-guide/SKILL.md) |
| Delegate | [`subagent-driven-development`](skills/subagent-driven-development/SKILL.md), [`dispatching-parallel-agents`](skills/dispatching-parallel-agents/SKILL.md) |
| Understand and refactor | [`graphify`](skills/graphify/SKILL.md), [`code-simplification`](skills/code-simplification/SKILL.md), [`deprecation-and-migration`](skills/deprecation-and-migration/SKILL.md) |
| Debug | [`systematic-debugging`](skills/systematic-debugging/SKILL.md), [`debugging-and-error-recovery`](skills/debugging-and-error-recovery/SKILL.md) |
| Test | [`test-driven-development`](skills/test-driven-development/SKILL.md), [`e2e-testing`](skills/e2e-testing/SKILL.md), [`browser-qa`](skills/browser-qa/SKILL.md), [`click-path-audit`](skills/click-path-audit/SKILL.md), [`module-regression`](skills/module-regression/SKILL.md), [`test-collaboration`](skills/test-collaboration/SKILL.md), [`create-verification-skill`](skills/create-verification-skill/SKILL.md), [`verification-before-completion`](skills/verification-before-completion/SKILL.md) |
| Review | [`code-review-and-quality`](skills/code-review-and-quality/SKILL.md), [`requesting-code-review`](skills/requesting-code-review/SKILL.md), [`receiving-code-review`](skills/receiving-code-review/SKILL.md), [`doubt-driven-development`](skills/doubt-driven-development/SKILL.md), [`blast-radius`](skills/blast-radius/SKILL.md), [`security-and-hardening`](skills/security-and-hardening/SKILL.md) |
| Ship | [`git-workflow-and-versioning`](skills/git-workflow-and-versioning/SKILL.md), [`using-git-worktrees`](skills/using-git-worktrees/SKILL.md), [`finishing-a-development-branch`](skills/finishing-a-development-branch/SKILL.md), [`ci-cd-and-automation`](skills/ci-cd-and-automation/SKILL.md), [`shipping-and-launch`](skills/shipping-and-launch/SKILL.md), [`performance-optimization`](skills/performance-optimization/SKILL.md), [`observability-and-instrumentation`](skills/observability-and-instrumentation/SKILL.md) |
| Frontend | [`frontend-ui-engineering`](skills/frontend-ui-engineering/SKILL.md), [`accessibility-engineering`](skills/accessibility-engineering/SKILL.md) |
| Write | [`antislop`](skills/antislop/SKILL.md), [`antislop-code`](skills/antislop-code/SKILL.md), [`documentation-and-adrs`](skills/documentation-and-adrs/SKILL.md), [`caveman`](skills/caveman/SKILL.md) |
| Skills and context | [`start-here`](skills/start-here/SKILL.md), [`using-superpowers`](skills/using-superpowers/SKILL.md), [`writing-skills`](skills/writing-skills/SKILL.md), [`context-engineering`](skills/context-engineering/SKILL.md), [`context-budget`](skills/context-budget/SKILL.md) |

## Languages

`stack-guide` detects the project's stack and opens only the guide it needs, so many languages cost one skill description.

Rust, Go, TypeScript and JavaScript, React, Next.js and React Native, Vue and Nuxt, Angular, Python, Django and FastAPI, Java, Spring Boot and Quarkus, Kotlin, Ktor and Android, Swift and SwiftUI, Dart and Flutter, PHP and Laravel, Ruby and Rails, C# and .NET, F#, C++, Perl, Godot (GDScript), Databases, Containers and infrastructure.

For any other language it gives a fallback method based on the project's own code and the official docs.

## Agents

[`accessibility-auditor`](agents/accessibility-auditor.md), [`code-reviewer`](agents/code-reviewer.md), [`planner`](agents/planner.md), [`researcher`](agents/researcher.md), [`security-auditor`](agents/security-auditor.md), [`senior-worker`](agents/senior-worker.md), [`silent-failure-hunter`](agents/silent-failure-hunter.md), [`stack-reviewer`](agents/stack-reviewer.md), [`test-engineer`](agents/test-engineer.md), [`web-performance-auditor`](agents/web-performance-auditor.md), [`worker`](agents/worker.md)

## Good to know

- No hooks are installed, so nothing runs by itself.
- `graphify` needs its own command-line tool.
- Skills are copies pinned to the commits in [CREDITS.md](CREDITS.md). They do not update themselves.

## Contributing

Run `python3 scripts/check.py` before opening a pull request. New third-party skills need a clear license and an entry in CREDITS.md.

## License

Original work is MIT. Third-party skills keep their own licenses, listed in [CREDITS.md](CREDITS.md).
