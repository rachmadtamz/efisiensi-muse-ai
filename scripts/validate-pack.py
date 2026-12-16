#!/usr/bin/env python3
"""Validate the Efisiensi Muse AI pack.

Checks: exact skill set, frontmatter, internal links, placeholders,
required files, version consistency (README/CHANGELOG/badge), and
forbidden hard-cap / secret-storage instructions in skills.
Stdlib only, no network. Exit 1 on any failure.
"""
import pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent.parent
errors, words = [], 0

EXPECTED_SKILLS = {
    "muse-essence", "muse-core", "muse-engineering",
    "muse-lean", "muse-focus", "muse-memory",
}
REQUIRED_FILES = [
    "README.md", "CHANGELOG.md", "ATTRIBUTION.md", "LICENSE",
    "CHEATSHEET.md", "WALKTHROUGH.md", "FAQ.md", "SECURITY.md",
    "CODE_OF_CONDUCT.md", "SOURCE-COVERAGE.md", "USER-AUDIT.md",
    "EXAMPLES.md", "EVAL.md", "CLAUDE-AUDIT-REVIEW.md", "docs/README.md",
    "scripts/validate-pack.py",
    ".github/workflows/validate.yml",
    ".github/dependabot.yml",
    ".github/pull_request_template.md",
    ".github/ISSUE_TEMPLATE/bug_report.md",
    ".github/ISSUE_TEMPLATE/feature_request.md",
]
# Instructions that would reintroduce artificial caps or unsafe storage.
FORBIDDEN = [
    (r"\b(max|maximum|at most|no more than)\s+\d+\s+(words|steps|items|entries)\b",
     "hard numeric cap"),
    (r"\b(store|save|remember)\s+(the\s+)?(password|api[_ -]?key|token|secret)s?\b",
     "secret-storage instruction"),
]

skills = sorted((root / "skills").glob("*/SKILL.md"))
found = {p.parent.name for p in skills}
if found != EXPECTED_SKILLS:
    errors.append(f"skill set mismatch: missing={sorted(EXPECTED_SKILLS-found)} "
                  f"extra={sorted(found-EXPECTED_SKILLS)}")

for p in skills:
    t = p.read_text(encoding="utf-8")
    words += len(t.split())
    m = re.match(r"---\n(.*?)---\n", t, re.S)
    if not m:
        errors.append(f"{p.relative_to(root)}: missing frontmatter")
        continue
    fm = m.group(1)
    name = re.search(r"^name:\s*(\S+)", fm, re.M)
    desc = re.search(r"^description:\s*(.+)", fm, re.M)
    if not name or name.group(1) != p.parent.name:
        errors.append(f"{p.relative_to(root)}: name != folder")
    if not desc or len(desc.group(1)) < 40:
        errors.append(f"{p.relative_to(root)}: description too short")
    try:
        import yaml
        yaml.safe_load(fm)
    except ImportError:
        for line in fm.splitlines():
            m2 = re.match(r"^(name|description):\s*(.*)$", line)
            if m2 and not m2.group(2).startswith(('"', "'")):
                if ": " in m2.group(2) or " #" in m2.group(2) or m2.group(2).endswith(":"):
                    errors.append(f"{p.relative_to(root)}: frontmatter plain scalar contains unquoted ': '/' #' (invalid YAML)")
    except Exception as e:
        errors.append(f"{p.relative_to(root)}: frontmatter is not valid YAML ({e.__class__.__name__})")
    for pat, label in FORBIDDEN:
        for hit in re.finditer(pat, t, re.I):
            # Negated guardrails ("never save secrets") are the product, not
            # a violation; only unnegated instructions fail.
            before = t[max(0, hit.start() - 40):hit.start()].lower()
            if re.search(r"\b(never|not|no|don't|do not)\b[^.]*$", before):
                continue
            errors.append(f"{p.relative_to(root)}: forbidden {label}")

for rel in REQUIRED_FILES:
    if not (root / rel).exists():
        errors.append(f"missing required file {rel}")

for p in root.rglob("*.md"):
    if ".git" in p.parts:
        continue
    t = p.read_text(encoding="utf-8")
    for target in re.findall(r"\]\((?!https?://|mailto:|#)([^)]+)\)", t):
        target = target.split("#")[0].strip()
        if target and not (p.parent / target).exists():
            errors.append(f"{p.relative_to(root)}: broken link {target}")
    if re.search(r"\b(TODO|FIXME|XXX)\b|<owner>|<username>", t):
        errors.append(f"{p.relative_to(root)}: placeholder left")

# Version consistency: README "Version X.Y.Z", badge, CHANGELOG top entry.
readme = (root / "README.md").read_text(encoding="utf-8") \
    if (root / "README.md").exists() else ""
changelog = (root / "CHANGELOG.md").read_text(encoding="utf-8") \
    if (root / "CHANGELOG.md").exists() else ""
v_readme = re.search(r"Version (\d+\.\d+\.\d+)", readme)
v_badge = re.search(r"badge/version-(\d+\.\d+\.\d+)", readme)
v_log = re.search(r"^## (\d+\.\d+\.\d+)", changelog, re.M)
versions = {v.group(1) for v in (v_readme, v_badge, v_log) if v}
if len(versions) != 1:
    errors.append(f"version mismatch: readme={v_readme and v_readme.group(1)} "
                  f"badge={v_badge and v_badge.group(1)} "
                  f"changelog={v_log and v_log.group(1)}")

print(f"skills: {len(skills)}")
print(f"skill words: {words}")
print(f"version: {sorted(versions)}")
if errors:
    print("FAIL")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print("OK: frontmatter, links, placeholders, version, guardrails clean")
