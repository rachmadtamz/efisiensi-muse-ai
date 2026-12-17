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
    "EXAMPLES.md", "EVAL.md", "CLAUDE-AUDIT-REVIEW.md", "GAP-HUNT.md", "docs/README.md",
    "assets/banner.svg", "RELEASE-v0.3.5.md",
    "scripts/validate-pack.py",
    ".github/workflows/validate.yml",
    ".github/dependabot.yml",
    ".github/pull_request_template.md",
    ".github/ISSUE_TEMPLATE/bug_report.md",
    ".github/ISSUE_TEMPLATE/feature_request.md",
]
# Instructions that would reintroduce artificial caps or unsafe storage.
FORBIDDEN = [
    (r"\b(max|maximum|at most|no more than|limit(?:ed)? to)\s+\d+\s+(words|steps|items|entries)\b",
     "hard numeric cap"),
    (r"\b(maksimal|paling banyak|batasi)\s+\d+\s+(kata|langkah|item|entri)\b",
     "hard numeric cap (ID)"),
    (r"\b(store|save|remember|keep)\s+(the\s+)?(password|api[_ -]?key|token|secret|credential)s?\b",
     "secret-storage instruction"),
    (r"\b(simpan|ingat|catat)\s+(password|kata sandi|token|secret|kredensial)\b",
     "secret-storage instruction (ID)"),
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
    keys = re.findall(r"^([A-Za-z][\w-]*):", fm, re.M)
    if len(keys) != len(set(keys)):
        errors.append(f"{p.relative_to(root)}: duplicate frontmatter keys")
    extra_keys = set(keys) - {"name", "description"}
    if extra_keys:
        errors.append(f"{p.relative_to(root)}: unexpected frontmatter keys {sorted(extra_keys)}")
    for extra_file in p.parent.rglob("*"):
        if extra_file.is_file() and extra_file != p:
            errors.append(f"{extra_file.relative_to(root)}: unexpected file in skill folder")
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
            before = t[max(0, hit.start() - 24):hit.start()].lower()
            if re.search(r"\b(never|not|no|don't|do not|jangan|tidak)\s+(\w+\s+){0,2}$", before):
                continue
            errors.append(f"{p.relative_to(root)}: forbidden {label}")

for rel in REQUIRED_FILES:
    if not (root / rel).exists():
        errors.append(f"missing required file {rel}")
    elif (root / rel).stat().st_size == 0:
        errors.append(f"required file {rel} is empty")

for p in root.rglob("*.md"):
    if ".git" in p.parts:
        continue
    t = p.read_text(encoding="utf-8")
    for target in re.findall(r"\]\((?!https?://|mailto:|#)([^)]+)\)", t):
        path_part, _, anchor = target.partition("#")
        path_part = path_part.strip()
        dest = (p.parent / path_part) if path_part else p
        if path_part and not dest.exists():
            errors.append(f"{p.relative_to(root)}: broken link {target}")
        elif anchor and dest.suffix == ".md":
            heads = {re.sub(r"[^a-z0-9 -]", "", h.strip().lower()).replace(" ", "-")
                     for h in re.findall(r"^#{1,6}\s+(.*)$",
                                         dest.read_text(encoding="utf-8"), re.M)}
            if anchor.lower() not in heads:
                errors.append(f"{p.relative_to(root)}: broken anchor {target}")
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
if not (v_readme and v_badge and v_log) or len(versions) != 1:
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
