#!/usr/bin/env python3
"""Check names, credits, README entries and skill references."""
import pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent.parent
skills = {p.parent.name: p for p in root.glob("skills/*/SKILL.md")}
agents = {p.stem: p for p in root.glob("agents/*.md")}
credits, readme = (root / "CREDITS.md").read_text(), (root / "README.md").read_text()
errors = [f"{d.name}: no SKILL.md" for d in (root / "skills").iterdir() if d.is_dir() and d.name not in skills]

for name, path in {**skills, **agents}.items():
    head = re.match(r"---\n(.*?)\n---", path.read_text(), re.S)
    found = head and re.search(r"^name:\s*[\"']?([\w-]+)", head[1], re.M)
    if not found or found[1] != name:
        errors.append(f"{name}: frontmatter name is missing or different")
    if not head or not re.search(r"^description:", head[1], re.M):
        errors.append(f"{name}: no description")
    for label, text in (("CREDITS.md", credits), ("README.md", readme)):
        if f"`{name}`" not in text:
            errors.append(f"{name}: not listed in {label}")

for path in [*root.glob("skills/**/*.md"), *root.glob("agents/*.md")]:
    for ref in re.findall(r"a-dev:([a-z][a-z-]*[a-z])", path.read_text()):
        if ref not in skills and ref != "skill-name":
            errors.append(f"{path.relative_to(root)}: unknown skill {ref}")

for path in root.rglob("*.md"):
    text = re.sub(r"```.*?```", "", path.read_text(), flags=re.S)
    for link in re.findall(r"\]\((?!https?:|#|mailto:)([^)\s]+)\)", text):
        if not (path.parent / link.split("#")[0]).exists():
            errors.append(f"{path.relative_to(root)}: broken link {link}")

print("\n".join(errors) or f"OK: {len(skills)} skills, {len(agents)} agents")
sys.exit(bool(errors))
