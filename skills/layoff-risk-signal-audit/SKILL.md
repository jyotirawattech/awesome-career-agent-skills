---
name: layoff-risk-signal-audit
description: Review public, job-related signals about an employer's stability (official announcements, regulatory filings, hiring changes, restructuring news) and organize them by source, date, and strength, without predicting outcomes or using private or confidential information.
category: career-intelligence
tags: [layoff-risk, employer-stability, career-planning, public-signals, apexed]
version: 1.0.0
author: jyotirawattech
license: MIT
---

# Layoff Risk Signal Audit

People often sense instability at work but cannot tell which signals matter. This skill organizes public, work-related signals into a clear picture, separates strong evidence from rumor, and turns it into preparation steps the person controls. It does not predict layoffs and does not use confidential internal information.

## When to use

- The user wants to understand publicly visible stability signals about their employer or a prospective employer.
- Comparing offers where company stability matters.
- Planning a financial and career buffer.

## Inputs

| Field | Type | Required | Notes |
|---|---|---|---|
| `employer` | string | yes | Company name as publicly known. |
| `signals` | list | yes | User-provided public items: `{text, source_url, source_type, date}`. |
| `role_context` | object | no | `{function, location, tenure_band}`. Optional; used only for relevance, not personal risk scoring. |
| `user_goals` | list | no | e.g. "decide whether to start interviewing", "build emergency fund". |
| `today` | date | no | For recency. |

Only public sources should be used: company announcements, earnings reports, regulatory filings (for example, legally required mass-layoff notices where applicable), reputable news, and public job-posting trends. Do not ask for or use confidential internal documents, private messages, or colleagues' personal information.

## Signal strength guide

| Strength | Examples |
|---|---|
| Strong | Official company announcement of layoffs or restructuring; regulatory filing of mass layoffs; earnings report stating workforce reductions |
| Medium | Repeated restructuring news from reputable outlets; sustained hiring freeze reported publicly; discontinued product lines announced publicly |
| Weak | Anonymous forum posts; social media rumors; single anecdotal reports |
| Counter-signal | Public hiring growth in the user's function; new investment or expansion announcements |

## Workflow

1. **Filter sources.** Keep public, job-related signals. Exclude personal, health, or private information. Flag confidential material if the user pasted it and do not analyze it.
2. **Normalize.** For each signal record source type, date, and what exactly it says. Quote key phrases.
3. **Rate strength** using the guide. Rate recency: within 3 months, 3-12 months, older.
4. **Group by theme:** workforce changes, financial results, product or business changes, hiring trends, leadership changes, counter-signals.
5. **Summarize the picture** in plain language: what the strong signals say, what is uncertain, and what counter-signals exist. Do not output a probability of layoff.
6. **Preparation actions** the user controls:
   - Update resume and evidence of recent work (without taking confidential material).
   - Know severance, notice, and benefits terms from the user's own employment documents or official policy, if they choose to check.
   - Review emergency savings target.
   - Keep interview skills warm.
   - Understand local unemployment or visa implications if relevant, pointing to official sources.
7. **Questions to clarify** through appropriate channels, such as public statements or official HR policies.

## Outputs

```json
{
  "employer": "",
  "signals": [
    {"text": "", "quote": "", "source_url": "", "source_type": "official | filing | news | forum | social", "date": "YYYY-MM-DD", "strength": "strong | medium | weak | counter", "recency": "recent | mid | old"}
  ],
  "themes": [{"theme": "workforce changes", "summary": "", "signal_count": 0}],
  "picture": "plain-language summary without probabilities",
  "uncertainties": ["..."],
  "preparation_actions": [{"action": "", "why": ""}],
  "excluded_items": [{"reason": "confidential or private", "count": 0}]
}
```

## Failure modes

| Failure | Symptom | Correction |
|---|---|---|
| Prediction | "70% chance of layoffs" | Describe signals and uncertainty; no probabilities. |
| Rumor as fact | Treats anonymous posts as strong | Rate weak and label source type. |
| Confidential input | Analyzes internal documents | Exclude and warn. |
| Personal inference | Infers risk from personal traits or private life | Out of scope; ignore. |
| Stale signals | Old news treated as current | Show dates and recency. |
| Fear amplification | Alarmist language | Neutral wording; focus on controllable preparation. |
| Ignoring counter-signals | Only lists negative items | Include counter-signals. |

## Verification checklist

- [ ] Every signal has a source type and date or is marked unknown.
- [ ] Strength ratings follow the guide.
- [ ] No probability or prediction is stated.
- [ ] Confidential or private items are excluded.
- [ ] Counter-signals are included if present.
- [ ] Preparation actions are controllable by the user.
- [ ] Tone is neutral.

## Anti-patterns

- Making career decisions based only on anonymous posts.
- Sharing internal documents externally to "prove" risk.
- Waiting for certainty before preparing basics like an updated resume.
- Confusing company-wide news with certainty about one team.
