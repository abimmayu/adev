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

- `superpowers:<skill>` references now point to `a-dev:<skill>`.
- `blast-radius` and `create-verification-skill` were adapted from Cursor to Claude Code, and references to skills not included here were removed.
- Links to files that are not included here now point to the original repositories.
- The `stack-guide` references come from ECC skills, rules and reviewer agents. Their frontmatter, a repeated prompt-defense section and links to ECC's common rules were removed.
- Everything else is copied as is.

## Original work

- Skills: `start-here`, and the routing and fallback parts of `stack-guide`
- Agents: `worker`, `senior-worker`, `researcher`, `planner`, `stack-reviewer`
