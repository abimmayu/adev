#!/usr/bin/env python3
"""Fail unless the security scan is clean and, with --review, every checklist item is settled."""
import argparse, datetime, json, pathlib, re, subprocess, sys

CHECKLIST = pathlib.Path(__file__).resolve().parent.parent / "references" / "checklist.md"
PRIVATE = re.compile(
    r"(^|/)(\.env(\..+)?|id_(rsa|dsa|ecdsa|ed25519)|.*\.(pem|key|p12|pfx|jks|keystore|sqlite3?|dump)"
    r"|service-?account.*\.json|credentials(\.json)?|\.npmrc|\.pypirc)$", re.I)
TEMPLATE = re.compile(r"\.(example|sample|template|dist)$", re.I)
MANIFEST = re.compile(
    r"(^|/)(package\.json|requirements.*\.txt|pyproject\.toml|Pipfile|Cargo\.toml|go\.mod|composer\.json"
    r"|Gemfile|pubspec\.yaml|pom\.xml|build\.gradle(\.kts)?|.*\.csproj)$")
HIGH = 7.0
SECOND = ("AC", "AU", "BL", "SE")


def run(*cmd):
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
    except FileNotFoundError:
        return 127, "", f"{cmd[0]} is not installed"
    except (OSError, subprocess.TimeoutExpired) as err:
        return 126, "", str(err)
    return p.returncode, p.stdout, p.stderr.strip()[-300:]


def few(items):
    items = sorted(set(items))
    return ", ".join(items[:10]) + (f" and {len(items) - 10} more" if len(items) > 10 else "")


def tracked():
    code, out, err = run("git", "ls-files", "-z")
    if code:
        raise SystemExit(f"FAIL  git: {err}")
    return [f for f in out.split("\0") if f]


def gitleaks(*args):
    code, out, err = run("gitleaks", *args, "--no-banner", "--redact", "--exit-code", "10", "-f", "json", "-r", "-")
    if code == 0:
        return True, "no secrets found"
    if code != 10:
        return False, err or f"gitleaks stopped with exit {code}"
    try:
        return False, "found in " + few(f"{x['File']}:{x['StartLine']}" for x in json.loads(out))
    except (ValueError, KeyError, TypeError):
        return False, "secrets found, run gitleaks for details"


def check_secrets():
    if run("git", "rev-parse", "--verify", "HEAD")[0]:
        return False, "nothing is committed yet, so there is no history to scan"
    if run("git", "rev-parse", "--is-shallow-repository")[1].strip() == "true":
        return False, "shallow clone, fetch the full history first"
    return gitleaks("git", ".")


def check_dependencies(files):
    code, out, err = run("osv-scanner", "scan", "source", "-r", "--format", "json", ".")
    manifests = [f for f in files if MANIFEST.search(f)]
    if code == 128:
        if manifests:
            return False, "nothing could be scanned, is a lockfile missing? " + few(manifests)
        return True, "no dependencies"
    if code not in (0, 1):
        return False, err or f"osv-scanner stopped with exit {code}"
    bad, lower = [], 0
    try:
        for result in json.loads(out).get("results") or []:
            for item in result["packages"]:
                for group in item.get("groups") or []:
                    score = group.get("max_severity")
                    if not score or float(score) >= HIGH:
                        name = item["package"]
                        bad.append(f"{name['name']} {name['version']} ({group['ids'][0]}, {score or 'unrated'})")
                    else:
                        lower += 1
    except (ValueError, KeyError, TypeError, IndexError) as err:
        return False, f"cannot read the osv-scanner result: {err!r}"
    if bad:
        return False, "high, critical or unrated: " + few(bad)
    return True, f"none high or critical, {lower} lower"


def check_code():
    code, out, err = run("semgrep", "scan", "--config", "p/default", "--metrics=off", "--severity", "ERROR", "--json", "--quiet", ".")
    if code not in (0, 1):
        return False, err or f"semgrep stopped with exit {code}"
    try:
        found = [f"{x['path']}:{x['start']['line']} ({x['check_id'].split('.')[-1]})" for x in json.loads(out)["results"]]
    except (ValueError, KeyError, TypeError) as err:
        return False, f"cannot read the semgrep result: {err!r}"
    return not found, few(found) or "no serious findings"


def check_files(files):
    bad = [f for f in files if PRIVATE.search(f) and not TEMPLATE.search(f)]
    return not bad, "should not be in Git: " + few(bad) if bad else "no private files tracked"


def check_build(folder):
    root = pathlib.Path(folder)
    if not root.is_dir() or not any(root.iterdir()):
        return False, f"missing or empty: {folder}"
    maps = [str(p.relative_to(root)) for p in root.rglob("*.map")]
    if maps:
        return False, "source maps: " + few(maps)
    return gitleaks("dir", folder)


def read_rows(text):
    rows, repeated = {}, []
    for name, status, proof in re.findall(r"^\|\s*([A-Z]{2}\d+)\s*\|\s*([^|]*?)\s*\|\s*(.*?)\s*\|?\s*$", text, re.M):
        if name in rows:
            repeated.append(f"{name} listed twice")
        rows[name] = (status, proof)
    return rows, repeated


def problem(status, proof):
    if status in ("PASS", "N/A"):
        return None if len(proof) >= 8 else "has no evidence"
    if status == "CONFIRMED":
        return None if re.match(r"by [^:]+: ?\S", proof) else "does not say who confirmed it"
    if status == "ACCEPTED":
        until = re.match(r"by .+ until (\d{4}-\d\d-\d\d): ?\S", proof)
        try:
            if until and datetime.date.fromisoformat(until[1]) >= datetime.date.today():
                return None
        except ValueError:
            pass
        return "acceptance is incomplete or expired"
    return status or "missing"


def read_review(path):
    try:
        text = pathlib.Path(path).read_text()
    except OSError as err:
        return None, str(err)
    if run("git", "status", "--porcelain", "--untracked-files=no")[1]:
        return None, "uncommitted changes were not reviewed"
    head = run("git", "rev-parse", "HEAD")[1].strip()
    commit = re.search(r"^Commit:\s*([0-9a-f]{40})\s*$", text, re.M)
    if not commit or commit[1] != head:
        return None, f"the review is not for this commit ({head[:12]})"
    return read_rows(text), ""


def verdict(problems, settled):
    if problems:
        return False, f"{len(problems)} open: " + ", ".join(problems[:20]) + (" ..." if len(problems) > 20 else "")
    return True, settled


def check_review(path, ids):
    found, err = read_review(path)
    if not found:
        return False, err
    rows, problems = found
    for name in ids:
        issue = problem(*rows.get(name, ("missing", "")))
        if issue:
            problems.append(f"{name} {issue}")
    return verdict(problems, f"all {len(ids)} items settled")


def sealed_path(path):
    return pathlib.Path(path).with_name("sealed-" + pathlib.Path(path).name)


def seal(path, second_path, ids):
    """Fix the first result before the second reviewer starts, so neither can copy the other."""
    found, err = read_review(path)
    if not found:
        return False, err
    missing = [i for i in ids if not found[0].get(i, ("", ""))[0]]
    if missing:
        return False, "finish the first review before sealing it: " + few(missing)
    if read_review(second_path)[0]:
        return False, "the second review for this commit already exists, so the first one is not independent"
    sealed_path(path).write_text(pathlib.Path(path).read_text())
    return True, "sealed, now start the second reviewer"


def check_second(path, first_path, ids):
    """A fresh reviewer must reach the same result on the riskiest areas."""
    if not path:
        return False, "no second review given, see the skill"
    first, err = read_review(first_path)
    second, err2 = read_review(path)
    sealed, err3 = read_review(sealed_path(first_path))
    if not first or not second:
        return False, err or err2
    if not sealed:
        return False, f"the first review was not sealed before the second one: {err3}"
    if sealed_path(first_path).stat().st_mtime_ns >= pathlib.Path(path).stat().st_mtime_ns:
        return False, "the second review is older than the sealed first one"
    rows, problems = second
    ids = [i for i in ids if i[:2] in SECOND]
    for name in ids:
        status, proof = rows.get(name, ("missing", ""))
        decided = first[0].get(name, ("", ""))[0]
        if status in ("ASK", "FAIL") and status == decided:
            continue  # both agree that it is open, and the first review already reports it
        if status == "ASK" and decided in ("CONFIRMED", "ACCEPTED") or status == "FAIL" and decided == "ACCEPTED":
            continue
        settled = status in ("PASS", "N/A") and decided not in ("FAIL", "ASK")
        issue = problem(status, proof) if settled else f"{status} but the first review says {decided or 'nothing'}"
        if issue:
            problems.append(f"{name} {issue}")
    changed = sum(sealed[0].get(i, ("",))[0] != first[0].get(i, ("",))[0] for i in ids)
    return verdict(problems, f"agrees on {len(ids)} items, {changed} changed in the first review since it was sealed")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--build-dir", help="folder with the files that users download")
    p.add_argument("--review", help="finished checklist, see the skill")
    p.add_argument("--second-review", help="result of the independent reviewer, needed with --review")
    p.add_argument("--seal", action="store_true", help="fix the first review before the second reviewer starts")
    a = p.parse_args()
    ids = re.findall(r"^\| ([A-Z]{2}\d+) \|", CHECKLIST.read_text(), re.M)
    if a.seal:
        if not a.review or not a.second_review:
            p.error("--seal needs --review and --second-review")
        ok, note = seal(a.review, a.second_review, ids)
        print(f"{'PASS' if ok else 'FAIL'}  seal: {note}")
        return 0 if ok else 1
    files = tracked()
    checks = {
        "secrets": check_secrets(),
        "dependencies": check_dependencies(files),
        "code": check_code(),
        "files": check_files(files),
    }
    if a.build_dir:
        checks["build"] = check_build(a.build_dir)
    if a.review:
        checks["review"] = check_review(a.review, ids)
        checks["second"] = check_second(a.second_review, a.review, ids)
    for name, (ok, note) in checks.items():
        print(f"{'PASS' if ok else 'FAIL'}  {name}: {note}")
    if not all(ok for ok, _ in checks.values()):
        print("\nNot ready. Tell the user what is open before you merge or deploy.")
        return 1
    print("\nSecurity gate passed." if a.review else "\nScan passed. The checklist was not checked.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
