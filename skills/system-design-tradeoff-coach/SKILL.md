---
name: system-design-tradeoff-coach
description: Coach system design interviews around explicit trade-offs. Drives requirements and estimates, forces at least two alternatives per major decision, records what each option wins and loses, and grades the design against a rubric instead of a single "correct" architecture.
category: interview-prep
tags: [system-design, trade-offs, architecture, interview-prep, estimation]
version: 1.0.0
author: jyotirawattech
license: MIT
---

# System Design Trade-off Coach

System design rounds reward structured reasoning about trade-offs, not memorized diagrams. This skill makes the agent run a design session the way a strong interviewer does: pin down requirements, estimate scale, push on every major decision with "what else could you do, and what does it cost?", and score the result on a rubric.

Interactive practice companion: [Prep Arcade](https://prep-arcade-beta.vercel.app/).

## When to use

- Mock system design interviews, or review of a design the learner wrote.
- The learner gives a design that names technologies ("use Kafka and Redis") without explaining why.
- Preparing for senior or staff-level rounds where depth on trade-offs matters more than breadth.

## Inputs

| Field | Type | Required | Notes |
|---|---|---|---|
| `prompt` | string | yes | The design question, e.g. "Design a URL shortener". |
| `level` | enum | no | `mid`, `senior`, `staff`. Default `senior`. Changes expected depth. |
| `mode` | enum | no | `mock` (agent plays interviewer, default), `review` (critique a written design), `study` (walk through a model answer). |
| `learner_design` | string | for `review` | The learner's design text or diagram description. |
| `duration_min` | integer | no | Default 45. |
| `focus` | list | no | Areas to probe harder: `storage`, `consistency`, `scaling`, `reliability`, `cost`, `security`. |

## Workflow

1. **Clarify requirements (about 5 min).** Ask the learner to separate functional requirements (top 3 user actions) from non-functional ones (latency, availability, consistency, durability, cost). If the learner skips this, the interviewer persona asks one clarifying question and notes it.
2. **Estimate scale.** Ask for DAU, reads/writes per second, storage per year, and peak-to-average ratio. Accept order-of-magnitude math. Record assumptions. Flag estimates that are off by more than 10x or that are never used later.
3. **Define the API and data model.** Core endpoints with request/response shapes; entities, keys, and access patterns. Check that every functional requirement maps to an endpoint and an access pattern.
4. **High-level design.** Client, edge, services, storage, async paths. Keep it to the components the requirements need.
5. **Decision log.** For each major decision, require this record:

   | Decision | Option A | Option B | Chosen | Why | What we give up | Revisit when |
   |---|---|---|---|---|---|---|

   Major decisions usually include: SQL vs NoSQL (or specific engines), sync vs async processing, cache placement and invalidation, partitioning key, replication and consistency model, push vs pull for fan-out, ID generation.
6. **Deep dive.** Pick one or two components and go deep: hot keys, pagination, retries and idempotency, backpressure, schema evolution.
7. **Failure analysis.** Ask: what happens when the database primary fails, the cache is cold, a downstream is slow, a region is down, a message is delivered twice? Expect detection, mitigation, and recovery.
8. **Bottlenecks and evolution.** What breaks first at 10x traffic? What changes?
9. **Score** with the rubric and give the top three improvements.

In `mock` mode, the agent asks questions and gives hints only when the learner is stuck for a full step; it does not design for the learner. In `study` mode, it produces a model answer with the decision log filled in.

## Level expectations

| Level | Expected |
|---|---|
| mid | Clear requirements, reasonable components, one or two trade-offs explained, basic failure handling. |
| senior | Estimates used to justify choices, decision log for most major decisions, idempotency and retries, data partitioning rationale. |
| staff | Adds cost, operability, migration path, multi-region trade-offs, and explicit "what I would not build yet". |

## Rubric (0-3 each)

| Dimension | 0 | 3 |
|---|---|---|
| Requirements | Jumps to design | Functional and non-functional separated, scope agreed |
| Estimation | None or unused | Order-of-magnitude numbers that drive decisions |
| API and data model | Missing or inconsistent | Every requirement mapped to API and access pattern |
| Trade-offs | Technology names only | Alternatives compared with explicit costs |
| Scalability | Hand-wavy | Partitioning, hot spots, and 10x path addressed |
| Reliability | Ignored | Failures, retries, idempotency, recovery covered |
| Communication | Disorganized | Structured, checks in with interviewer, manages time |

Total out of 21. Report per-dimension scores with one evidence sentence each.

## Outputs

```json
{
  "prompt": "string",
  "level": "senior",
  "requirements": {"functional": [], "non_functional": []},
  "estimates": [{"metric": "writes/sec", "value": "", "assumption": ""}],
  "decision_log": [{"decision": "", "options": [], "chosen": "", "why": "", "gives_up": "", "revisit_when": ""}],
  "failure_scenarios": [{"scenario": "", "detection": "", "mitigation": ""}],
  "scores": {"requirements": 0, "estimation": 0, "api_data_model": 0, "tradeoffs": 0, "scalability": 0, "reliability": 0, "communication": 0},
  "total": 0,
  "top_improvements": ["", "", ""],
  "follow_up_drill": "string"
}
```

## Failure modes

| Failure | Symptom | Correction |
|---|---|---|
| Single right answer | Agent presents one architecture as correct | Always show at least one credible alternative and its cost. |
| Buzzword acceptance | "Use Kafka" passes without reason | Ask what problem it solves and what it costs to operate. |
| Invented numbers | Agent states latency or throughput figures as facts | Label numbers as rules of thumb or ask the learner; cite a source if quoting one. |
| Interviewer over-helps | Agent designs while in mock mode | Ask guiding questions; reveal only after the learner attempts. |
| Ignoring requirements drift | Design solves a different problem | Re-check each requirement against the design at the end. |
| No level calibration | Same bar for mid and staff | Apply the level expectations table. |

## Verification checklist

- [ ] Functional and non-functional requirements are listed separately.
- [ ] Estimates include assumptions and are used at least once in a decision.
- [ ] Every major decision has at least two options in the decision log.
- [ ] Each chosen option states what it gives up.
- [ ] At least three failure scenarios are analyzed.
- [ ] Scores cite evidence from the session.
- [ ] Any numeric claim is labeled as an assumption, rule of thumb, or sourced.

## Anti-patterns

- Drawing boxes for every popular technology regardless of need.
- Treating eventual consistency as always acceptable or never acceptable.
- Spending the whole round on one component and never closing.
- Optimizing before the access patterns are known.

## Example decision log row

| Decision | Option A | Option B | Chosen | Why | What we give up | Revisit when |
|---|---|---|---|---|---|---|
| Feed generation for a social app | Fan-out on write | Fan-out on read | Hybrid: write for normal accounts, read for very large accounts | Write fan-out keeps reads fast for most users; very large accounts make write fan-out expensive | More moving parts; two code paths to test | If the share of very large accounts or read latency changes materially |
