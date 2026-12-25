# Principles

| Principle | Meaning | Common misuse |
|---|---|---|
| KISS | Choose the simplest thing that works | Skipping edge cases and calling it simple |
| YAGNI | Build it when it is needed | Skipping validation, tests or migrations the task does need |
| DRY | Each piece of knowledge has one home | Merging code that only looks alike |
| WET / rule of three | Wait for the third real copy before abstracting | Applying it to business rules, which need one home from the start |
| AHA (avoid hasty abstractions) | Prefer duplication until the right shape is clear | Never abstracting at all |
| Separation of concerns | Things that change for different reasons live apart | One file per tiny function |
| High cohesion, low coupling | Keep what changes together, together | Splitting by technical type so one feature spans ten folders |
| Composition over inheritance | Combine small parts instead of deep class trees | Wrappers around wrappers |
| Law of Demeter | Talk to direct collaborators, not `a.b.c.d` | Adding pass-through methods just to hide dots |
| Command-query separation | A function changes state or answers a question | Forcing it on atomic operations such as `pop` |
| Fail fast | Report bad input or state where it appears | Crashing on errors the user could recover from |
| Least surprise | Names and behaviour match expectations | Keeping a bad pattern because it is familiar |
| Single source of truth | Derive values instead of syncing copies | Recomputing something expensive on every read |
| Parse, don't validate | Turn raw input into a typed value once, at the edge | Rechecking the same value in every layer |
| Boy Scout rule | Leave code a little better | Hiding unrelated cleanup in a feature diff |

## SOLID, with a brake

| Letter | Use it when | Skip it when |
|---|---|---|
| Single responsibility | One unit changes for two unrelated reasons | The split only creates files that always change together |
| Open/closed | New variants arrive regularly | There are two cases and a plain `if` is clear |
| Liskov substitution | Always, for any subtype | - |
| Interface segregation | Callers depend on methods they never use | Each interface would have one user and one implementation |
| Dependency inversion | The core must not know a database, vendor or clock | The dependency is stable and in-process |

## Clean functions

- A name says what it does. If a comment explains *what*, rename instead.
- One level of abstraction per function.
- Guard clauses instead of nested `if`.
- No boolean flag that switches between two behaviours. Write two functions.
- Return values instead of changing arguments.
- Keep state in the smallest scope that works.
- Length alone is not a problem. A long function that reads top to bottom can beat eight fragments.
