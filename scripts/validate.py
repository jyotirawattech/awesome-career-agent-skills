#!/usr/bin/env python3
"""Validate the awesome-career-agent-skills repository.

Checks (standard library only, no third-party dependencies):
  1. Every skills/<slug>/SKILL.md has valid YAML frontmatter with the required
     fields: name, description, category, tags, version, author, license.
  2. Frontmatter values follow the repo rules (name == folder, author, license,
     known category, semver version, non-empty tags).
  3. Required body sections exist and are non-empty.
  4. No banned employer names, secrets, or personal contact data in any text file.
  5. Every bundle references skills that exist, and has bundle.json + README.md.
  6. catalog.csv and skills.json exist and are in sync with the skills on disk.

Exit code 0 = pass, 1 = errors found.
"""
from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
BUNDLES_DIR = ROOT / "bundles"

REQUIRED_FIELDS = ["name", "description", "category", "tags", "version", "author", "license"]
EXPECTED_AUTHOR = "jyotirawattech"
EXPECTED_LICENSE = "MIT"
CATEGORIES = {"interview-prep", "career-intelligence", "engineering", "builder-growth"}
REQUIRED_SECTIONS = [
    "When to use",
    "Inputs",
    "Workflow",
    "Outputs",
    "Failure modes",
    "Verification checklist",
    "Anti-patterns",
]
MIN_BODY_WORDS = 400

# Banned terms are stored split so this file does not trip its own scan.
BANNED_TERMS = ["cis" + "co"]

SECRET_PATTERNS = [
    ("AWS access key", re.compile(r"AKIA[0-9A-Z]{16}")),
    ("private key block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("GitHub token", re.compile(r"gh[pousr]_[A-Za-z0-9]{30,}")),
    ("Slack token", re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}")),
    ("OpenAI-style key", re.compile(r"sk-[A-Za-z0-9]{32,}")),
    ("Google API key", re.compile(r"AIza[0-9A-Za-z_-]{35}")),
    ("JWT", re.compile(r"eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}")),
    ("Supabase service key assignment", re.compile(r"SUPABASE_SERVICE_ROLE_KEY\s*=\s*\S+")),
]
PII_PATTERNS = [
    ("email address", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")),
    ("Indian phone number", re.compile(r"(?<!\d)(?:\+91[ -]?)?[6-9]\d{9}(?!\d)")),
]

TEXT_SUFFIXES = {".md", ".json", ".csv", ".yml", ".yaml", ".html", ".py", ".txt"}

errors: list[str] = []
warnings: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)


def parse_scalar(value: str):
    value = value.strip()
    if value.startswith("[") and value.endswith("]"):
        inner = value[1:-1].strip()
        if not inner:
            return []
        return [v.strip().strip("'\"") for v in inner.split(",")]
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "'\"":
        return value[1:-1]
    return value


def parse_frontmatter(text: str, path: Path):
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        err(f"{path}: missing opening '---' frontmatter delimiter")
        return None, text
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        err(f"{path}: missing closing '---' frontmatter delimiter")
        return None, text
    data: dict = {}
    current_list_key = None
    for n, raw in enumerate(lines[1:end], start=2):
        if not raw.strip() or raw.strip().startswith("#"):
            continue
        if raw.startswith("  - ") or raw.startswith("- "):
            if current_list_key is None:
                err(f"{path}:{n}: list item without a key")
                continue
            data.setdefault(current_list_key, [])
            if not isinstance(data[current_list_key], list):
                data[current_list_key] = []
            data[current_list_key].append(raw.split("- ", 1)[1].strip().strip("'\""))
            continue
        m = re.match(r"^([A-Za-z_][A-Za-z0-9_-]*):\s*(.*)$", raw)
        if not m:
            err(f"{path}:{n}: cannot parse frontmatter line: {raw!r}")
            continue
        key, value = m.group(1), m.group(2)
        if value == "":
            data[key] = []
            current_list_key = key
        else:
            data[key] = parse_scalar(value)
            current_list_key = None
    body = "\n".join(lines[end + 1:])
    return data, body


def section_content(body: str, heading: str) -> str | None:
    pattern = re.compile(r"^##\s+" + re.escape(heading) + r"\s*$", re.MULTILINE)
    m = pattern.search(body)
    if not m:
        return None
    rest = body[m.end():]
    nxt = re.search(r"^##\s+", rest, re.MULTILINE)
    return rest[: nxt.start()] if nxt else rest


def load_bundles() -> dict[str, list[str]]:
    bundles: dict[str, list[str]] = {}
    if not BUNDLES_DIR.is_dir():
        err("bundles/: directory missing")
        return bundles
    for bdir in sorted(p for p in BUNDLES_DIR.iterdir() if p.is_dir()):
        bj = bdir / "bundle.json"
        br = bdir / "README.md"
        if not bj.is_file():
            err(f"{bdir.relative_to(ROOT)}: bundle.json missing")
            continue
        if not br.is_file() or not br.read_text(encoding="utf-8").strip():
            err(f"{bdir.relative_to(ROOT)}: README.md missing or empty")
        try:
            data = json.loads(bj.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            err(f"{bj.relative_to(ROOT)}: invalid JSON ({e})")
            continue
        if data.get("name") != bdir.name:
            err(f"{bj.relative_to(ROOT)}: name '{data.get('name')}' does not match folder '{bdir.name}'")
        for field in ("title", "description", "skills"):
            if not data.get(field):
                err(f"{bj.relative_to(ROOT)}: missing or empty '{field}'")
        skills = data.get("skills") or []
        if len(skills) != len(set(skills)):
            err(f"{bj.relative_to(ROOT)}: duplicate skill entries")
        bundles[bdir.name] = list(skills)
    return bundles


def main() -> int:
    if not SKILLS_DIR.is_dir():
        err("skills/: directory missing")
        skill_dirs: list[Path] = []
    else:
        skill_dirs = sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir())

    bundles = load_bundles()
    skill_names: dict[str, dict] = {}

    for sdir in skill_dirs:
        path = sdir / "SKILL.md"
        rel = path.relative_to(ROOT)
        if not path.is_file():
            err(f"{sdir.relative_to(ROOT)}: SKILL.md missing")
            continue
        text = path.read_text(encoding="utf-8")
        fm, body = parse_frontmatter(text, rel)
        if fm is None:
            continue
        for field in REQUIRED_FIELDS:
            if field not in fm or fm[field] in ("", [], None):
                err(f"{rel}: frontmatter field '{field}' missing or empty")
        name = fm.get("name")
        if name and name != sdir.name:
            err(f"{rel}: name '{name}' does not match folder '{sdir.name}'")
        if name and not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", str(name)):
            err(f"{rel}: name '{name}' must be lowercase kebab-case")
        if fm.get("author") != EXPECTED_AUTHOR:
            err(f"{rel}: author must be '{EXPECTED_AUTHOR}'")
        if fm.get("license") != EXPECTED_LICENSE:
            err(f"{rel}: license must be '{EXPECTED_LICENSE}'")
        if fm.get("category") not in CATEGORIES:
            err(f"{rel}: category '{fm.get('category')}' not in {sorted(CATEGORIES)}")
        if fm.get("version") and not re.fullmatch(r"\d+\.\d+\.\d+", str(fm.get("version"))):
            err(f"{rel}: version '{fm.get('version')}' is not semver (x.y.z)")
        tags = fm.get("tags")
        if tags is not None and (not isinstance(tags, list) or len(tags) < 2):
            err(f"{rel}: tags must be a list with at least 2 entries")
        desc = str(fm.get("description", ""))
        if desc and len(desc) < 60:
            warnings.append(f"{rel}: description is short ({len(desc)} chars)")
        if desc and len(desc) > 500:
            warnings.append(f"{rel}: description is long ({len(desc)} chars); some agents truncate")

        for heading in REQUIRED_SECTIONS:
            content = section_content(body, heading)
            if content is None:
                err(f"{rel}: required section '## {heading}' missing")
            elif len(content.split()) < 8:
                err(f"{rel}: section '## {heading}' is empty or too short")
        checklist = section_content(body, "Verification checklist") or ""
        if checklist and "- [ ]" not in checklist:
            err(f"{rel}: verification checklist has no '- [ ]' items")
        words = len(body.split())
        if words < MIN_BODY_WORDS:
            err(f"{rel}: body has {words} words; minimum is {MIN_BODY_WORDS}")
        if name:
            skill_names[str(name)] = fm

    for bname, members in bundles.items():
        for s in members:
            if s not in skill_names:
                err(f"bundles/{bname}/bundle.json: references unknown skill '{s}'")

    # Banned terms, secrets, PII across text files.
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or ".git" in path.parts:
            continue
        if path.suffix.lower() not in TEXT_SUFFIXES and path.name not in {"LICENSE"}:
            continue
        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        rel = path.relative_to(ROOT)
        low = content.lower()
        for term in BANNED_TERMS:
            if term in low:
                err(f"{rel}: contains banned term")
        for label, pat in SECRET_PATTERNS:
            if pat.search(content):
                err(f"{rel}: possible secret detected ({label})")
        for label, pat in PII_PATTERNS:
            for m in pat.finditer(content):
                err(f"{rel}: possible PII detected ({label}): {m.group(0)[:3]}***")

    # Catalog sync.
    expected_rows = []
    for name in sorted(skill_names):
        fm = skill_names[name]
        in_bundles = sorted(b for b, members in bundles.items() if name in members)
        expected_rows.append({
            "name": name,
            "category": str(fm.get("category", "")),
            "description": str(fm.get("description", "")),
            "tags": ";".join(fm.get("tags") or []),
            "version": str(fm.get("version", "")),
            "author": str(fm.get("author", "")),
            "license": str(fm.get("license", "")),
            "bundles": ";".join(in_bundles),
            "path": f"skills/{name}/SKILL.md",
        })

    cat = ROOT / "catalog.csv"
    if not cat.is_file():
        err("catalog.csv missing (run scripts/build-stats.py)")
    else:
        with cat.open(encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f))
        if rows != expected_rows:
            err("catalog.csv is out of sync with skills/ and bundles/ (run scripts/build-stats.py)")

    sj = ROOT / "skills.json"
    if not sj.is_file():
        err("skills.json missing (run scripts/build-stats.py)")
    else:
        try:
            data = json.loads(sj.read_text(encoding="utf-8"))
            names = sorted(s.get("name") for s in data.get("skills", []))
            if names != sorted(skill_names):
                err("skills.json skill list is out of sync (run scripts/build-stats.py)")
            if sorted(b.get("name") for b in data.get("bundles", [])) != sorted(bundles):
                err("skills.json bundle list is out of sync (run scripts/build-stats.py)")
        except json.JSONDecodeError as e:
            err(f"skills.json: invalid JSON ({e})")

    docs_sj = ROOT / "docs" / "skills.json"
    if not docs_sj.is_file():
        err("docs/skills.json missing (run scripts/build-stats.py)")
    elif sj.is_file() and docs_sj.read_text(encoding="utf-8") != sj.read_text(encoding="utf-8"):
        err("docs/skills.json differs from skills.json (run scripts/build-stats.py)")

    for w in warnings:
        print(f"WARNING: {w}")
    for e in errors:
        print(f"ERROR: {e}")
    print(
        f"Checked {len(skill_dirs)} skills, {len(bundles)} bundles. "
        f"{len(errors)} error(s), {len(warnings)} warning(s)."
    )
    if errors:
        print("VALIDATION FAILED")
        return 1
    print("VALIDATION PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
