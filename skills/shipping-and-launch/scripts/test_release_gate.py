import datetime, json, os, pathlib, re, subprocess, sys, tempfile, unittest

GATE = pathlib.Path(__file__).with_name("release_gate.py")
CHECKLIST = GATE.parent.parent.parent / "security-gate" / "references" / "checklist.md"
FAKE_GH = """#!/bin/sh
case "$*" in *check-runs*) printf "$RUNS";; esac
"""


class ReleaseGate(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = pathlib.Path(tmp.name)
        self.repo = self.dir / "repo"
        (self.dir / "bin").mkdir()
        gh = self.dir / "bin" / "gh"
        gh.write_text(FAKE_GH)
        gh.chmod(0o755)
        for tool, out in (("gitleaks", "[]"), ("osv-scanner", '{"results": []}'), ("semgrep", '{"results": []}')):
            path = self.dir / "bin" / tool
            path.write_text(f"#!/bin/sh\necho '{out}'\n")
            path.chmod(0o755)
        self.backup = self.dir / "db.dump"
        self.backup.write_text("data")
        self.git("init", "-q", "--bare", str(self.dir / "remote"), cwd=self.dir)
        self.git("clone", "-q", str(self.dir / "remote"), str(self.repo), cwd=self.dir)
        self.git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "--allow-empty", "-m", "x")
        self.git("push", "-q", "origin", "HEAD")

    def git(self, *args, cwd=None):
        subprocess.run(["git", *args], cwd=cwd or self.repo, check=True, capture_output=True)

    def gate(self, *args, runs="success\\ttest\\n"):
        env = {**os.environ, "PATH": f"{self.dir / 'bin'}:{os.environ['PATH']}", "RUNS": runs}
        p = subprocess.run([sys.executable, str(GATE), *args], cwd=self.repo, env=env, capture_output=True, text=True)
        return p.returncode, p.stdout

    def security(self):
        sha = subprocess.run(["git", "rev-parse", "HEAD"], cwd=self.repo, capture_output=True, text=True).stdout
        ids = re.findall(r"^\| ([A-Z]{2}\d+) \|", CHECKLIST.read_text(), re.M)
        paths = []
        for name, proof in (("sealed-review.md", "tests/x.py line 1"), ("review.md", "tests/x.py line 1"), ("second.md", "read app/y.py line 2")):
            paths.append(self.dir / name)
            paths[-1].write_text(f"Commit: {sha}\n" + "".join(f"| {i} | PASS | {proof} |\n" for i in ids))
        return ["--security-review", str(paths[1]), "--second-review", str(paths[2]), "--no-web-page", "an API"]

    def reports(self, scores, lcp=2000, cls=0.05, form="mobile", age=0):
        paths = []
        for i, score in enumerate(scores):
            when = datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(hours=age, seconds=i)
            report = {"fetchTime": when.isoformat(), "finalDisplayedUrl": "http://x/", "configSettings": {"formFactor": form},
                      "categories": {"performance": {"score": score}},
                      "audits": {"largest-contentful-paint": {"numericValue": lcp}, "cumulative-layout-shift": {"numericValue": cls}}}
            paths.append(self.dir / f"lh{i}.json")
            paths[-1].write_text(json.dumps(report))
        return [*self.good()[:4], *self.good()[6:], "--lighthouse", *map(str, paths)]

    def good(self):
        return [*self.security(), "--backup", str(self.backup), "--rollback", "redeploy previous tag"]

    def assert_fails(self, name, result):
        self.assertEqual(result[0], 1, result[1])
        self.assertIn(f"FAIL  {name}", result[1])
        self.assertEqual(result[1].count("FAIL"), 1, result[1])

    def test_passes_when_everything_is_ready(self):
        self.assertEqual(self.gate(*self.good())[0], 0)

    def test_ci_red_pending_or_absent(self):
        for runs in ("failure\\ttest\\n", "success\\ta\\nin_progress\\tb\\n", "", "skipped\\ttest\\n"):
            with self.subTest(runs=runs):
                self.assert_fails("ci", self.gate(*self.good(), runs=runs))

    def test_backup_missing_empty_or_old(self):
        self.assert_fails("backup", self.gate(*self.security(), "--rollback", "x"))
        os.utime(self.backup, (0, 0))
        self.assert_fails("backup", self.gate(*self.good()))
        self.backup.write_text("")
        self.assert_fails("backup", self.gate(*self.good()))

    def test_security_review_missing_or_open(self):
        self.assert_fails("security", self.gate(*self.good()[4:]))
        args = self.good()
        review = pathlib.Path(args[1])
        review.write_text(review.read_text().replace("| AC1 | PASS", "| AC1 | ASK"))
        self.assert_fails("security", self.gate(*args))

    def test_speed(self):
        self.assertEqual(self.gate(*self.reports([0.7, 0.92, 0.95]))[0], 0)
        self.assertEqual(self.gate(*self.reports([0.6] * 3), "--min-performance", "55", "--speed-reason", "heavy charts")[0], 0)
        for args in (self.reports([0.99, 0.8, 0.8]), self.reports([0.99] * 2), self.reports([0.99] * 3, lcp=2600), self.reports([0.99] * 3, cls=0.2),
                     self.reports([0.99] * 3, form="desktop"), self.reports([0.99] * 3, age=30), self.reports([None] * 3),
                     [*self.reports([0.6] * 3), "--min-performance", "55"], [*self.good()[:4], *self.good()[6:]]):
            self.assert_fails("speed", self.gate(*args))

    def test_rollback_missing(self):
        self.assert_fails("rollback", self.gate(*self.security(), "--backup", str(self.backup)))

    def test_commit_dirty_or_unpushed(self):
        (self.repo / "f").write_text("x")
        self.assert_fails("commit", self.gate(*self.good()))
        self.git("add", "-A")
        self.git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "y")
        self.assert_fails("commit", self.gate(*self.good()))


if __name__ == "__main__":
    unittest.main()
