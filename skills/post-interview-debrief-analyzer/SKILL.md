---
name: post-interview-debrief-analyzer
description: Within 24 hours of an interview, capture what was asked, where the candidate got stuck, and what signals the interviewer gave, then separate facts from interpretation and turn the debrief into a concrete follow-up and practice plan.
category: interview-prep
tags: [interview-debrief, retrospective, follow-up, interview-prep, reflection]
version: 1.0.0
author: jyotirawattech
license: MIT
---

# Post-Interview Debrief Analyzer

Memory of an interview fades quickly and gets rewritten by anxiety or optimism. A structured debrief within a day captures the questions, the sticking points, and the signals accurately, and converts them into practice and follow-up actions. This skill keeps what happened separate from what the candidate thinks it means.

## When to use

- Right after an interview round, ideally within 24 hours.
- After a rejection, to extract lessons before details are forgotten.
- Across several interviews, to find repeated weak spots.

## Inputs

| Field | Type | Required | Notes |
|---|---|---|---|
| `interview` | object | yes | `{company, role, round, date, format, duration_min}`. Company may be anonymized. |
| `recall` | string | yes | The candidate's free-form recollection. |
| `questions_asked` | list | no | Questions as remembered. |
| `self_assessment` | string | no | How the candidate thinks it went. |
| `interviewer_signals` | list | no | Things the interviewer said or did, as observed. |
| `prior_debriefs` | list | no | Earlier debrief outputs, to detect patterns. |
| `follow_up_deadline` | date | no | If a thank-you or materials were requested. |

## Workflow

1. **Capture before judging.** Turn `recall` into a timeline: intro, each question, candidate's approach, interviewer reactions, closing. Ask up to five targeted questions for missing pieces (for example, "Did you finish the coding problem?", "Did they ask about time complexity?").
2. **Label every statement** as one of:
   - `fact`: something said or done ("I did not finish the second part").
   - `observation`: interviewer behavior without meaning attached ("The interviewer checked the time twice").
   - `interpretation`: the candidate's reading ("They seemed bored").
   - `unknown`: could not be recalled.
3. **Analyze each question.** For each: topic, what the candidate did, where they got stuck, what a stronger answer would include. Do not claim the "expected" answer is certain; phrase it as a strong approach.
4. **Signal review.** List observations and give 2-3 possible readings each, including neutral ones. Never convert a single observation into a predicted outcome.
5. **Find patterns.** If `prior_debriefs` exist, compare stuck points and themes across interviews.
6. **Actions.**
   - Practice actions: specific topics or drills, with a time estimate.
   - Follow-up actions: thank-you note draft points, requested materials. Draft only; never send.
   - Process actions: questions to ask the recruiter (timeline, next steps).
7. **Outcome estimate.** If asked "did I pass?", answer with evidence for and against, and state that the outcome is unknown until the company responds.

## Outputs

```json
{
  "interview": {"company": "", "role": "", "round": "", "date": "YYYY-MM-DD"},
  "timeline": [{"phase": "", "notes": "", "label": "fact | observation | interpretation | unknown"}],
  "questions": [{"question": "", "topic": "", "what_i_did": "", "stuck_point": "", "stronger_approach": ""}],
  "signals": [{"observation": "", "possible_readings": ["", "", ""]}],
  "patterns_across_interviews": ["..."],
  "actions": {
    "practice": [{"item": "", "minutes": 0}],
    "follow_up_draft_points": ["..."],
    "questions_for_recruiter": ["..."]
  },
  "outcome_read": {"evidence_positive": [], "evidence_negative": [], "verdict": "unknown"},
  "memory_gaps": ["..."]
}
```

## Failure modes

| Failure | Symptom | Correction |
|---|---|---|
| Mind reading | "The interviewer didn't like you" | Keep observations separate; list multiple readings. |
| Outcome prediction stated as fact | "You definitely passed" | Use evidence for/against and `unknown`. |
| Reassurance over diagnosis | Only positive comments | Name specific stuck points with stronger approaches. |
| Harshness without evidence | "You failed the design" | Tie critique to what the candidate reported doing. |
| Late recall treated as exact | Treats fuzzy memory as precise quotes | Mark uncertain recall as `unknown` or approximate. |
| Sending follow-ups | Sends a thank-you email | Draft points only; the candidate decides and sends. |

## Verification checklist

- [ ] Every timeline item has a label.
- [ ] Interpretations are not presented as facts.
- [ ] Each question has a stuck point or is marked as handled well.
- [ ] Signals list more than one possible reading.
- [ ] Outcome verdict is `unknown` unless the company has responded.
- [ ] Follow-up content is a draft, not sent.
- [ ] Memory gaps are listed.

## Anti-patterns

- Waiting a week to debrief.
- Only recording questions and ignoring how the candidate answered.
- Replaying one awkward moment and ignoring the rest.
- Using the debrief to catastrophize instead of planning practice.

## Example signal entry

| Observation | Possible readings |
|---|---|
| Interviewer moved to the next question quickly after my answer | They had a fixed list and were on schedule; my answer was sufficient; my answer missed something and they chose not to probe |
