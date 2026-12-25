#!/usr/bin/env python3
"""Report whether commit, CI, security, speed, backup and rollback are in order."""
import argparse, datetime, json, os, statistics, subprocess, sys, time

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
    command += ["--second-review", a.second_review] if a.second_review else []
    command += ["--build-dir", a.build_dir] if a.build_dir else []
    code, out = run(command)
    if code == 0:
        return True, "scan clean, checklist settled"
    p = [line[6:] for line in out.splitlines() if line.startswith("FAIL")]
    return False, "; ".join(p) or out[-300:]


def check_speed(a):
    if a.no_web_page:
        return True, "not needed: " + a.no_web_page
    if not a.lighthouse:
        return False, "no Lighthouse reports given"
    if a.min_performance < 90 and not a.speed_reason:
        return False, "a target below 90 needs --speed-reason"
    pages = {}
    for path in a.lighthouse:
        try:
            with open(path) as f:
                r = json.load(f)
            age = time.time() - datetime.datetime.fromisoformat(r["fetchTime"].replace("Z", "+00:00")).timestamp()
            if r.get("runtimeError") or r["configSettings"]["formFactor"] != "mobile" or age > 86400:
                return False, f"{path}: must be a finished mobile run from the last 24 hours"
            run_ = (r["categories"]["performance"]["score"] * 100, r["audits"]["largest-contentful-paint"]["numericValue"],
                    r["audits"]["cumulative-layout-shift"]["numericValue"], r["fetchTime"])
            pages.setdefault(r["finalDisplayedUrl"], []).append(run_)
        except (OSError, ValueError, KeyError, TypeError) as err:
            return False, f"cannot read {path}: {err!r}"
    notes, ok = [], True
    for url, runs in pages.items():
        if len({r[3] for r in runs}) < 3:
            return False, f"{url} needs 3 different runs"
        score, lcp, cls = (statistics.median(r[i] for r in runs) for i in range(3))
        ok = ok and score >= a.min_performance and lcp <= 2500 and cls <= 0.1
        notes.append(f"{url} score {score:.0f}, LCP {lcp / 1000:.1f} s, CLS {cls:.2f}")
    limit = f"limit {a.min_performance:g}, 2.5 s, 0.10" + (f", lowered: {a.speed_reason}" if a.min_performance < 90 else "")
    return ok, "; ".join(notes) + f" ({limit})"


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
    p.add_argument("--second-review", help="result of the independent security reviewer")
    speed = p.add_mutually_exclusive_group()
    speed.add_argument("--lighthouse", nargs="+", metavar="JSON", help="at least 3 mobile reports for each page")
    speed.add_argument("--no-web-page", metavar="REASON")
    p.add_argument("--min-performance", type=float, default=90)
    p.add_argument("--speed-reason", help="why this project may score below 90")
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
        "speed": check_speed(a),
        "backup": check_backup(a),
        "rollback": (bool(a.rollback.strip()), a.rollback.strip() or "no rollback steps given"),
    }
    for name, (ok, note) in checks.items():
        print(f"{'PASS' if ok else 'FAIL'}  {name}: {note}")
    if not all(ok for ok, _ in checks.values()):
        print("\nNot ready. Tell the user what is open before you deploy.")
        return 1
    print("\nGate passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
