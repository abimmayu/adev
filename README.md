<div align="center">

# adev

**Coding skills and agents for Claude Code that work in any language, from first idea to release.**

<img alt="skills: 55" src="https://img.shields.io/badge/skills-55-1f6feb"> <img alt="agents: 11" src="https://img.shields.io/badge/agents-11-1f6feb"> <img alt="made for: Claude Code" src="https://img.shields.io/badge/made_for-Claude_Code-d97757"> <img alt="original work: MIT" src="https://img.shields.io/badge/original_work-MIT-2da44e">

[Install](#install) · [How it works](#how-it-works) · [Skills](#skills) · [Agents](#agents) · [For AI agents](#for-ai-agents)

</div>

adev gives Claude Code a way of working: plan first, prefer deleting code to adding it, and show evidence before calling anything done.

Most of the skills come from open collections. The workflow, its four gates, `less-code`, `security-gate`, `go-live` and the language routing in `stack-guide` were made for this repository.

## Install

In Claude Code, run:

```
/plugin marketplace add abimmayu/adev
/plugin install adev@adev
```

Then ask for the guide by name:

```
Use adev:start-here. I want to add password reset to this app.
```

To use one skill without the rest, copy its folder from `skills/` to `~/.claude/skills/`.

> [!NOTE]
> Superpowers and ECC contain some of the same skills. If you have either one installed, disable it or this plugin to avoid duplicates.

## How it works

```mermaid
flowchart TD
    idea([Idea]) --> plan[Research and plan]
    bug([Bug]) --> cause[Find the root cause]
    plan -->|Gate 1: ready to build| build[Build and test]
    cause --> build
    build -->|Gate 2: fixed everywhere| review[Review]
    review -->|Gate 3: works and is secure| finish[Commit and open a PR]
    finish -->|Gate 4: safe to release| ship([Release])
```

At each gate, Claude shows evidence or tells you what is still open:

| Gate | What it asks for |
|---|---|
| 1. Ready to build | Open questions are answered and every step has a check |
| 2. Fixed everywhere | For a bug, the whole codebase was searched for the same mistake |
| 3. Works and is secure | The real user flow was run from start to finish, and the change passed the security check |
| 4. Safe to release | CI is green, the whole app passed the security check, the main pages are fast enough, a recent backup exists and the rollback is written down |

The gates advise you. If something is open, Claude explains what could go wrong and suggests the quickest fix. If you still want to go on, it does so with as little risk as it can, and records what was left open.

Two rules apply at every step. Claude looks for code to delete before it adds any, and it stops for you only when a decision needs a person, such as money, naming, access or anything destructive.

A [script](skills/shipping-and-launch/scripts/release_gate.py) checks the last gate. To enforce it, make the script the first step of your deployment. It cannot tell whether a backup restores, so test that separately.

### Security

[`security-gate`](skills/security-gate/SKILL.md) goes through [112 checks](skills/security-gate/references/checklist.md) before code reaches main or production. They cover access, login, input, business logic, secrets, dependencies, production settings, AI features, AI coding tools, mobile apps, operations, and mistakes common in quickly built apps.

- Every item needs evidence or a reason why it does not apply. Nothing is skipped in silence.
- A second reviewer checks access, login, business logic and private data without seeing the first result, which is sealed before the second review starts. If they disagree, the item stays open.
- Claude lists the settings it cannot see, such as multi-factor login or spending alerts, and asks you to confirm them.
- It looks for holes on a test copy with invented data, and never runs attacks on a live system.

It needs `gitleaks`, `osv-scanner` and `semgrep`. It lowers the risk but cannot prove that an app is secure. For a public launch that handles money or personal data, have a person test it too.

### Going live

[`go-live`](skills/go-live/SKILL.md) covers what else a launch needs: [45 checks](skills/go-live/references/checklist.md) on browsers, domain, load, recovery, monitoring, legal pages, and who is on call. A simple page needs fewer checks than an app that handles money. The answer is go, go with conditions, or no-go.

The release gate also reads Lighthouse reports. By default, a page needs a mobile performance score of 90, with LCP up to 2.5 seconds and CLS up to 0.1.

## Languages

`stack-guide` has guides for these stacks:

| Area | Covered |
|---|---|
| Systems | Rust, Go, C++ |
| Web | TypeScript, JavaScript, React, Next.js, Vue, Nuxt, Angular |
| Backend | Python, Django, FastAPI, Java, Spring Boot, Quarkus, Ktor, PHP, Laravel, Ruby, Rails, C#, .NET, F#, Perl |
| Mobile | React Native, Kotlin, Android, Swift, SwiftUI, Dart, Flutter |
| Games | Godot (GDScript) |
| Data and infrastructure | Databases, containers, infrastructure |

For any other language, it works from the project's own code and the official documentation.

## Skills

Claude picks a skill when its description fits the task. You can also call one by name, for example `adev:systematic-debugging`.

### Plan

| Skill | What it does |
|---|---|
| [`brainstorming`](skills/brainstorming/SKILL.md) | Talks through what you want and why before anything is built |
| [`interview-me`](skills/interview-me/SKILL.md) | Asks one question at a time until your intent is clear |
| [`spec-driven-development`](skills/spec-driven-development/SKILL.md) | Writes a spec before the code |
| [`writing-plans`](skills/writing-plans/SKILL.md) | Turns a spec into a step-by-step plan |
| [`planning-and-task-breakdown`](skills/planning-and-task-breakdown/SKILL.md) | Splits large work into ordered tasks |

### Build

| Skill | What it does |
|---|---|
| [`incremental-implementation`](skills/incremental-implementation/SKILL.md) | Builds in thin slices that can each be checked |
| [`api-and-interface-design`](skills/api-and-interface-design/SKILL.md) | Designs APIs and module boundaries that stay stable |
| [`contract-first`](skills/contract-first/SKILL.md) | Agrees on one machine-checkable contract before both sides build |
| [`constraint-driven-development`](skills/constraint-driven-development/SKILL.md) | Writes down the project's quality bar and keeps agents from lowering it |
| [`source-driven-development`](skills/source-driven-development/SKILL.md) | Checks decisions against official documentation |
| [`executing-plans`](skills/executing-plans/SKILL.md) | Carries out a plan in the current session |
| [`ponytail`](skills/ponytail/SKILL.md) | Finds the smallest change that fully solves the task |
| [`less-code`](skills/less-code/SKILL.md) | Deletes before adding, and settles conflicts between KISS, DRY, YAGNI and SOLID |

### Any language

| Skill | What it does |
|---|---|
| [`stack-guide`](skills/stack-guide/SKILL.md) | Detects your stack and opens only the guide it needs |

### Delegate

| Skill | What it does |
|---|---|
| [`subagent-driven-development`](skills/subagent-driven-development/SKILL.md) | Gives each task to a fresh subagent and reviews the result |
| [`dispatching-parallel-agents`](skills/dispatching-parallel-agents/SKILL.md) | Runs independent tasks at the same time |

### Understand and refactor

| Skill | What it does |
|---|---|
| [`graphify`](skills/graphify/SKILL.md) | Builds a knowledge graph of a codebase and answers questions from it |
| [`code-simplification`](skills/code-simplification/SKILL.md) | Makes code easier to read without changing what it does |
| [`deprecation-and-migration`](skills/deprecation-and-migration/SKILL.md) | Removes old systems and moves their users across |

### Debug

| Skill | What it does |
|---|---|
| [`systematic-debugging`](skills/systematic-debugging/SKILL.md) | Finds the root cause before proposing a fix |
| [`debugging-and-error-recovery`](skills/debugging-and-error-recovery/SKILL.md) | Works through failing tests, broken builds and unexpected errors |

### Test

| Skill | What it does |
|---|---|
| [`test-driven-development`](skills/test-driven-development/SKILL.md) | Writes the failing test first |
| [`e2e-testing`](skills/e2e-testing/SKILL.md) | Playwright tests for whole user flows |
| [`browser-qa`](skills/browser-qa/SKILL.md) | Checks a deployed page in a real browser |
| [`click-path-audit`](skills/click-path-audit/SKILL.md) | Follows each button through every state change it causes |
| [`module-regression`](skills/module-regression/SKILL.md) | Records which modules depend on each other and how to check them |
| [`test-collaboration`](skills/test-collaboration/SKILL.md) | Links tests to requirements, risks and past bugs |
| [`create-verification-skill`](skills/create-verification-skill/SKILL.md) | Creates a skill that drives your own app as a user would |
| [`verification-before-completion`](skills/verification-before-completion/SKILL.md) | Requires proof before work is called done |

### Review

| Skill | What it does |
|---|---|
| [`code-review-and-quality`](skills/code-review-and-quality/SKILL.md) | Reviews a change for correctness, design, security and speed |
| [`requesting-code-review`](skills/requesting-code-review/SKILL.md) | Gets a fresh reviewer to look at your work |
| [`receiving-code-review`](skills/receiving-code-review/SKILL.md) | Checks review feedback before acting on it |
| [`doubt-driven-development`](skills/doubt-driven-development/SKILL.md) | Has a fresh reviewer challenge important decisions |
| [`blast-radius`](skills/blast-radius/SKILL.md) | Finds what a change could break outside the diff |
| [`security-gate`](skills/security-gate/SKILL.md) | Checks every security area before a merge or release, and shows what is still open |
| [`security-and-hardening`](skills/security-and-hardening/SKILL.md) | Hardens input handling, authentication and data storage |

### Ship

| Skill | What it does |
|---|---|
| [`git-workflow-and-versioning`](skills/git-workflow-and-versioning/SKILL.md) | Keeps commits, branches and conflicts in order |
| [`using-git-worktrees`](skills/using-git-worktrees/SKILL.md) | Gives a feature its own isolated workspace |
| [`finishing-a-development-branch`](skills/finishing-a-development-branch/SKILL.md) | Decides how finished work gets merged |
| [`ci-cd-and-automation`](skills/ci-cd-and-automation/SKILL.md) | Sets up build, test and deployment pipelines |
| [`go-live`](skills/go-live/SKILL.md) | Decides whether a site or app is ready for the public |
| [`shipping-and-launch`](skills/shipping-and-launch/SKILL.md) | Prepares a production release, including rollback |
| [`performance-optimization`](skills/performance-optimization/SKILL.md) | Measures and fixes slow pages, queries and services |
| [`observability-and-instrumentation`](skills/observability-and-instrumentation/SKILL.md) | Adds logs, metrics, traces and alerts |

### Frontend

| Skill | What it does |
|---|---|
| [`frontend-ui-engineering`](skills/frontend-ui-engineering/SKILL.md) | Builds responsive, accessible interfaces |
| [`accessibility-engineering`](skills/accessibility-engineering/SKILL.md) | Audits an interface against WCAG 2.2 AA and fixes what fails |

### Write

| Skill | What it does |
|---|---|
| [`antislop`](skills/antislop/SKILL.md) | The core rules against generic AI output |
| [`antislop-code`](skills/antislop-code/SKILL.md) | Removes empty code comments and keeps the useful ones |
| [`documentation-and-adrs`](skills/documentation-and-adrs/SKILL.md) | Records decisions and finds outdated documentation |
| [`caveman`](skills/caveman/SKILL.md) | Answers in very few words |

### Skills and context

| Skill | What it does |
|---|---|
| [`start-here`](skills/start-here/SKILL.md) | Picks the right skill and gives the order of work |
| [`using-superpowers`](skills/using-superpowers/SKILL.md) | Makes Claude look for a fitting skill before it replies |
| [`writing-skills`](skills/writing-skills/SKILL.md) | Creates and tests new skills |
| [`context-engineering`](skills/context-engineering/SKILL.md) | Chooses what an agent should read for a task |
| [`context-budget`](skills/context-budget/SKILL.md) | Shows how much context is in use |

## Agents

Agents work in their own context and report back.

| Agent | What it does |
|---|---|
| [`planner`](agents/planner.md) | Writes a one-page plan from the research |
| [`researcher`](agents/researcher.md) | Answers one question with sources. Read-only |
| [`worker`](agents/worker.md) | Does clearly specified, mechanical work |
| [`senior-worker`](agents/senior-worker.md) | Handles business logic and debugging across files |
| [`code-reviewer`](agents/code-reviewer.md) | Reviews correctness, readability, architecture, security and performance |
| [`stack-reviewer`](agents/stack-reviewer.md) | Reviews a diff against the habits and pitfalls of its own language |
| [`security-auditor`](agents/security-auditor.md) | Looks for vulnerabilities and models threats |
| [`silent-failure-hunter`](agents/silent-failure-hunter.md) | Finds swallowed errors and bad fallbacks |
| [`test-engineer`](agents/test-engineer.md) | Designs test suites and checks coverage |
| [`accessibility-auditor`](agents/accessibility-auditor.md) | Reviews keyboard, screen reader and WCAG support |
| [`web-performance-auditor`](agents/web-performance-auditor.md) | Reviews Core Web Vitals, loading and rendering |

## For AI agents

Read this section if you are an AI agent working with this repository.

1. Open [`skills/start-here/SKILL.md`](skills/start-here/SKILL.md) first. It gives the order of work and settles overlaps between skills.
2. Read a skill's full `SKILL.md` before following it. The tables above are only summaries.
3. Open files in a skill's `references/` folder only when the skill points to them.
4. Load the fewest skills that cover the task. A one-line fix needs a change and a check.
5. When instructions conflict, follow the user first, then the project's `CLAUDE.md` or `AGENTS.md`, then the skill.

## Good to know

- The plugin installs no hooks, so nothing runs on its own.
- Skill and agent descriptions add about 4,900 tokens to every session. Full skills load only when used.
- `graphify` needs its own command-line tool.
- Some general skills still use JavaScript in their examples. The method applies to other languages.
- Skills are copies and do not update themselves. CREDITS.md records the commit each one came from, where known.

## Repository layout

```
skills/<name>/SKILL.md   one folder per skill, with its references and scripts
agents/<name>.md         one file per agent
scripts/check.py         checks names, credits, README entries and references
CREDITS.md               source, license and commit of every borrowed skill
licenses/                license texts of the original projects
```

## Changing something

Run these before you commit:

```bash
python3 scripts/check.py
python3 skills/security-gate/scripts/test_security_gate.py
python3 skills/shipping-and-launch/scripts/test_release_gate.py
python3 skills/go-live/scripts/test_go_live.py
```

A new third-party skill needs a clear license, a row in CREDITS.md and an entry in this README.

## Credits and license

Most of these skills were written by other people. [CREDITS.md](CREDITS.md) names each author, source and license, and lists what was changed. Work original to this repository is under the [MIT License](LICENSE).
