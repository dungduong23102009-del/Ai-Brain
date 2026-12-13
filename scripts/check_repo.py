"""Check Ai-Brain's local navigation, style inventory, and packaged skills."""

from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"!?\[[^\]\n]+\]\((?:<([^>\n]+)>|([^\s)]+))[^)\n]*\)")
SKILL_NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
STYLE_FILES = ("PROFILE.md", "SKILL.md", "REGRESSIONS.md", "QA.md", "SOURCES.md")


def check(root):
    errors = []
    styles = root / "MOTION/styles"
    if not styles.is_dir():
        return ["MOTION/styles: missing directory"]
    index = (root / "MOTION/INDEX.md").read_text(encoding="utf-8")
    style_dirs = {path.name for path in styles.iterdir() if path.is_dir()}
    indexed = set(re.findall(r"\]\(styles/([^/)]+)/PROFILE\.md\)", index))
    for style in sorted(style_dirs - indexed):
        errors.append(f"MOTION/INDEX.md: unlisted style {style}")
    for style in sorted(indexed - style_dirs):
        errors.append(f"MOTION/INDEX.md: unknown style {style}")
    for style in sorted(style_dirs):
        for filename in STYLE_FILES:
            if not (styles / style / filename).is_file():
                errors.append(f"MOTION/styles/{style}/{filename}: missing")

    skills = sorted(path for path in (root / "skills").glob("*/") if path.is_dir())
    if not skills:
        errors.append("skills/: no packaged skills")
    for folder in skills:
        skill = folder / "SKILL.md"
        if not skill.is_file():
            errors.append(f"skills/{folder.name}/SKILL.md: missing")
            continue
        source = skill.read_text(encoding="utf-8")
        # Packaged skills in this repo use simple one-line YAML name/description.
        metadata = re.match(r"\A---\n(.*?)\n---(?:\n|$)", source, re.S)
        fields = {} if not metadata else dict(
            re.findall(r"^(name|description):[ \t]*(.*)$", metadata[1], re.M)
        )
        name = fields.get("name", "").strip()
        desc = fields.get("description", "").strip()
        if name != folder.name or len(name) > 64 or not SKILL_NAME.fullmatch(name):
            errors.append(f"{skill.relative_to(root)}: invalid or mismatched name")
        if not 1 <= len(desc) <= 1024 or desc in {'""', "''"}:
            errors.append(f"{skill.relative_to(root)}: invalid or missing description")

    docs = [root / name for name in ("README.md", "CONTRIBUTING.md")]
    docs.extend(sorted((root / "docs").glob("**/*.md")))
    docs.extend(sorted((root / "MOTION").glob("**/*.md")))
    docs.extend(sorted((root / "skills").glob("**/*.md")))
    for doc in docs:
        if not doc.is_file():
            errors.append(f"{doc.relative_to(root)}: missing")
            continue
        fence = None
        for number, line in enumerate(doc.read_text(encoding="utf-8").splitlines(), 1):
            marker = re.match(r"^\s{0,3}(" + chr(96) + r"{3,}|~{3,})(.*)$", line)
            if marker:
                run, tail = marker.groups()
                if not fence:
                    fence = run
                elif run.startswith(fence) and not tail.strip():
                    fence = None
                continue
            if fence:
                continue
            for match in LINK.finditer(line):
                url = urlsplit(match[1] or match[2])
                # Offline navigation check only: no fragment, external or network checks.
                if url.scheme or url.netloc or not url.path:
                    continue
                path = unquote(url.path)
                target = (root / path.lstrip("/") if path.startswith("/") else doc.parent / path).resolve()
                if not target.is_relative_to(root) or not target.exists():
                    errors.append(f"{doc.relative_to(root)}:{number}: broken local link {path}")
    return errors


if __name__ == "__main__":
    problems = check(ROOT)
    if problems:
        print("\n".join(problems), file=sys.stderr)
        sys.exit(1)
    print("PASS: local Markdown links, Motion style inventory, packaged skill metadata.")
