#!/usr/bin/env python3
"""Build the flat bot-skill folder for the Jedropa Go bot from this repo.

NOT part of the plugin repo once published. Run from the repo root:  python3 _bot-install/build.py
Writes _bot-install/skills/<name>/SKILL.md for every skill and every playbook agent
(the cos agent is skipped; the bot persona replaces it).
"""
import glob, os, re, textwrap

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "_bot-install", "skills")
PREFIX = "Go only (Jedropa Go bot)."

BANNER = open(os.path.join(ROOT, "_bot-install", "banner.md")).read()


def split(text):
    m = re.match(r"---\n(.*?)\n---\n?(.*)", text, re.S)
    return m.group(1), m.group(2)


def build(path, playbook):
    fm, body = split(open(path).read())
    name = re.search(r"^name:\s*(.+)$", fm, re.M).group(1).strip()
    d = re.search(r"^description:\s*(>-\s*\n((?:  .*\n?)+)|(.+))$", fm, re.M)
    desc = " ".join(l.strip() for l in d.group(2).splitlines()) if d.group(2) else d.group(3).strip()
    if not desc.startswith(PREFIX):
        desc = PREFIX + " " + desc
    extra = [l for l in fm.splitlines() if l.startswith("disable-model-invocation:")]
    out = ["---", "name: " + name, "description: >-"] + ["  " + l for l in textwrap.wrap(desc, 76)] + extra + ["---"]
    body = body.lstrip("\n")
    if playbook and "Jedropa Go bot playbook." not in body:
        body = BANNER + "\n" + body
    os.makedirs(os.path.join(OUT, name), exist_ok=True)
    with open(os.path.join(OUT, name, "SKILL.md"), "w") as fh:
        fh.write("\n".join(out) + "\n\n" + body)
    return name


names = [build(p, False) for p in sorted(glob.glob(os.path.join(ROOT, "skills", "*", "SKILL.md")))]
names += [build(p, True) for p in sorted(glob.glob(os.path.join(ROOT, "agents", "*.md"))) if not p.endswith("-cos.md")]
with open(os.path.join(ROOT, "_bot-install", "manifest.txt"), "w") as fh:
    fh.write("\n".join(names) + "\n")
print("\n".join(names))
