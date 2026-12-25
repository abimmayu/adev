# Credits

Most of this collection was written by other people. Thank you to all of them. License texts are in [`licenses/`](licenses/).

| Source | License | Commit | Skills | Agents |
|---|---|---|---|---|
| [Superpowers, Jesse Vincent](https://github.com/obra/superpowers) | MIT | `522986dabe61` | `brainstorming`, `writing-plans`, `executing-plans`, `subagent-driven-development`, `dispatching-parallel-agents`, `systematic-debugging`, `test-driven-development`, `verification-before-completion`, `requesting-code-review`, `receiving-code-review`, `using-git-worktrees`, `finishing-a-development-branch`, `using-superpowers`, `writing-skills` | - |
| [Agent Skills, Addy Osmani](https://github.com/addyosmani/agent-skills) | MIT | `702dac3bb228` | `interview-me`, `spec-driven-development`, `incremental-implementation`, `api-and-interface-design`, `constraint-driven-development`, `source-driven-development`, `code-simplification`, `deprecation-and-migration`, `doubt-driven-development`, `security-and-hardening`, `git-workflow-and-versioning`, `ci-cd-and-automation`, `shipping-and-launch`, `performance-optimization`, `observability-and-instrumentation`, `frontend-ui-engineering`, `accessibility-engineering`, `documentation-and-adrs`, `context-engineering`, `debugging-and-error-recovery`, `planning-and-task-breakdown`, `code-review-and-quality` | `accessibility-auditor`, `code-reviewer`, `security-auditor`, `test-engineer`, `web-performance-auditor` |
| [ECC, Affaan Mustafa](https://github.com/affaan-m/ECC) | MIT | `4adeee6732a1` | `contract-first`, `module-regression`, `test-collaboration`, `click-path-audit`, `browser-qa`, `context-budget`, the guides in `stack-guide/references/`, `e2e-testing` (newer revision, commit not recorded) | `silent-failure-hunter` |
| [pstack, Lauren Tan](https://github.com/cursor/plugins) | MIT | `3f7f415a493a` | `blast-radius`, `create-verification-skill` | - |
| [graphify, Safi Shamsi](https://github.com/safishamsi/graphify) | MIT or Apache-2.0 | `93060102f482` | `graphify` | - |
| [caveman, Julius Brussee](https://github.com/JuliusBrussee/caveman) | MIT or Apache-2.0 | `95227c7c981a` | `caveman` | - |
| [ponytail, DietrichGebert](https://github.com/DietrichGebert/ponytail) | MIT | `c01848810e99` | `ponytail` | - |
| [antislop, Miqdad Badjuber](https://github.com/miqdadbadjuber/anti-slop) | MIT | `1ca0be186298` | `antislop`, `antislop-code` | - |

## Changes from the originals

- `superpowers:<skill>` references now point to `adev:<skill>`.
- `blast-radius` and `create-verification-skill` were adapted from Cursor to Claude Code, and references to skills not included here were removed.
- Links to files that are not included here now point to the original repositories.
- The `stack-guide` references come from ECC skills, rules and reviewer agents. Their frontmatter, a repeated prompt-defense section and links to ECC's common rules were removed.
- `brainstorming` and `writing-plans` wait for approval only when a human decision is open.
- `systematic-debugging` gained a search for the same bug elsewhere, `dispatching-parallel-agents` a limit of 3 agents, and `shipping-and-launch` a release gate with a script.
- Everything else is copied as is.

## Ideas

`less-code` builds on ideas from pstack's laziness and subtraction principles, ponytail, Martin Fowler's *Refactoring*, Robert C. Martin's *Clean Architecture*, and Sandi Metz on wrong abstractions. The text is original.

The checklist in `security-gate` was compared with public lists by [boxed-dev](https://github.com/boxed-dev/vibe-coding-security), [Benav Labs](https://github.com/benavlabs/vibe-check), [AI Builder Logs](https://aibuilderlogs.substack.com/p/30-security-rules-every-ai-assisted), [Hack Safe](https://dev.to/hacksafe/the-vibe-coders-pre-launch-security-checklist-25-checks-for-cursor-lovable-bolt-replit-apps-12i), [Appwrite](https://appwrite.io/blog/post/vibe-coding-security-best-practices), [Aikido](https://aikido.dev/blog/vibe-check-the-vibe-coders-security-checklist) and the [Cloud Security Alliance](https://cloudsecurityalliance.org/articles/secure-vibe-coding-guide), so that common topics are not missed. The wording is our own.

## Original work

- Skills: `start-here`, `less-code`, `security-gate`, `go-live`, and the routing and fallback parts of `stack-guide`
- Agents: `worker`, `senior-worker`, `researcher`, `planner`, `stack-reviewer`
