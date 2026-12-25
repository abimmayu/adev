---
name: go-live
description: Decides whether a website or app is ready to go live, beyond security - load, recovery, monitoring, browsers, domain, legal and the people on call. Use before a first public launch, a relaunch, a domain move or a major release, or when asked "can we go live?" or "what is still missing before launch?".
---

# Go live

End with one answer: **go**, **go with conditions**, or **no-go**.

This skill adds what the other gates do not cover. It does not replace them.

## 1. Choose the level

Pick `page`, `app` or `critical` from the table in [the checklist](references/checklist.md). Accounts or stored user data mean at least `app`. Money or sensitive data mean `critical`. Tell the user which level you chose and why.

## 2. Go through the checklist

Give every item for that level a status, with the same meanings as in `security-gate`: `PASS`, `FAIL`, `ASK`, `CONFIRMED`, `ACCEPTED` or `N/A`. Each needs evidence. Only the user can give `CONFIRMED` or `ACCEPTED`.

Load tests, broken connections and restarts belong on staging or a test copy, never on production. Ask before a load test, because the host may charge for it or forbid it. Follow the safe testing rules in `security-gate`.

You are not a lawyer. For legal items, report what the site does and what is missing, and leave the judgement to a qualified person.

## 3. Ask the user once

Collect everything only the user can know into one short list, most important first. Say where to look and what a good answer is.

## 4. Decide

Write the result to a file that Git ignores:

```
Commit: <full commit hash>

| ID | Status | Evidence |
|---|---|---|
| WB1 | PASS | Checkout finished in Chrome 143, Safari 26, Firefox 146 and on an iPhone |
```

Call the script by its absolute path in this skill's folder, from the project root:

```bash
python3 scripts/go_live.py --level app --review go-live.local.md
```

| Result | Meaning |
|---|---|
| `GO` | Every item is settled |
| `GO WITH CONDITIONS` | The user accepted some risks. List each with its end date and owner |
| `NO-GO` | Something is missing, failed or unanswered |

The answer covers this checklist only. Before the release, also run the release gate in `shipping-and-launch`, which includes `security-gate` and speed.

`NO-GO` is your advice, not a lock. Say what is open and what it could cost. If the user still wants to launch, use your judgement on how to do it with the least risk, such as a smaller audience, a quieter time or one quick fix first, and record what stays open.

## 5. After the launch

Run the checks listed in RO1 straight away, starting with the main user flow. Watch errors, response times and the key business number for the first hour. Roll back first and look for the cause afterwards if the main flow is broken.

## Report

Start with the answer. Then list what speaks against the launch, what the user must confirm, the accepted risks, and what was not tested. Use plain words and give each open item its effect on users.
