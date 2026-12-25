# Architecture

Use the least structure that keeps business rules easy to find, test and change.

## Pick by need

| Situation | Enough |
|---|---|
| Script, small tool, prototype | One file or a few functions |
| Mostly create, read, update, delete | The framework's own structure |
| Real business rules | Rules in plain functions or types, with input and output at the edges |
| Many rules, several entry points, or outside systems that change | Clean, hexagonal or onion architecture |
| Teams blocked by each other's releases | Modules with clear contracts first, services only if that fails |

Moving up one row later is cheaper than living with layers nobody needed.

## The part worth keeping

Clean, hexagonal and onion architecture share one rule: **dependencies point inward.** Business rules do not import the framework, database, network or UI.

```
entry points (HTTP, CLI, jobs) -> use cases -> business rules
database, vendors, clock       -> implement what the use cases ask for
```

You can follow it without a folder per layer. A pure function that takes data and returns a decision already does.

## Signs of too much

- Adding one field means editing five files that only copy it
- Every interface has one implementation and exists only for mocks
- Repositories that only repeat the ORM
- Mappers between types with the same fields
- You cannot say what a layer decides

Collapse the layer. Keep the boundary if it isolates an outside system.

## Signs of too little

- Business rules inside controllers, components or SQL strings, repeated elsewhere
- A rule cannot be tested without a server or database
- Two screens compute the same number differently
- Changing a vendor means editing business logic

Move the rule to one place, then delete the copies.

## Folders

Group by feature before technical type. Code that changes together should sit together. In an existing project, follow its layout unless restructuring is the task.
