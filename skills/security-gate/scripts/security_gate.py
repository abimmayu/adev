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


def check_review(path):
    try:
        text = pathlib.Path(path).read_text()
    except OSError as err:
        return False, str(err)
    if run("git", "status", "--porcelain", "--untracked-files=no")[1]:
        return False, "uncommitted changes were not reviewed"
    head = run("git", "rev-parse", "HEAD")[1].strip()
    commit = re.search(r"^Commit:\s*([0-9a-f]{40})\s*$", text, re.M)
    if not commit or commit[1] != head:
        return False, f"the review is not for this commit ({head[:12]})"
    ids = re.findall(r"^\| ([A-Z]{2}\d+) \|", CHECKLIST.read_text(), re.M)
    rows, problems = {}, []
    for name, status, proof in re.findall(r"^\|\s*([A-Z]{2}\d+)\s*\|\s*([^|]*?)\s*\|\s*(.*?)\s*\|?\s*$", text, re.M):
        if name in rows:
            problems.append(f"{name} listed twice")
        rows[name] = (status, proof)
    for name in ids:
        status, proof = rows.get(name, ("missing", ""))
        if status in ("PASS", "N/A"):
            if len(proof) < 8:
                problems.append(f"{name} has no evidence")
        elif status == "CONFIRMED":
            if not re.match(r"by [^:]+: ?\S", proof):
                problems.append(f"{name} does not say who confirmed it")
        elif status == "ACCEPTED":
            until = re.match(r"by .+ until (\d{4}-\d\d-\d\d): ?\S", proof)
            try:
                valid = until and datetime.date.fromisoformat(until[1]) >= datetime.date.today()
            except ValueError:
                valid = False
            if not valid:
                problems.append(f"{name} acceptance is incomplete or expired")
        else:
            problems.append(f"{name} {status or 'missing'}")
    if problems:
        return False, f"{len(problems)} open: " + ", ".join(problems[:20]) + (" ..." if len(problems) > 20 else "")
    return True, f"all {len(ids)} items settled"


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--build-dir", help="folder with the files that users download")
    p.add_argument("--review", help="finished checklist, see the skill")
    a = p.parse_args()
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
        checks["review"] = check_review(a.review)
    for name, (ok, note) in checks.items():
        print(f"{'PASS' if ok else 'FAIL'}  {name}: {note}")
    if not all(ok for ok, _ in checks.values()):
        print("\nDo not merge or deploy.")
        return 1
    print("\nSecurity gate passed." if a.review else "\nScan passed. The checklist was not checked.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
