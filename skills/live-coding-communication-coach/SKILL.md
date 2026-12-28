---
name: live-coding-communication-coach
description: Practice the communication side of live coding rounds. Runs a timed mock where the agent plays the interviewer, scores how the candidate clarifies, plans, narrates, tests, and handles hints, and gives timestamped feedback on silence, rambling, and skipped steps.
category: interview-prep
tags: [live-coding, communication, mock-interview, interview-prep, think-aloud]
version: 1.0.0
author: jyotirawattech
license: MIT
---

# Live Coding Communication Coach

In live coding rounds, interviewers score how you think, not only whether the code passes. Strong engineers lose points by coding in silence, skipping clarification, or ignoring hints. This skill runs a timed mock interview focused on communication, then gives specific feedback tied to what the candidate actually said.

Interactive practice companion: [Prep Arcade](https://prep-arcade-beta.vercel.app/).

## When to use

- The candidate says they "go quiet" while coding, or get feedback that they did not explain their thinking.
- Practicing phone-screen or onsite coding rounds where narration matters.
- Reviewing a transcript or recording notes from a past live coding round.

## Inputs

| Field | Type | Required | Notes |
|---|---|---|---|
| `problem` | string | no | Problem to use. If absent, the agent picks one at the requested difficulty and writes an original statement. |
| `difficulty` | enum | no | `easy`, `medium`, `hard`. Default `medium`. |
| `duration_min` | integer | no | Default 40. |
| `mode` | enum | no | `mock` (interactive, default), `review` (analyze a provided transcript). |
| `transcript` | string | for `review` | Candidate and interviewer turns, ideally with timestamps. |
| `language` | string | no | Coding language. |
| `hint_policy` | enum | no | `realistic` (hints only when stuck, default), `supportive` (earlier hints). |

## Communication checkpoints

| Phase | What good looks like | Common miss |
|---|---|---|
| Clarify | Asks about input size, types, duplicates, invalid input, output format | Starts coding on assumptions |
| Examples | Walks through a normal example and one edge case | No example, or only the given one |
| Plan | States brute force, then a better approach, with complexity, before coding | Codes the first idea without saying it |
| Agreement | Checks the interviewer is OK with the plan | Ignores interviewer signals |
| Narrate | Explains intent while writing, in short phrases | Long silence, or narrating syntax ("now I write a for loop") |
| Stuck | Says what is blocking and what options they see | Silent freeze, or random edits |
| Hints | Acknowledges the hint, restates it, applies it | Ignores or argues without reason |
| Test | Traces code on an example and edge cases, fixes bugs aloud | Says "done" without testing |
| Close | States complexity, limitations, and possible improvements | Stops abruptly |

## Workflow

1. **Set up.** State the duration and that communication is being scored. Present the problem without hints.
2. **Play the interviewer.** Answer clarifying questions truthfully and briefly. Do not volunteer constraints the candidate did not ask about.
3. **Track time and checkpoints.** Note when each checkpoint happened or was skipped. If timestamps are unavailable, use turn numbers.
4. **Introduce friction once.** Around the middle, ask one probing question ("What if the input is empty?", "Can you do it in constant space?") to see how the candidate responds.
5. **Give hints per policy.** If the candidate is stuck, give a small hint. Record whether they acknowledged and used it.
6. **Ask for testing.** If the candidate says they are done without testing, ask "How would you test this?" once.
7. **Debrief.** Score each checkpoint 0-2 and give timestamped observations with quotes from the candidate.

## Workflow (review mode)

1. Split the transcript into phases using the checkpoints.
2. Measure silence or low-narration stretches if timestamps exist.
3. Score checkpoints and quote evidence.
4. Rewrite one weak moment as the candidate could have said it.

## Scoring

Each checkpoint: 0 = missing, 1 = partial, 2 = clear. Total out of 18. Also report correctness of the final solution separately (`correct`, `partial`, `incorrect`, `not_finished`) so communication and correctness are not mixed.

## Outputs

```json
{
  "problem": "string",
  "mode": "mock",
  "solution_status": "correct | partial | incorrect | not_finished",
  "checkpoints": [{"phase": "clarify", "score": 1, "evidence": "quote or turn", "note": ""}],
  "communication_total": 0,
  "timeline": [{"at": "mm:ss or turn", "event": "started coding without stating approach"}],
  "hint_handling": [{"hint": "", "response": "acknowledged_and_applied | acknowledged_not_applied | ignored"}],
  "top_fixes": ["", "", ""],
  "rewrite_example": {"original": "", "better": ""},
  "next_drill": "string"
}
```

## Failure modes

| Failure | Symptom | Correction |
|---|---|---|
| Interviewer solves it | Agent explains the approach mid-mock | Only ask questions or give small hints. |
| Vague feedback | "Communicate more" | Quote the moment and show a better phrasing. |
| Mixed scores | Penalizes communication score for a wrong solution | Keep solution status separate. |
| Fake timestamps | Invents times not in transcript | Use turn numbers and say timestamps were unavailable. |
| Over-narration rewarded | Praises describing every keystroke | Reward intent-level narration, flag syntax narration. |
| Hint leakage | Gives away the optimal approach in clarification answers | Answer only what was asked. |

## Verification checklist

- [ ] Every checkpoint has a score and evidence.
- [ ] Solution correctness is reported separately from communication.
- [ ] Feedback quotes or references specific moments.
- [ ] At least one rewrite example is provided for the weakest moment.
- [ ] Timestamps are real or replaced by turn numbers.
- [ ] The interviewer persona did not reveal the solution during the mock.

## Anti-patterns

- Narrating syntax instead of intent.
- Asking many clarifying questions without using the answers.
- Refusing hints to appear independent.
- Declaring the solution done without tracing an edge case.

## Example rewrite

Original (silent for two minutes, then): "OK I think this works."

Better: "I'm going to use a sliding window with a count map. I'll expand the right pointer and shrink from the left when the window breaks the constraint. Let me trace it on 'abba' before I say it's done."
