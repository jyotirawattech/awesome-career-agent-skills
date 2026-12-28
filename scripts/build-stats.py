#!/usr/bin/env python3
"""Regenerate catalog files and stats blocks for awesome-career-agent-skills.

Writes:
  catalog.csv          one row per skill
  skills.json          full catalog (skills with content, bundles, stats)
  docs/skills.json     copy served by GitHub Pages
  docs/catalog.csv     copy served by GitHub Pages
  README.md, README.zh-CN.md   stats block between <!-- STATS:START --> / <!-- STATS:END -->
  TRENDING.md          featured list between <!-- FEATURED:START --> / <!-- FEATURED:END -->

Standard library only. Run from anywhere: python3 scripts/build-stats.py
"""
from __future__ import annotations

import csv
import io
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validate import parse_frontmatter  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent

CATEGORY_LABELS = {
    "interview-prep": "Interview Prep & Prep Arcade",
    "career-intelligence": "Career & Resume Intelligence (Apexed)",
    "engineering": "Codex & Production Engineering",
    "builder-growth": "Builder Growth & Distribution",
}
CATEGORY_ORDER = list(CATEGORY_LABELS)

# Curated starter order. This is an editorial recommendation, not usage data.
FEATURED = [
    ("codex-zero-laziness-spec", "Fixes the most common coding-agent failure: 'done' is never defined."),
    ("truthful-resume-tailor", "Tailors a resume to a job description without inventing experience."),
    ("visa-sponsored-role-screener", "Separates explicit sponsorship refusals from postings that are simply silent."),
    ("dsa-pattern-driller", "Trains pattern recognition with escalating hints instead of solution dumps."),
    ("supabase-rls-policy-gate", "Turns Row Level Security review into a repeatable CI gate."),
    ("system-design-tradeoff-coach", "Forces explicit trade-offs and grades designs on a rubric."),
    ("live-deploy-qa-checklist", "Separates 'passed' from 'not checked' after a deployment."),
    ("behavioral-star-de-fluffer", "Removes fluff from STAR answers while keeping every claim defensible."),
]


def read_skills() -> list[dict]:
    skills = []
    for sdir in sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir()):
        path = sdir / "SKILL.md"
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8")
        fm, body = parse_frontmatter(text, path)
        if fm is None:
            raise SystemExit(f"{path}: invalid frontmatter")
        skills.append({
            "name": fm["name"],
            "description": fm["description"],
            "category": fm["category"],
            "category_label": CATEGORY_LABELS.get(fm["category"], fm["category"]),
            "tags": fm.get("tags") or [],
            "version": fm["version"],
            "author": fm["author"],
            "license": fm["license"],
            "path": f"skills/{fm['name']}/SKILL.md",
            "word_count": len(body.split()),
            "content": text,
        })
    skills.sort(key=lambda s: (CATEGORY_ORDER.index(s["category"]) if s["category"] in CATEGORY_ORDER else 99, s["name"]))
    return skills


def read_bundles() -> list[dict]:
    bundles = []
    bdir = ROOT / "bundles"
    if bdir.is_dir():
        for d in sorted(p for p in bdir.iterdir() if p.is_dir()):
            bj = d / "bundle.json"
            if bj.is_file():
                data = json.loads(bj.read_text(encoding="utf-8"))
                data["path"] = f"bundles/{d.name}/README.md"
                bundles.append(data)
    return bundles


def write_catalog(skills: list[dict], bundles: list[dict]) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["name", "category", "description", "tags", "version", "author", "license", "bundles", "path"])
    for s in sorted(skills, key=lambda s: s["name"]):
        in_bundles = sorted(b["name"] for b in bundles if s["name"] in b.get("skills", []))
        w.writerow([
            s["name"], s["category"], s["description"], ";".join(s["tags"]), s["version"],
            s["author"], s["license"], ";".join(in_bundles), s["path"],
        ])
    text = buf.getvalue()
    (ROOT / "catalog.csv").write_text(text, encoding="utf-8")
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "catalog.csv").write_text(text, encoding="utf-8")
    return text


def write_json(skills: list[dict], bundles: list[dict]) -> dict:
    cats = []
    for c in CATEGORY_ORDER:
        members = [s["name"] for s in skills if s["category"] == c]
        if members:
            cats.append({"id": c, "label": CATEGORY_LABELS[c], "count": len(members), "skills": members})
    data = {
        "repo": "jyotirawattech/awesome-career-agent-skills",
        "author": "jyotirawattech",
        "license": "MIT",
        "companions": [
            {"name": "Apexed Pro", "url": "https://apexed.pro"},
            {"name": "Prep Arcade", "url": "https://prep-arcade-beta.vercel.app/"},
        ],
        "stats": {
            "skills": len(skills),
            "bundles": len(bundles),
            "categories": len(cats),
            "total_skill_words": sum(s["word_count"] for s in skills),
        },
        "categories": cats,
        "bundles": [
            {k: b.get(k) for k in ("name", "title", "description", "companion", "skills", "path")}
            for b in bundles
        ],
        "featured": [{"name": n, "reason": r} for n, r in FEATURED],
        "skills": skills,
    }
    text = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    (ROOT / "skills.json").write_text(text, encoding="utf-8")
    (ROOT / "docs" / "skills.json").write_text(text, encoding="utf-8")
    return data


def embed_catalog(json_text: str) -> None:
    page = ROOT / "docs" / "index.html"
    if not page.is_file():
        print("WARNING: docs/index.html not found; skipping embed")
        return
    html = page.read_text(encoding="utf-8")
    start = '<script id="embedded-catalog" type="application/json">'
    end = "</script>"
    i = html.find(start)
    if i == -1:
        print("WARNING: embedded catalog marker not found in docs/index.html")
        return
    j = html.find(end, i + len(start))
    safe = json_text.strip().replace("</", "<\\/")
    new = html[: i + len(start)] + "\n" + safe + "\n" + html[j:]
    if new != html:
        page.write_text(new, encoding="utf-8")


def replace_block(path: Path, start: str, end: str, content: str) -> bool:
    if not path.is_file():
        return False
    text = path.read_text(encoding="utf-8")
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.DOTALL)
    if not pattern.search(text):
        print(f"WARNING: markers {start} / {end} not found in {path.name}")
        return False
    new = pattern.sub(lambda _: f"{start}\n{content}\n{end}", text)
    if new != text:
        path.write_text(new, encoding="utf-8")
    return True


def stats_block_en(skills, bundles, data) -> str:
    lines = [
        f"**{len(skills)} skills** · **{len(bundles)} bundles** · **{len(data['categories'])} categories** · MIT licensed",
        "",
        "| Category | Skills |",
        "|---|---|",
    ]
    for c in data["categories"]:
        names = ", ".join(f"[`{n}`](skills/{n}/SKILL.md)" for n in c["skills"])
        lines.append(f"| {c['label']} ({c['count']}) | {names} |")
    lines += ["", "| Bundle | Skills | Best for |", "|---|---|---|"]
    for b in bundles:
        members = ", ".join(f"`{s}`" for s in b.get("skills", []))
        lines.append(f"| [{b['title']}](bundles/{b['name']}/README.md) ({len(b.get('skills', []))}) | {members} | {b['description']} |")
    lines += ["", "_This block is generated by `python3 scripts/build-stats.py`. Do not edit by hand._"]
    return "\n".join(lines)


ZH_CATEGORY = {
    "interview-prep": "面试准备与 Prep Arcade",
    "career-intelligence": "职业与简历分析（Apexed）",
    "engineering": "Codex 与生产工程",
    "builder-growth": "开发者增长与分发",
}
ZH_BUNDLE = {
    "interview-prep-stack": ("面试准备套装", "覆盖完整面试流程的六个技能：按模式刷算法题、系统设计权衡、整理收集到的面试题、行为面试 STAR 回答、现场编码沟通，以及面试后复盘。"),
    "career-transition-stack": ("职业转型套装", "面向换岗或出国工作的六个技能：如实定制简历、ATS 差距诊断、签证担保岗位筛选、跨国搬迁净收入对比、裁员风险信号梳理，以及真诚的内推沟通。"),
    "codex-engineering-stack": ("Codex 工程套装", "用编码智能体交付生产变更的五个技能：杜绝偷工减料的任务说明、评估影响范围的 PR 审查、Supabase RLS 策略检查、基于证据的线上部署 QA，以及嵌入式 Linux 根因调试。"),
}


def stats_block_zh(skills, bundles, data) -> str:
    lines = [
        f"**{len(skills)} 个技能** · **{len(bundles)} 个套装** · **{len(data['categories'])} 个分类** · MIT 许可证",
        "",
        "| 分类 | 技能 |",
        "|---|---|",
    ]
    for c in data["categories"]:
        names = ", ".join(f"[`{n}`](skills/{n}/SKILL.md)" for n in c["skills"])
        lines.append(f"| {ZH_CATEGORY.get(c['id'], c['label'])}（{c['count']}） | {names} |")
    lines += ["", "| 套装 | 技能 | 适用场景 |", "|---|---|---|"]
    for b in bundles:
        title, desc = ZH_BUNDLE.get(b["name"], (b["title"], b["description"]))
        members = ", ".join(f"`{s}`" for s in b.get("skills", []))
        lines.append(f"| [{title}](bundles/{b['name']}/README.md)（{len(b.get('skills', []))}） | {members} | {desc} |")
    lines += ["", "_本区块由 `python3 scripts/build-stats.py` 自动生成，请勿手动修改。_"]
    return "\n".join(lines)


def featured_block(skills) -> str:
    by_name = {s["name"]: s for s in skills}
    lines = [
        "| # | Skill | Category | Why it is featured |",
        "|---|---|---|---|",
    ]
    i = 0
    for name, reason in FEATURED:
        s = by_name.get(name)
        if not s:
            continue
        i += 1
        lines.append(f"| {i} | [`{name}`](skills/{name}/SKILL.md) | {s['category_label']} | {reason} |")
    lines += ["", "_Generated by `python3 scripts/build-stats.py` from the curated list in that script._"]
    return "\n".join(lines)


def main() -> int:
    skills = read_skills()
    bundles = read_bundles()
    write_catalog(skills, bundles)
    data = write_json(skills, bundles)
    embed_catalog(json.dumps(data, ensure_ascii=False))
    replace_block(ROOT / "README.md", "<!-- STATS:START -->", "<!-- STATS:END -->", stats_block_en(skills, bundles, data))
    replace_block(ROOT / "README.zh-CN.md", "<!-- STATS:START -->", "<!-- STATS:END -->", stats_block_zh(skills, bundles, data))
    replace_block(ROOT / "TRENDING.md", "<!-- FEATURED:START -->", "<!-- FEATURED:END -->", featured_block(skills))
    print(f"Built catalog for {len(skills)} skills and {len(bundles)} bundles.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
