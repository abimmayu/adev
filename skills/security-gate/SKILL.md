---
name: security-gate
description: Checks every security area before code reaches main or production, tells the user which settings to confirm, and tests for weaknesses without causing damage. Use before merging, before deploying, when an app was built quickly with AI, or when asked whether an app is safe to launch.
---

# Security gate

Find the holes before someone else does, and close them without breaking the app.

Every area is checked every time. An item that does not apply still gets a line saying why. Nothing is skipped in silence.

## When

| Moment | Scope |
|---|---|
| Before merging to main | The scan, and the full checklist against the change and the code it touches |
| Before every deploy | The scan, the full checklist against the whole app, safe tests, and the settings the user must confirm |
| Before a first public launch, or a major change to login, payments or personal data | All of that, and recommend a penetration test by a person |

## Steps

### 1. Map the app

List the entry points, roles, stored data, outside services, and anything that moves money. Mark which routes are public. Use the threat model in `security-and-hardening`.

### 2. Run the scan

From the project root, call the script by its absolute path in this skill's folder:

```bash
python3 scripts/security_gate.py --build-dir dist
```

It checks the Git history for secrets (`gitleaks`), dependencies for known vulnerabilities (`osv-scanner`), code for dangerous patterns (`semgrep`), and tracked files that should be private. With `--build-dir` it also checks the built files that users download. A missing tool counts as a failure. Ask before installing one. `osv-scanner` sends package names and versions to osv.dev, and `semgrep` downloads its rules.

### 3. Go through the whole checklist

Open [the checklist](references/checklist.md) and give every item one status:

| Status | Meaning | Evidence to write |
|---|---|---|
| `PASS` | You checked it in this session | File and line, command output or test name |
| `FAIL` | It is wrong | What an attacker can do, and where |
| `ASK` | You cannot see it from here | What the user must check, and where |
| `CONFIRMED` | The user checked it | `by <name>:` and what they saw |
| `ACCEPTED` | The user accepts the risk for now | `by <name> until YYYY-MM-DD:` and the reason |
| `N/A` | It does not apply | Why |

"Looks fine" is not evidence. If you are unsure, use `ASK` or `FAIL`. Only the user can give `CONFIRMED` or `ACCEPTED`. Never fill them in yourself.

For a large app, give areas to `security-auditor` agents, at most 3 at once, and check their evidence yourself.

### 4. Try to break it, safely

Read [safe testing](references/safe-testing.md) first. Test on a local copy with invented data. Reading the code shows what should happen. A test shows what does.

### 5. Get a second opinion

Access, login, business logic and private data (AC, AU, BL and SE) are checked twice. The order matters, because a reviewer who has seen the other result is no longer independent.

First finish steps 3 and 4, write your own result in the format of step 8, and seal it:

```bash
python3 scripts/security_gate.py --seal --review security-review.local.md \
  --second-review security-second.local.md
```

Only then start a fresh `security-auditor` agent. Without agents, use a new session.

- Give it the code, the checklist, the safe testing rules and where to run a test copy.
- Do not give it your review or your conclusions, and tell it not to open them.
- It writes its own file in the format of step 8, for those four areas.

If the two disagree, the item is open. Look at both pieces of evidence, test again, and fix what is wrong. Then ask the same reviewer to check that item again and update its own file. Never edit its file yourself, and never change your result only to match. After a new commit, update your review, seal it again, and have the reviewer update its file.

### 6. Fix

- Fix the cause in the smallest way that works, and search for the same mistake elsewhere.
- Write a test that fails with the hole open and passes once it is closed.
- Run the full test suite and the normal user flow after each fix. A fix that locks out real users is also a failure.
- Ask before changing login, permissions, live settings or stored data, and before rotating a key.

### 7. Tell the user what to set

Show this list even when the code is clean:

```
Please confirm these before we deploy:
1. <setting> in <where to find it>. It should be <value>. Without it, <what could happen>.
```

Use plain words. Ask only for what you could not check yourself.

### 8. Pass the gate

Write the result to a file that Git ignores, because it describes weaknesses:

```
Commit: <full commit hash>

| ID | Status | Evidence |
|---|---|---|
| AC1 | PASS | tests/orders_test.py::test_other_user_gets_404 |
```

Then run:

```bash
python3 scripts/security_gate.py --build-dir dist --review security-review.local.md \
  --second-review security-second.local.md
```

It fails if an item is missing, has no evidence, is still `FAIL` or `ASK`, has an expired acceptance, if the first review was not sealed before the second, if the two disagree, or if a review belongs to another commit. **If it fails, tell the user what is open before you merge or deploy.**

If they still want to go on, that is their choice. Follow "When a gate does not pass" in `start-here`: use your judgement on what to fix first and how to limit the risk, and record what stays open. For a leaked live key, or other people's data or money at risk, say plainly who could be hurt and offer the smallest fix first.

The script cannot judge whether evidence is true. That is your job, and the reviewer's.

## Report

Start with the verdict: ready, or not ready yet. Then list what is open, most serious first, each with its effect in plain words and its fix. End with what was not tested.

Never call an app "100% secure". Say what was checked, how, and what remains.
