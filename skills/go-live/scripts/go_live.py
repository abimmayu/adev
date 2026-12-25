#!/usr/bin/env python3
"""Answer GO, GO WITH CONDITIONS or NO-GO from a finished go-live checklist."""
import argparse, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parent.parent / "security-gate" / "scripts"))
try:
    from security_gate import check_review, read_rows
except ImportError:
    sys.exit("NO-GO\nThe security-gate skill is not installed next to this one.")

LEVELS = ["page", "app", "critical"]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--level", required=True, choices=LEVELS)
    p.add_argument("--review", required=True, help="finished checklist, see the skill")
    a = p.parse_args()
    text = (HERE.parent / "references" / "checklist.md").read_text()
    counted = LEVELS[: LEVELS.index(a.level) + 1]
    ids = [i for i, level in re.findall(r"^\| ([A-Z]{2}\d+) \| (\w+) \|", text, re.M) if level in counted]
    ok, note = check_review(a.review, ids)
    if not ok:
        print(f"NO-GO\n{note}")
        return 1
    rows = read_rows(pathlib.Path(a.review).read_text())[0]
    risks = [f"{i}: {rows[i][1]}" for i in ids if rows[i][0] == "ACCEPTED"]
    print("\n".join(["GO WITH CONDITIONS", *risks]) if risks else "GO")
    print(f"{note} at level {a.level}. Now run the release gate.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
