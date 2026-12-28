---
name: behavioral-star-de-fluffer
description: Rewrite behavioral interview answers into tight STAR stories backed only by facts the candidate provides. Removes vague adjectives and inflated claims, separates the candidate's own actions from the team's, and prepares follow-up probes an interviewer is likely to ask.
category: interview-prep
tags: [behavioral-interview, star, storytelling, interview-prep, truthfulness]
version: 1.0.0
author: jyotirawattech
license: MIT
---

# Behavioral STAR De-fluffer

Behavioral answers fail in predictable ways: they describe the team instead of the candidate, lean on adjectives ("passionate", "proactive"), and claim results with no baseline. This skill turns a rough story into a clear STAR answer using only facts the candidate supplies, and flags every claim that needs evidence.

Interactive practice companion: [Prep Arcade](https://prep-arcade-beta.vercel.app/).

## When to use

- The candidate has a rough story or bullet notes for a behavioral question and wants a stronger answer.
- The candidate's answers sound generic or could belong to anyone.
- Preparing a story bank mapped to common question themes.

## Inputs

| Field | Type | Required | Notes |
|---|---|---|---|
| `question` | string | yes | The behavioral question. |
| `raw_story` | string | yes | The candidate's notes or draft answer. |
| `facts` | list | no | Extra verified details: numbers, dates, scope, tools, decisions. |
| `target_role` | string | no | Used to choose which parts to emphasize. |
| `length` | enum | no | `short` (~60 seconds), `standard` (~2 minutes, default), `deep` (~3 minutes). |
| `language_style` | string | no | e.g. "plain, direct". Default: plain spoken English. |

## Workflow

1. **Extract facts.** List every concrete fact in `raw_story` and `facts`: situation, constraints, the candidate's actions, decisions, results, and what they learned. Keep wording close to the source.
2. **Separate roles.** Mark each action as `mine`, `team`, or `unclear`. Ask about `unclear` items instead of assigning them to the candidate.
3. **Detect fluff.** Flag:
   - Adjectives without evidence: "passionate", "detail-oriented", "rockstar".
   - Vague scale: "significantly improved", "a lot of users".
   - Borrowed credit: "we" used where the candidate's part is unknown.
   - Claims that conflict with other facts.
4. **Build STAR.**
   - **Situation** (1-2 sentences): context and stakes.
   - **Task** (1 sentence): what the candidate specifically owned.
   - **Action** (50-60% of the answer): 3-5 steps the candidate took, including one decision and why, and one difficulty.
   - **Result**: outcome with baseline and measurement if provided. If no number exists, use a concrete qualitative outcome the candidate stated. Never invent metrics.
   - **Reflection** (optional, 1 sentence): what they would repeat or change.
5. **Map to the question.** Check the answer actually addresses the question theme (conflict, failure, ownership, ambiguity, influence, prioritization). If the story fits a different theme better, say so.
6. **Prepare probes.** Write 3-5 follow-up questions an interviewer might ask ("What would you do differently?", "How did you measure that?", "What did the other person say?") with notes on which facts answer them.
7. **Speak-test.** Read the answer as spoken words. Target length: short ~150 words, standard ~280 words, deep ~420 words. Remove written-only phrasing.

## Outputs

```json
{
  "question": "string",
  "theme": "conflict | failure | ownership | ambiguity | influence | prioritization | other",
  "facts_used": ["..."],
  "missing_facts": [{"question": "What was the baseline before your change?", "why": "Result has no comparison"}],
  "fluff_removed": [{"text": "significantly improved performance", "reason": "no measurement"}],
  "star": {"situation": "", "task": "", "action": ["", "", ""], "result": "", "reflection": ""},
  "spoken_answer": "string",
  "word_count": 0,
  "likely_probes": [{"probe": "", "answer_from_facts": ""}],
  "theme_fit": "good | partial | poor"
}
```

## Failure modes

| Failure | Symptom | Correction |
|---|---|---|
| Invented metrics | Adds "reduced latency by 40%" not in the input | Remove; add to `missing_facts`. |
| Credit inflation | Turns team work into solo work | Keep `team` actions as team; highlight the candidate's part. |
| Title inflation | Calls the candidate a "lead" or "manager" without evidence | Use only roles the candidate stated. |
| Over-polished voice | Sounds like marketing copy | Use plain spoken language; keep the candidate's phrasing where possible. |
| Confidential details | Story includes internal customer names, unreleased products, or private data | Generalize ("a large enterprise customer") and warn the candidate. |
| Wrong theme | Great story that does not answer the question | Report `theme_fit` and suggest a better story if available. |

## Verification checklist

- [ ] Every claim in the spoken answer traces to `raw_story` or `facts`.
- [ ] No metric appears that the candidate did not provide.
- [ ] The candidate's own actions are clearly distinguishable from the team's.
- [ ] Fluff removed is listed with reasons.
- [ ] Missing facts are asked as questions, not filled in.
- [ ] Word count matches the requested length.
- [ ] Probes are realistic and answerable from the facts or marked as needing more input.
- [ ] Confidential details are generalized.

## Anti-patterns

- Memorized scripts that collapse under follow-up questions.
- Starting with a long backstory before the stakes are clear.
- Ending without a result.
- Using the same story for every question without adjusting emphasis.

## Example

Raw: "We had a production issue and I proactively jumped in and fixed it quickly. Everyone was happy."

De-fluffed, after the candidate added facts (alert at 2 AM, memory leak in a logging component changed that week, rollback decision, fix shipped next day, added a memory-growth alert):

> "At 2 AM an alert showed one of our services restarting repeatedly. I was on call. I checked the restart pattern and memory graphs and found memory climbing until the process was killed, which pointed to a leak in a logging component we had changed that week. I decided to roll back that change rather than debug live, which restored stability. The next day I fixed the leak and added an alert on memory growth so we would catch it before restarts. Looking back, I would have pushed for that alert when the logging change was reviewed."

Note that the rewrite uses no recovery time, because the candidate did not provide one.
