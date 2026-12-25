import pathlib, re, subprocess, sys, tempfile, unittest

SCRIPT = pathlib.Path(__file__).with_name("go_live.py")
ITEMS = re.findall(r"^\| ([A-Z]{2}\d+) \| (\w+) \|", (SCRIPT.parent.parent / "references/checklist.md").read_text(), re.M)


class GoLive(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = pathlib.Path(tmp.name)
        self.git("init", "-q")
        self.git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "--allow-empty", "-m", "x")

    def git(self, *args):
        return subprocess.run(["git", *args], cwd=self.dir, check=True, capture_output=True, text=True).stdout

    def answer(self, level, levels, **changes):
        rows = {i: ("PASS", "checked on staging") for i, item in ITEMS if item in levels} | changes
        review = self.dir / "review.md"
        review.write_text(f"Commit: {self.git('rev-parse', 'HEAD')}\n" + "".join(f"| {i} | {s} | {e} |\n" for i, (s, e) in rows.items()))
        p = subprocess.run([sys.executable, str(SCRIPT), "--level", level, "--review", str(review)], cwd=self.dir, capture_output=True, text=True)
        return p.returncode, p.stdout.splitlines()[0]

    def test_every_item_has_a_level(self):
        self.assertEqual({level for _, level in ITEMS}, {"page", "app", "critical"})

    def test_level_decides_which_items_count(self):
        self.assertEqual(self.answer("page", ["page"]), (0, "GO"))
        self.assertEqual(self.answer("app", ["page"]), (1, "NO-GO"))
        self.assertEqual(self.answer("app", ["page", "app"]), (0, "GO"))
        self.assertEqual(self.answer("critical", ["page", "app"]), (1, "NO-GO"))
        self.assertEqual(self.answer("critical", ["page", "app", "critical"]), (0, "GO"))

    def test_open_item_stops_the_launch(self):
        for row in (("ASK", "who is on call"), ("FAIL", "no rollback"), ("PASS", "")):
            with self.subTest(row=row):
                self.assertEqual(self.answer("page", ["page"], PE2=row), (1, "NO-GO"))

    def test_accepted_risk_is_a_condition(self):
        row = ("ACCEPTED", "by Ana until 2999-01-01: small audience")
        self.assertEqual(self.answer("page", ["page"], PE2=row), (0, "GO WITH CONDITIONS"))


if __name__ == "__main__":
    unittest.main()
