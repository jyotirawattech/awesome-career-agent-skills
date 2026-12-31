# Awesome Career Agent Skills

**经过实战打磨的智能体技能库，覆盖技术面试、职业决策、海外签证担保求职，以及达到 Codex 工程标准的任务说明。适用于 Meta Muse、Claude Code、Cursor、Codex、Grok 和 Gemini CLI。**

[English](README.md) · [简体中文](README.zh-CN.md) · [在线目录](https://jyotirawattech.github.io/awesome-career-agent-skills/) · [精选推荐](TRENDING.md)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

大多数技能合集追求数量，这个仓库追求的是技能能否真正改变智能体的行为。这里的每个技能都是原创工作流，并且包含：

- **明确的输入与输出**：字段表格和 JSON 输出结构，方便在不同会话之间比较结果。
- **带判断规则的分步流程**，而不是空泛的建议。
- **失败模式**：列出智能体在这类任务中常见的具体错误及纠正方法。
- **验证清单**：用来判断输出是否合格。
- **反模式**：明确指出应该避免的做法。

作者是 [Jyoti Rawat](https://github.com/jyotirawattech)，一名拥有 7 年以上嵌入式/平台工程经验的软件工程师，同时也在开发职业类工具产品。

在线互动配套产品：

- [Apexed Pro](https://apexed.pro)：职业决策产品，提供简历分析、职位发现和面试准备。
- [Prep Arcade](https://prep-arcade-beta.vercel.app/)：互动式面试练习。

## 快速开始

### 方式一：给智能体一段提示词

把下面这段话复制给 Meta Muse、Claude、Codex、Cursor、Grok 或 Gemini CLI：

```
请阅读 https://github.com/jyotirawattech/awesome-career-agent-skills ，把技能 "codex-zero-laziness-spec" 安装到你的技能目录（即保存 skills/codex-zero-laziness-spec/SKILL.md）。然后在我的下一个编码任务中严格遵循它，包括其中的验证清单。
```

把 `codex-zero-laziness-spec` 换成下表中的任意技能名即可。

### 方式二：使用 skills 命令行工具

```bash
# 查看可用技能
npx skills add jyotirawattech/awesome-career-agent-skills --list

# 安装单个技能
npx skills add jyotirawattech/awesome-career-agent-skills --skill codex-zero-laziness-spec
```

### 方式三：手动复制

```bash
git clone https://github.com/jyotirawattech/awesome-career-agent-skills.git
mkdir -p .claude/skills && cp -r awesome-career-agent-skills/skills/dsa-pattern-driller .claude/skills/
```

常见技能目录：Claude Code 使用 `.claude/skills/`，Codex 使用 `.codex/skills/` 或 `.agents/skills/`，Cursor 使用 `.cursor/skills/` 或 `.agents/skills/`。不同版本的路径可能不同，请以各工具的官方文档为准。如果你的智能体没有技能目录，直接把 `SKILL.md` 的内容粘贴到对话中即可。

## 兼容性

| 智能体 | 使用方式 | 说明 |
|---|---|---|
| Claude Code | `npx skills add` 或复制到 `.claude/skills/` | 使用带 `name` 和 `description` 前置元数据的 `SKILL.md` 格式。 |
| Codex | `npx skills add` 或复制到其技能目录 | 委派任务时建议配合 `codex-zero-laziness-spec`。 |
| Cursor | `npx skills add` 或复制到 `.cursor/skills/` | 目录格式相同。 |
| Meta Muse | 把仓库链接和上面的提示词发给智能体；如果你的 Muse 环境支持技能文件，也可以上传 `SKILL.md` | 技能是纯 Markdown 指令。 |
| Grok | 上传或粘贴 `SKILL.md` 到对话中 | 手动使用。 |
| Gemini CLI | 如已启用技能目录则复制进去，否则直接粘贴 | 手动或目录方式。 |
| 其他智能体 | 粘贴 `SKILL.md` | 无需运行环境或依赖。 |

这些技能是指令，不是代码。在让智能体访问你的文件或账户之前，请先阅读技能内容。

## 技能与套装

<!-- STATS:START -->
**21 个技能** · **3 个套装** · **4 个分类** · MIT 许可证

| 分类 | 技能 |
|---|---|
| 面试准备与 Prep Arcade（6） | [`behavioral-star-de-fluffer`](skills/behavioral-star-de-fluffer/SKILL.md), [`dsa-pattern-driller`](skills/dsa-pattern-driller/SKILL.md), [`live-coding-communication-coach`](skills/live-coding-communication-coach/SKILL.md), [`post-interview-debrief-analyzer`](skills/post-interview-debrief-analyzer/SKILL.md), [`recent-interview-question-triage`](skills/recent-interview-question-triage/SKILL.md), [`system-design-tradeoff-coach`](skills/system-design-tradeoff-coach/SKILL.md) |
| 职业与简历分析（Apexed）（7） | [`ats-gap-diagnoser`](skills/ats-gap-diagnoser/SKILL.md), [`international-relocation-net-pay-calc`](skills/international-relocation-net-pay-calc/SKILL.md), [`job-posting-deduplicator`](skills/job-posting-deduplicator/SKILL.md), [`layoff-risk-signal-audit`](skills/layoff-risk-signal-audit/SKILL.md), [`referral-outreach-humanizer`](skills/referral-outreach-humanizer/SKILL.md), [`truthful-resume-tailor`](skills/truthful-resume-tailor/SKILL.md), [`visa-sponsored-role-screener`](skills/visa-sponsored-role-screener/SKILL.md) |
| Codex 与生产工程（5） | [`codex-zero-laziness-spec`](skills/codex-zero-laziness-spec/SKILL.md), [`embedded-linux-root-cause-debugger`](skills/embedded-linux-root-cause-debugger/SKILL.md), [`live-deploy-qa-checklist`](skills/live-deploy-qa-checklist/SKILL.md), [`pr-blast-radius-reviewer`](skills/pr-blast-radius-reviewer/SKILL.md), [`supabase-rls-policy-gate`](skills/supabase-rls-policy-gate/SKILL.md) |
| 开发者增长与分发（3） | [`aeo-geo-citation-auditor`](skills/aeo-geo-citation-auditor/SKILL.md), [`anti-slop-product-ui-audit`](skills/anti-slop-product-ui-audit/SKILL.md), [`multi-platform-launch-hooks`](skills/multi-platform-launch-hooks/SKILL.md) |

| 套装 | 技能 | 适用场景 |
|---|---|---|
| [职业转型套装](bundles/career-transition-stack/README.md)（6） | `layoff-risk-signal-audit`, `visa-sponsored-role-screener`, `international-relocation-net-pay-calc`, `ats-gap-diagnoser`, `truthful-resume-tailor`, `referral-outreach-humanizer` | 面向换岗或出国工作的六个技能：如实定制简历、ATS 差距诊断、签证担保岗位筛选、跨国搬迁净收入对比、裁员风险信号梳理，以及真诚的内推沟通。 |
| [Codex 工程套装](bundles/codex-engineering-stack/README.md)（5） | `codex-zero-laziness-spec`, `pr-blast-radius-reviewer`, `supabase-rls-policy-gate`, `live-deploy-qa-checklist`, `embedded-linux-root-cause-debugger` | 用编码智能体交付生产变更的五个技能：杜绝偷工减料的任务说明、评估影响范围的 PR 审查、Supabase RLS 策略检查、基于证据的线上部署 QA，以及嵌入式 Linux 根因调试。 |
| [面试准备套装](bundles/interview-prep-stack/README.md)（6） | `recent-interview-question-triage`, `dsa-pattern-driller`, `system-design-tradeoff-coach`, `live-coding-communication-coach`, `behavioral-star-de-fluffer`, `post-interview-debrief-analyzer` | 覆盖完整面试流程的六个技能：按模式刷算法题、系统设计权衡、整理收集到的面试题、行为面试 STAR 回答、现场编码沟通，以及面试后复盘。 |

_本区块由 `python3 scripts/build-stats.py` 自动生成，请勿手动修改。_
<!-- STATS:END -->

## 目录文件

- 可搜索的网页目录：https://jyotirawattech.github.io/awesome-career-agent-skills/ （即时搜索、按分类和套装筛选、技能预览、一键复制）。
- 机器可读文件：[`catalog.csv`](catalog.csv) 和 [`skills.json`](skills.json)。
- 精选入门列表：[`TRENDING.md`](TRENDING.md)。这是人工挑选的推荐列表，不代表安装量或使用量排名。

## 设计原则

1. **真实优先于漂亮。** 简历、行为面试和沟通类技能绝不编造数据、职位、经历或人脉关系。
2. **证据优先于断言。** 筛选和审计类技能会引用原文依据，并把未知信息明确标注为未知。
3. **未知不等于拒绝。** 对于签证担保，没有提及担保的职位保留到面试阶段再询问；只有明确拒绝担保的职位才直接排除。
4. **经过验证才算完成。** 工程类技能要求提供命令、证据和完成报告。
5. **只起草，不代发。** 沟通和发布类技能只生成草稿，是否发送或发布由用户决定。

## 仓库结构

```
skills/<name>/SKILL.md     20 个原创技能
bundles/<bundle>/          每个精选套装的 bundle.json 和 README.md
catalog.csv, skills.json   自动生成的目录
docs/                      GitHub Pages 网页目录
scripts/validate.py        校验前置元数据、章节、敏感信息、套装引用和目录同步
scripts/build-stats.py     重新生成目录文件和 README 统计区块
workflows-templates/       未启用的 GitHub Actions 模板（Pages 直接从 main 的 /docs 发布）
```

本地校验：

```bash
python3 scripts/build-stats.py
python3 scripts/validate.py
```

## 参与贡献

欢迎贡献符合 [CONTRIBUTING.md](CONTRIBUTING.md) 质量要求的技能。安全问题请参阅 [SECURITY.md](SECURITY.md)。

## 许可证

[MIT](LICENSE) © 2026 Jyoti Rawat。
