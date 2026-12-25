import json, os, pathlib, re, subprocess, sys, tempfile, unittest

GATE = pathlib.Path(__file__).with_name("security_gate.py")
IDS = re.findall(r"^\| ([A-Z]{2}\d+) \|", (GATE.parent.parent / "references/checklist.md").read_text(), re.M)
CLEAN = {"gitleaks": (0, "[]"), "osv-scanner": (0, '{"results": []}'), "semgrep": (0, '{"results": []}')}


def vulnerable(score):
    package = {"package": {"name": "left", "version": "1"}, "groups": [{"ids": ["X-1"], "max_severity": score}]}
    return json.dumps({"results": [{"packages": [package]}]})


class SecurityGate(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = pathlib.Path(tmp.name)
        self.repo, self.bin = self.dir / "repo", self.dir / "bin"
        self.repo.mkdir()
        self.bin.mkdir()
        for tool in CLEAN:
            self.tool(tool, *CLEAN[tool])
        self.git("init", "-q")
        self.commit("README.md")

    def tool(self, name, code, out):
        path = self.bin / name
        path.write_text(f"#!/bin/sh\ncat <<'END'\n{out}\nEND\nexit {code}\n")
        path.chmod(0o755)

    def git(self, *args):
        return subprocess.run(["git", *args], cwd=self.repo, check=True, capture_output=True, text=True).stdout.strip()

    def commit(self, name):
        (self.repo / name).write_text("x")
        self.git("add", "-f", name)
        self.git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "x")

    def gate(self, *args):
        env = {**os.environ, "PATH": f"{self.bin}:/usr/bin:/bin"}
        p = subprocess.run([sys.executable, str(GATE), *args], cwd=self.repo, env=env, capture_output=True, text=True)
        return p.returncode, p.stdout + p.stderr

    def review(self, commit=None, **changes):
        rows = {i: ("PASS", "tests/x.py line 1") for i in IDS} | changes
        path = self.dir / "review.md"
        lines = [f"| {i} | {row[0]} | {row[1]} |" for i, row in rows.items() if row]
        path.write_text(f"Commit: {commit or self.git('rev-parse', 'HEAD')}\n\n" + "\n".join(lines))
        return self.gate("--review", str(path))

    def assert_fails(self, name, result):
        self.assertEqual(result[0], 1, result[1])
        self.assertEqual(re.findall(r"^FAIL  (\w+)", result[1], re.M), [name], result[1])

    def test_clean_project_passes(self):
        self.assertEqual(self.gate()[0], 0)
        self.assertEqual(self.review()[0], 0)

    def test_missing_or_broken_tool_fails(self):
        for tool, name in (("gitleaks", "secrets"), ("osv-scanner", "dependencies"), ("semgrep", "code")):
            with self.subTest(tool=tool):
                self.tool(tool, 2, "")
                self.assert_fails(name, self.gate())
                (self.bin / tool).unlink()
                self.assert_fails(name, self.gate())
                self.tool(tool, *CLEAN[tool])

    def test_findings_fail(self):
        self.tool("gitleaks", 10, '[{"File": "a.py", "StartLine": 3}]')
        self.assert_fails("secrets", self.gate())
        self.tool("gitleaks", *CLEAN["gitleaks"])
        self.tool("semgrep", 0, '{"results": [{"path": "a.py", "start": {"line": 1}, "check_id": "x.y"}]}')
        self.assert_fails("code", self.gate())

    def test_dependency_severity(self):
        for score, ok in (("9.8", False), ("7.0", False), ("", False), ("5.3", True)):
            with self.subTest(score=score):
                self.tool("osv-scanner", 1, vulnerable(score))
                self.assertEqual(self.gate()[0], 0 if ok else 1)

    def test_manifest_without_lockfile_fails(self):
        self.tool("osv-scanner", 128, "")
        self.assertEqual(self.gate()[0], 0)
        self.commit("package.json")
        self.assert_fails("dependencies", self.gate())

    def test_private_files(self):
        self.commit(".env.example")
        self.assertEqual(self.gate()[0], 0)
        self.commit(".env.production")
        self.assert_fails("files", self.gate())

    def test_build_folder(self):
        build = self.repo / "dist"
        self.assert_fails("build", self.gate("--build-dir", "dist"))
        build.mkdir()
        (build / "app.js").write_text("x")
        self.assertEqual(self.gate("--build-dir", "dist")[0], 0)
        (build / "app.js.map").write_text("x")
        self.assert_fails("build", self.gate("--build-dir", "dist"))

    def test_open_review_items_fail(self):
        for row in (None, ("FAIL", "open to everyone"), ("ASK", "check the dashboard"), ("PASS", ""), ("PASS", "ok"),
                    ("CONFIRMED", "it is fine"), ("ACCEPTED", "by Ana: later"), ("ACCEPTED", "by Ana until 2020-01-01: later")):
            with self.subTest(row=row):
                self.assert_fails("review", self.review(AC1=row))

    def test_human_decisions_pass(self):
        for row in (("CONFIRMED", "by Ana: MFA is on"), ("ACCEPTED", "by Ana until 2999-01-01: internal tool"), ("N/A", "no mobile app")):
            with self.subTest(row=row):
                self.assertEqual(self.review(AC1=row)[0], 0)

    def test_repository_without_commits_fails(self):
        self.git("update-ref", "-d", "HEAD")
        self.assert_fails("secrets", self.gate())

    def test_uncommitted_changes_fail_the_review(self):
        (self.repo / "README.md").write_text("changed")
        self.assert_fails("review", self.review())

    def test_review_of_another_commit_fails(self):
        self.assert_fails("review", self.review(commit="0" * 40))


if __name__ == "__main__":
    unittest.main()
