# Awesome Career Agent Skills

**Battle-tested agent skills for technical interviews, career decisions, international visa-sponsored job search, and Codex-grade engineering specs. Works with Meta Muse, Claude Code, Cursor, Codex, Grok, and Gemini CLI.**

[English](README.md) · [简体中文](README.zh-CN.md) · [Catalog](https://jyotirawattech.github.io/awesome-career-agent-skills/) · [Featured](TRENDING.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Validate](https://github.com/jyotirawattech/awesome-career-agent-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/jyotirawattech/awesome-career-agent-skills/actions/workflows/validate.yml)

Most skill collections optimize for count. This one optimizes for whether a skill changes the agent's behavior. Every skill here is an original workflow with:

- **Strict inputs and outputs**: tables of fields and JSON output schemas, so results are comparable across sessions.
- **Step-by-step workflows** with decision rules, not vague advice.
- **Failure modes**: the specific ways an agent gets this task wrong, and the correction.
- **Verification checklists** you can use to judge the output.
- **Anti-patterns** to avoid.

The skills are written by [Jyoti Rawat](https://github.com/jyotirawattech), a software engineer with 7+ years of experience in embedded/platform engineering who builds career tools.

Live interactive companions:

- [Apexed Pro](https://apexed.pro): career-decision product for resume intelligence, job discovery, and interview preparation.
- [Prep Arcade](https://prep-arcade-beta.vercel.app/): interactive interview practice.

## Contents

- [Quick start](#quick-start)
- [Compatibility](#compatibility)
- [Skills and bundles](#skills-and-bundles)
- [Catalog](#catalog)
- [Design principles](#design-principles)
- [Repository layout](#repository-layout)
- [Contributing](#contributing)
- [License](#license)

## Quick start

### Option 1: one prompt to your agent

Copy this into Meta Muse, Claude, Codex, Cursor, Grok, or Gemini CLI:

```
Read https://github.com/jyotirawattech/awesome-career-agent-skills and install the skill "codex-zero-laziness-spec" by saving skills/codex-zero-laziness-spec/SKILL.md into your skills directory. Then follow it exactly, including its verification checklist, for my next coding task.
```

Replace `codex-zero-laziness-spec` with any skill name from the tables below.

### Option 2: skills CLI

```bash
# List available skills
npx skills add jyotirawattech/awesome-career-agent-skills --list

# Install one skill
npx skills add jyotirawattech/awesome-career-agent-skills --skill codex-zero-laziness-spec
```

### Option 3: manual copy

```bash
git clone https://github.com/jyotirawattech/awesome-career-agent-skills.git
# Copy skills/<name>/ into your agent's skills directory, for example:
mkdir -p .claude/skills && cp -r awesome-career-agent-skills/skills/dsa-pattern-driller .claude/skills/
```

Common skills directories: Claude Code `.claude/skills/`, Codex `.codex/skills/` or `.agents/skills/`, Cursor `.cursor/skills/` or `.agents/skills/`. Check your agent's documentation, since paths can change between versions. If your agent has no skills directory, paste the contents of `SKILL.md` into the chat.

## Compatibility

| Agent | How to use | Notes |
|---|---|---|
| Claude Code | `npx skills add` or copy to `.claude/skills/` | Uses the `SKILL.md` format with `name` and `description` frontmatter. |
| Codex | `npx skills add` or copy to its skills directory | Pair with `codex-zero-laziness-spec` when delegating tasks. |
| Cursor | `npx skills add` or copy to `.cursor/skills/` | Same folder format. |
| Meta Muse | Give the agent the repo URL and the prompt above, or upload the `SKILL.md` if your Muse setup supports skill files | Skills are plain Markdown instructions. |
| Grok | Attach or paste the `SKILL.md` into the conversation | Manual use. |
| Gemini CLI | Copy into its skills directory if enabled, otherwise paste | Manual or directory-based. |
| Any other agent | Paste the `SKILL.md` | No runtime or dependencies required. |

The skills are instructions, not code. Review any skill before giving an agent access to your files or accounts.

## Skills and bundles

<!-- STATS:START -->
**20 skills** · **3 bundles** · **4 categories** · MIT licensed

| Category | Skills |
|---|---|
| Interview Prep & Prep Arcade (6) | [`behavioral-star-de-fluffer`](skills/behavioral-star-de-fluffer/SKILL.md), [`dsa-pattern-driller`](skills/dsa-pattern-driller/SKILL.md), [`live-coding-communication-coach`](skills/live-coding-communication-coach/SKILL.md), [`post-interview-debrief-analyzer`](skills/post-interview-debrief-analyzer/SKILL.md), [`recent-interview-question-triage`](skills/recent-interview-question-triage/SKILL.md), [`system-design-tradeoff-coach`](skills/system-design-tradeoff-coach/SKILL.md) |
| Career & Resume Intelligence (Apexed) (6) | [`ats-gap-diagnoser`](skills/ats-gap-diagnoser/SKILL.md), [`international-relocation-net-pay-calc`](skills/international-relocation-net-pay-calc/SKILL.md), [`layoff-risk-signal-audit`](skills/layoff-risk-signal-audit/SKILL.md), [`referral-outreach-humanizer`](skills/referral-outreach-humanizer/SKILL.md), [`truthful-resume-tailor`](skills/truthful-resume-tailor/SKILL.md), [`visa-sponsored-role-screener`](skills/visa-sponsored-role-screener/SKILL.md) |
| Codex & Production Engineering (5) | [`codex-zero-laziness-spec`](skills/codex-zero-laziness-spec/SKILL.md), [`embedded-linux-root-cause-debugger`](skills/embedded-linux-root-cause-debugger/SKILL.md), [`live-deploy-qa-checklist`](skills/live-deploy-qa-checklist/SKILL.md), [`pr-blast-radius-reviewer`](skills/pr-blast-radius-reviewer/SKILL.md), [`supabase-rls-policy-gate`](skills/supabase-rls-policy-gate/SKILL.md) |
| Builder Growth & Distribution (3) | [`aeo-geo-citation-auditor`](skills/aeo-geo-citation-auditor/SKILL.md), [`anti-slop-product-ui-audit`](skills/anti-slop-product-ui-audit/SKILL.md), [`multi-platform-launch-hooks`](skills/multi-platform-launch-hooks/SKILL.md) |

| Bundle | Skills | Best for |
|---|---|---|
| [Career Transition Stack](bundles/career-transition-stack/README.md) (6) | `layoff-risk-signal-audit`, `visa-sponsored-role-screener`, `international-relocation-net-pay-calc`, `ats-gap-diagnoser`, `truthful-resume-tailor`, `referral-outreach-humanizer` | Six skills for changing roles or moving countries: truthful resume tailoring, ATS gap diagnosis, visa sponsorship screening, relocation net-pay comparison, layoff-risk signal review, and human referral outreach. |
| [Codex Engineering Stack](bundles/codex-engineering-stack/README.md) (5) | `codex-zero-laziness-spec`, `pr-blast-radius-reviewer`, `supabase-rls-policy-gate`, `live-deploy-qa-checklist`, `embedded-linux-root-cause-debugger` | Five skills for shipping production changes with coding agents: zero-laziness specs, blast-radius PR review, Supabase RLS policy gating, evidence-based live deploy QA, and embedded Linux root-cause debugging. |
| [Interview Prep Stack](bundles/interview-prep-stack/README.md) (6) | `recent-interview-question-triage`, `dsa-pattern-driller`, `system-design-tradeoff-coach`, `live-coding-communication-coach`, `behavioral-star-de-fluffer`, `post-interview-debrief-analyzer` | Six skills that cover the full interview loop: pattern-based DSA drilling, system design trade-offs, triaging collected questions, behavioral STAR answers, live coding communication, and post-interview debriefs. |

_This block is generated by `python3 scripts/build-stats.py`. Do not edit by hand._
<!-- STATS:END -->

## Catalog

- Searchable web catalog: https://jyotirawattech.github.io/awesome-career-agent-skills/ (instant search, category and bundle filters, skill preview, one-click copy).
- Machine-readable: [`catalog.csv`](catalog.csv) and [`skills.json`](skills.json).
- Featured starter list: [`TRENDING.md`](TRENDING.md). It is a curated editorial list, not a ranking by installs or usage.

## Design principles

1. **Truth over polish.** Resume, behavioral, and outreach skills never invent metrics, titles, experience, or connections.
2. **Evidence over claims.** Screening and audit skills quote their sources and label unknowns as unknown.
3. **Unknown is not no.** For visa sponsorship, a silent posting stays an interview-stage question; only explicit refusals are hard exclusions.
4. **Done means verified.** Engineering skills require commands, evidence, and a completion report.
5. **Drafts, not sends.** Outreach and launch skills produce drafts; the user decides what to send or publish.

## Repository layout

```
skills/<name>/SKILL.md     20 original skills
bundles/<bundle>/          bundle.json + README.md for each curated stack
catalog.csv, skills.json   generated catalog
docs/                      GitHub Pages catalog (index.html, skills.json, catalog.csv)
scripts/validate.py        frontmatter, sections, secrets/PII, bundles, catalog sync
scripts/build-stats.py     regenerates catalog files and README stats
.github/workflows/         validation and Pages deployment
```

Validate locally:

```bash
python3 scripts/build-stats.py
python3 scripts/validate.py
```

## Contributing

Contributions are welcome if they meet the quality bar in [CONTRIBUTING.md](CONTRIBUTING.md). Security reports: see [SECURITY.md](SECURITY.md).

## License

[MIT](LICENSE) © 2026 Jyoti Rawat.
