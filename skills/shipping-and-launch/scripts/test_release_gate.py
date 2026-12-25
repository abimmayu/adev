import os, pathlib, subprocess, sys, tempfile, unittest

GATE = pathlib.Path(__file__).with_name("release_gate.py")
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

    def good(self):
        return ["--backup", str(self.backup), "--rollback", "redeploy previous tag"]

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
        self.assert_fails("backup", self.gate("--rollback", "x"))
        os.utime(self.backup, (0, 0))
        self.assert_fails("backup", self.gate(*self.good()))
        self.backup.write_text("")
        self.assert_fails("backup", self.gate(*self.good()))

    def test_rollback_missing(self):
        self.assert_fails("rollback", self.gate("--backup", str(self.backup)))

    def test_commit_dirty_or_unpushed(self):
        (self.repo / "f").write_text("x")
        self.assert_fails("commit", self.gate(*self.good()))
        self.git("add", "-A")
        self.git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "y")
        self.assert_fails("commit", self.gate(*self.good()))


if __name__ == "__main__":
    unittest.main()
