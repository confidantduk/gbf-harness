#!/usr/bin/env python3
"""Pre-release check for what claude.ai rejects on upload. Standard library only.

Run from anywhere: python3 scripts/check_plugin.py [plugin folder]
"""
import json
import re
import sys
from pathlib import Path


def frontmatter(text):
    m = re.match(r"---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
    return m.group(1) if m else None


def field(fm, key):
    """Value of a top-level key, including any indented continuation lines."""
    m = re.search(rf"^{key}:[ \t]*(.*(?:\n[ \t]+.*)*)", fm, re.M)
    return m.group(1).strip().strip("\"'") if m else ""


def check(root):
    errors = []
    for rel in ("plugin.json", "marketplace.json"):
        p = root / ".claude-plugin" / rel
        try:
            text = json.dumps(json.loads(p.read_text(encoding="utf-8")), ensure_ascii=False)
        except (OSError, ValueError) as e:
            errors.append(f"{rel}: {e}")
            continue
        if re.search(r"[<>]", text):
            errors.append(f"{rel}: contains < or >")
    folders = sorted(d for d in (root / "skills").glob("*") if d.is_dir())
    if not folders:
        errors.append("skills/: no skill folders found")
    for d in folders:
        p = d / "SKILL.md"
        fm = frontmatter(p.read_text(encoding="utf-8")) if p.exists() else None
        if fm is None:
            errors.append(f"{d.name}: SKILL.md missing or has no frontmatter")
            continue
        bad = re.findall(r"<[^<>\n]*>|[<>]", re.sub(r":[ \t]*[>|][+-]?[ \t]*$", ":", fm, flags=re.M))
        if bad:
            errors.append(f"{d.name}: angle brackets in frontmatter {bad}; claude.ai reads them as XML tags")
        if field(fm, "name") != d.name:
            errors.append(f"{d.name}: name does not match the folder")
        n = len(field(fm, "description"))
        if not 0 < n <= 1024:
            errors.append(f"{d.name}: description is {n} characters (needs 1 to 1024)")
    return errors, len(folders)


if __name__ == "__main__":
    base = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    errs, count = check(base)
    for e in errs:
        print("FAIL ", e)
    print(f"{len(errs)} problem(s)" if errs else f"OK: {count} skills checked")
    sys.exit(bool(errs))
