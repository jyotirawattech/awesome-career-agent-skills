---
name: recent-interview-question-triage
description: Turn a messy pile of interview questions the user collected (notes, transcribed screenshots, pasted forum posts) into a deduplicated, tagged, prioritized prep list, with source and date kept on every item and no invented "recently asked" claims.
category: interview-prep
tags: [interview-prep, question-bank, triage, prioritization, provenance]
version: 1.0.0
author: jyotirawattech
license: MIT
---

# Recent Interview Question Triage

Candidates collect interview questions from many places: their own past interviews, friends, public forums, recruiter hints. The pile is usually duplicated, undated, and mixed across rounds. This skill turns that pile into a prioritized study list while keeping track of where each question came from and how reliable that source is.

Interactive practice companion: [Prep Arcade](https://prep-arcade-beta.vercel.app/).

## When to use

- The user pastes or uploads a collection of interview questions and asks what to study first.
- The user has an interview scheduled and wants to focus prep on the rounds and topics that collection suggests.
- The user wants to merge several question lists into one without duplicates.

## Inputs

| Field | Type | Required | Notes |
|---|---|---|---|
| `questions` | list | yes | Each item: `{text, source, source_date, company, role, round}`. Only `text` is required; missing fields stay `unknown`. |
| `target` | object | no | `{company, role, level, rounds: [], interview_date}`. |
| `hours_available` | number | no | Total prep hours before the interview. |
| `self_rating` | map | no | Topic to 1-5 confidence, as stated by the user. |
| `today` | date | no | Used for recency scoring. Default: current date. |

The skill works only on questions the user provides. It does not claim to know what a company "is asking right now" unless the provided items show it, and it says so.

## Workflow

1. **Normalize.** Trim, fix casing, strip numbering. Keep the original text in `original_text`.
2. **Classify each question** by:
   - `round`: `online_assessment`, `coding`, `system_design`, `low_level_design`, `behavioral`, `domain` (e.g. embedded, databases, networking), `hiring_manager`, `unknown`.
   - `topic`: a short topic label (e.g. "sliding window", "caching", "conflict with teammate", "memory allocation").
   - `difficulty`: `easy`, `medium`, `hard`, or `n/a` for behavioral.
3. **Deduplicate.** Merge items that ask the same thing with different wording. Keep a `variants` list and count `occurrences`. Merge only when the core task is the same; "reverse a linked list" and "reverse a linked list in groups of k" stay separate but linked as `related`.
4. **Record provenance.** For each merged item keep every source and date. Assign `source_reliability`:
   - `first_hand`: the user's own interview.
   - `second_hand`: a friend or colleague told the user.
   - `public_post`: a forum or blog post the user pasted.
   - `unknown`.
5. **Score priority** (0-10), showing the components:
   - Relevance to target company/role/rounds: 0-4.
   - Frequency (`occurrences`): 0-2.
   - Recency of newest source date: 0-2 (unknown date scores 0, not a guess).
   - Weakness: 0-2, from `self_rating` (lower confidence means higher score). If no rating, use 1 and mark it as default.
6. **Build the plan.** Allocate `hours_available` across items by priority, grouped by round. Reserve about 20% of time for mixed timed practice.
7. **Flag gaps.** Rounds in `target.rounds` with no questions in the collection are listed as gaps, with a suggestion to prepare standard topics for that round. Do not fill gaps with invented "reported" questions.

## Outputs

```json
{
  "items": [
    {
      "id": "Q01",
      "canonical_text": "string",
      "original_text": "string",
      "variants": ["..."],
      "related": ["Q07"],
      "round": "coding",
      "topic": "sliding window",
      "difficulty": "medium",
      "occurrences": 3,
      "sources": [{"source": "", "source_date": "YYYY-MM-DD | unknown", "reliability": "first_hand"}],
      "priority": 7.5,
      "priority_breakdown": {"relevance": 3, "frequency": 2, "recency": 1.5, "weakness": 1}
    }
  ],
  "gaps": [{"round": "system_design", "note": "No questions collected for this round"}],
  "plan": [{"day": "YYYY-MM-DD", "items": ["Q01"], "hours": 2, "activity": "solve + review"}],
  "deferred": ["Q12"],
  "caveats": ["Recency unknown for 6 items"]
}
```

Also produce a readable table sorted by priority.

## Failure modes

| Failure | Symptom | Correction |
|---|---|---|
| Invented recency | "This is trending at X this month" with no dated source | Only use dates present in the input; otherwise `unknown`. |
| Over-merging | Different problems collapsed into one | Merge only identical core tasks; link variants as `related`. |
| Lost provenance | Sources dropped during merge | Keep all sources on the merged item. |
| Company stereotyping | Assumes a company asks only one style | Base relevance on the target rounds and collected items. |
| Plan ignores time | Plan needs 30 hours, user has 8 | Fit the plan to `hours_available` and list what was deferred. |
| Confidential material | User pastes assessment content marked confidential | Warn the user and suggest practicing equivalent original problems instead. |

## Verification checklist

- [ ] Every output item keeps `original_text` or variants and its sources.
- [ ] Unknown dates and sources are labeled `unknown`, not filled in.
- [ ] Duplicates are merged and `occurrences` is correct.
- [ ] Priority breakdown adds up to the priority score.
- [ ] Plan fits the available hours.
- [ ] Gaps are listed without fabricated questions.
- [ ] No statement claims what a company currently asks beyond the provided evidence.

## Anti-patterns

- Ranking by difficulty instead of relevance and weakness.
- Treating a single anonymous post as strong evidence.
- Producing a list of 200 questions with no ordering.
- Encouraging memorization of leaked questions.

## Example

Input: 14 pasted questions for a backend role; 3 are variants of "find top k frequent elements"; 5 have no date.

Output excerpt:

| ID | Question | Round | Topic | Count | Newest source | Priority |
|---|---|---|---|---|---|---|
| Q01 | Top k frequent elements | coding | heap / top-k | 3 | 2026-11-30 (public_post) | 8.0 |
| Q02 | Design a rate limiter | system_design | rate limiting | 2 | unknown | 6.0 |
