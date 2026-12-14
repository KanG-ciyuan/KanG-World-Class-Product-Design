#!/usr/bin/env python3
"""Offline structural validation only; no network, model calls or design-quality claims."""
from pathlib import Path
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "kang-world-class-product-design"
errors = []

def require(condition, message):
    if not condition:
        errors.append(message)

entry = SKILL / "SKILL.md"
require(entry.is_file(), "Missing SKILL.md")
if entry.is_file():
    content = entry.read_text(encoding="utf-8")
    fm = re.match(r"^---\n(.*?)\n---\n", content, re.S)
    require(fm is not None, "Missing YAML frontmatter")
    if fm:
        # This repository uses plain one-line scalar fields. Not a general YAML parser.
        name = re.search(r"^name: ([^\n]+)$", fm.group(1), re.M)
        desc = re.search(r"^description: ([^\n]+)$", fm.group(1), re.M)
        require(bool(name and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name.group(1)) and len(name.group(1)) <= 64 and name.group(1) == SKILL.name), "Invalid skill name/directory")
        require(bool(desc and 0 < len(desc.group(1)) <= 1024), "Invalid description")
    require(len(content.splitlines()) <= 500, "Entry exceeds 500-line local limit")
    for filename in ("design-protocol.md", "reference-library.md", "interaction-motion.md", "systems-engineering.md", "workflows.md", "acceptance.md", "templates.md", "examples.md"):
        require((SKILL / "references" / filename).is_file(), "Missing reference " + filename)
        require("references/" + filename in content, "Unrouted reference " + filename)

for doc in ROOT.rglob("*.md"):
    if ".git" in doc.parts:
        continue
    for target in re.findall(r"\]\(([^)\s]+)\)", doc.read_text(encoding="utf-8")):
        if "://" in target or target.startswith(("#", "mailto:")):
            continue
        path = target.split("#", 1)[0]
        if path:
            require((doc.parent / path).exists(), f"Broken local link {doc.relative_to(ROOT)}: {target}")

try:
    cases = json.loads((ROOT / "evals" / "cases.json").read_text(encoding="utf-8"))
    ids = [c["id"] for c in cases]
    require(len(ids) == len(set(ids)), "Duplicate evaluation IDs")
    require(len(cases) >= 12, "Insufficient evaluation cases")
    require({c["mode"] for c in cases} >= {"A", "B", "C", "D", "E", "none"}, "Missing mode or negative control")
    for c in cases:
        require(all(c.get(k) for k in ("id", "mode", "prompt", "must", "fail")), "Incomplete evaluation case")
except (OSError, ValueError, KeyError, TypeError) as exc:
    errors.append(f"Invalid evaluation cases: {exc}")

require((ROOT / "LICENSE").is_file(), "Missing license")
if errors:
    print("\n".join("FAIL: " + e for e in errors))
    sys.exit(1)
print("PASS: local package structure, routed references, relative links, and evaluation case schema.")
print("Not tested: agent behavior, design quality, external links, user research or runtime compatibility.")
