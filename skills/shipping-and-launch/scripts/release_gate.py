#!/usr/bin/env python3
"""Stop a release unless commit, CI, security, backup and rollback are all in order."""
import argparse, os, subprocess, sys, time

SECURITY = os.path.join(os.path.dirname(os.path.realpath(__file__)), "../../security-gate/scripts/security_gate.py")
OK = {"success", "neutral", "skipped"}


def run(cmd, shell=False):
    try:
        p = subprocess.run(cmd, shell=shell, capture_output=True, text=True, timeout=1800)
    except (OSError, subprocess.TimeoutExpired) as err:
        return 1, str(err)
    return p.returncode, (p.stdout if p.returncode == 0 else p.stderr + p.stdout).strip()


def check_commit():
    code, out = run(["git", "status", "--porcelain"])
    if code:
        return False, out
    if out:
        return False, "uncommitted changes"
    code, out = run(["git", "branch", "-r", "--contains", "HEAD"])
    return (True, "clean and pushed") if code == 0 and out else (False, "commit is not on the remote")


def check_ci(command):
    if command:
        code, out = run(command, shell=True)
        return code == 0, out[-200:] or f"exit {code}"
    code, sha = run(["git", "rev-parse", "HEAD"])
    if code:
        return False, sha
    base = f"repos/{{owner}}/{{repo}}/commits/{sha}"
    results = []
    for path, query in (
        ("check-runs", '.check_runs[] | "\\(.conclusion // .status)\\t\\(.name)"'),
        ("status", '.statuses[] | "\\(.state)\\t\\(.context)"'),
    ):
        code, out = run(["gh", "api", "--paginate", f"{base}/{path}", "--jq", query])
        if code:
            return False, f"cannot read CI: {out[-200:]}"
        results += [line.split("\t", 1) for line in out.splitlines() if line]
    bad = [f"{name} ({state})" for state, name in results if state not in OK]
    if bad:
        return False, "not green: " + ", ".join(bad)
    passed = sum(state == "success" for state, _ in results)
    return passed > 0, f"{passed} passed" if passed else "no CI check passed on this commit"


def check_security(a):
    if not a.security_review:
        return False, "no security review given, see the security-gate skill"
    if not os.path.isfile(SECURITY):
        return False, "the security-gate skill is not installed next to this one"
    command = [sys.executable, SECURITY, "--review", a.security_review]
    code, out = run(command + (["--build-dir", a.build_dir] if a.build_dir else []))
    if code == 0:
        return True, "scan clean, checklist settled"
    p = [line[6:] for line in out.splitlines() if line.startswith("FAIL")]
    return False, "; ".join(p) or out[-300:]


def check_backup(a):
    if a.no_data_change:
        return True, "not needed: " + a.no_data_change
    if a.backup_check:
        code, out = run(a.backup_check, shell=True)
        return code == 0, out[-200:] or f"exit {code}"
    if not a.backup:
        return False, "no backup given"
    if not os.path.isfile(a.backup) or not os.path.getsize(a.backup):
        return False, f"missing or empty: {a.backup}"
    hours = (time.time() - os.path.getmtime(a.backup)) / 3600
    return hours <= a.max_age_hours, f"{hours:.1f} hours old, limit {a.max_age_hours:g}"


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--ci-check", help="command that exits 0 when CI is green for HEAD")
    p.add_argument("--security-review", help="finished security checklist, see the security-gate skill")
    p.add_argument("--build-dir", help="folder with the files that users download")
    group = p.add_mutually_exclusive_group()
    group.add_argument("--backup", help="backup file")
    group.add_argument("--backup-check", help="command that exits 0 when a recent backup exists")
    group.add_argument("--no-data-change", metavar="REASON")
    p.add_argument("--max-age-hours", type=float, default=24)
    p.add_argument("--rollback", default="", help="rollback steps, or the file that holds them")
    a = p.parse_args()
    checks = {
        "commit": check_commit(),
        "ci": check_ci(a.ci_check),
        "security": check_security(a),
        "backup": check_backup(a),
        "rollback": (bool(a.rollback.strip()), a.rollback.strip() or "no rollback steps given"),
    }
    for name, (ok, note) in checks.items():
        print(f"{'PASS' if ok else 'FAIL'}  {name}: {note}")
    if not all(ok for ok, _ in checks.values()):
        print("\nDo not deploy.")
        return 1
    print("\nGate passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
