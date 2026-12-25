# Refactorings

A refactoring changes structure and keeps behaviour. Names follow Martin Fowler's catalogue where one exists.

## How

1. Have passing tests for the behaviour. If there are none, write a few that record what it does now.
2. Make one move. Run the tests. Commit.
3. Keep refactoring and behaviour changes in separate commits.
4. If tests break and the reason is not obvious, undo and take a smaller step.

## Moves that remove code. Try these first

| Smell | Move |
|---|---|
| Code nobody calls | Remove Dead Code |
| Wrapper that only forwards | Inline Function, Remove Middle Man |
| Class that does almost nothing | Inline Class |
| Subclass or interface with one implementation and no boundary to protect | Collapse Hierarchy, inline the interface |
| Parameter or option always given the same value | Remove Parameter |
| Variable used once that adds no meaning | Inline Variable |
| Stored value that can be computed | Replace Derived Variable with Query |
| Helper full of flags for different callers | Inline it, delete the unused branches in each copy |
| Old and new version side by side | Move the callers, delete the old one |
| Hand-written version of a library feature | Substitute Algorithm |
| Same check in every layer | Check once at the boundary, delete the rest |

## Moves that reshape

| Smell | Move |
|---|---|
| Deep nesting | Replace Nested Conditional with Guard Clauses |
| Same business rule in several places | Extract Function, then replace every copy |
| Long function mixing steps | Split Phase, Extract Function |
| Same group of values passed around | Introduce Parameter Object |
| Raw string or number with rules attached | Replace Primitive with Object |
| Same `switch` on a type in several places | Replace Conditional with Polymorphism, or one lookup table |
| Function uses another module's data more than its own | Move Function |
| One change touches many files | Move the related parts together |
| One module changes for unrelated reasons | Split Phase, Extract Class |
| Loop doing three jobs | Split Loop, then a pipeline if it reads better |
| Function both answers and changes state | Separate Query from Modifier |
| Mutable data shared widely | Encapsulate Variable, or stop sharing it |

Extracting adds lines. Do it when it removes a duplicate rule or makes a hard part readable, not to meet a length limit.

## Large changes

- **Branch by abstraction:** put a seam in front of the old part, build the new one behind it, switch, then delete both the old part and the seam.
- **Strangler fig:** move one route or feature at a time until the old system has no traffic, then delete it.
- **Expand and contract:** for schemas and APIs, add the new shape, move readers and writers, then remove the old shape.

All three end with a deletion. Put that step in the plan, or it will not happen.
