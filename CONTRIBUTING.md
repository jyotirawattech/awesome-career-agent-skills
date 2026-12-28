# Contributing

Thanks for helping improve Awesome Career Agent Skills. The goal is a small set of skills that are genuinely useful, so quality matters more than count.

## Quality bar

A skill is accepted only if it:

1. Solves one clear task for engineers, job seekers, or builders.
2. Is original work. Do not copy skills from other repositories. If a skill builds on public documentation, link to it.
3. Contains all required sections: `## When to use`, `## Inputs`, `## Outputs`, `## Workflow`, `## Failure modes`, `## Verification checklist`, `## Anti-patterns`.
4. Defines inputs as a table and outputs as a JSON schema or structured table.
5. Lists concrete failure modes with corrections.
6. Avoids generic filler ("be helpful", "provide value", "leverage synergies").
7. Does not invent metrics, testimonials, or claims.
8. Contains no secrets, personal data, employer-confidential material, or offensive instructions.

## Frontmatter

```yaml
---
name: your-skill-name
description: One or two sentences describing what the skill does and when it helps.
category: interview-prep   # interview-prep | career-intelligence | engineering | builder-growth
tags: [tag-one, tag-two]
version: 1.0.0
author: jyotirawattech
license: MIT
---
```

The `name` must match the folder name under `skills/` and be lowercase kebab-case. For contributed skills, keep `author: jyotirawattech` as the repository maintainer and add yourself in the pull request description; attribution is recorded in the changelog or PR history.

## Workflow

1. Fork the repository and create a branch.
2. Add `skills/<your-skill-name>/SKILL.md`.
3. If the skill belongs in a bundle, add it to that bundle's `bundle.json`.
4. Regenerate catalog files:
   ```bash
   python3 scripts/build-stats.py
   python3 scripts/validate.py
   ```
5. Open a pull request describing the task the skill solves and include an example input and output.

## Pull request checklist

- [ ] `python3 scripts/validate.py` passes with 0 errors.
- [ ] Generated files (`catalog.csv`, `skills.json`, `docs/skills.json`) are committed.
- [ ] The skill was tried with at least one agent, and the PR says which one.
- [ ] No secrets or personal data are included.

## Reporting problems

Open an issue with the skill name, the agent you used, the input, and what went wrong.
