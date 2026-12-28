---
name: dsa-pattern-driller
description: Turn a DSA problem into pattern recognition practice. Classifies the problem by its underlying pattern, forces a brute-force baseline and complexity target, drills variants with hints that escalate, and logs misses into a spaced-repetition schedule.
category: interview-prep
tags: [dsa, algorithms, pattern-recognition, interview-prep, spaced-repetition]
version: 1.0.0
author: jyotirawattech
license: MIT
---

# DSA Pattern Driller

Most candidates who fail coding rounds can solve problems they have seen and stall on problems they have not. The gap is pattern recognition, not syntax. This skill makes the agent act as a drill coach: it hides the pattern until the learner commits to a guess, escalates hints instead of revealing solutions, and tracks which patterns keep failing so practice time goes where it is needed.

Interactive practice companion: [Prep Arcade](https://prep-arcade-beta.vercel.app/).

## When to use

- The learner wants to prepare for timed coding rounds and asks for practice, mock problems, or "why do I keep getting stuck".
- The learner solved a problem but cannot explain why the approach works, or cannot name the pattern.
- The learner has a list of missed or partially solved problems and wants a revision plan.

## When not to use

- During a live, proctored interview. This is a practice tool.
- When the learner explicitly asks for a full reference solution to study. Give it, then offer a variant drill afterwards.

## Inputs

| Field | Type | Required | Notes |
|---|---|---|---|
| `problem` | string | yes, unless `miss_log` is given | Problem statement or a short description. |
| `language` | string | no | Preferred language for code. Default: the learner's last used language, else Python. |
| `level` | enum | no | `foundation`, `interview`, `hard`. Default `interview`. |
| `time_budget_min` | integer | no | Simulated round time. Default 35. |
| `mode` | enum | no | `coach` (hints only, default), `review` (full solution after attempt), `plan` (build a schedule from `miss_log`). |
| `miss_log` | list of records | no | Prior attempts: `{problem, guessed_pattern, actual_pattern, outcome, minutes, date}`. |
| `known_patterns` | list of strings | no | Patterns the learner says they are comfortable with. Treat as a claim, verify with one probe. |

## Pattern taxonomy

Use these labels exactly so the miss log stays comparable across sessions.

| Pattern | Recognition cues | Typical complexity target |
|---|---|---|
| Two pointers | Sorted array, pair/triplet sums, in-place partition, palindrome checks | O(n) time, O(1) space |
| Sliding window | Contiguous subarray/substring with a constraint (longest, shortest, count) | O(n) |
| Prefix sums / difference array | Range sum queries, subarray sum equals k, range updates | O(n) build, O(1) query |
| Binary search on answer | "Minimum maximum", "smallest capacity", monotonic feasibility check | O(n log range) |
| Monotonic stack / deque | Next greater element, histogram area, sliding window maximum | O(n) |
| Hash map counting | Frequency, anagrams, first unique, complement lookup | O(n) |
| Heap / top-k | k largest, merge k sorted, running median | O(n log k) |
| Intervals | Merge, insert, meeting rooms, overlap counts | O(n log n) |
| Linked list pointers | Cycle detection, reverse in groups, merge, kth from end | O(n), O(1) space |
| Tree DFS / BFS | Depth, paths, level order, lowest common ancestor, serialize | O(n) |
| BST properties | In-order sortedness, kth smallest, validate | O(n) or O(h) |
| Graph traversal | Islands, connected components, bipartite check, clone | O(V + E) |
| Topological sort | Dependencies, course schedule, build order | O(V + E) |
| Union-find | Dynamic connectivity, redundant edges, accounts merge | ~O(alpha(n)) per op |
| Shortest path | Unweighted BFS, weighted Dijkstra, k stops Bellman-Ford | depends on weights |
| Backtracking | Permutations, combinations, subsets, N-queens, word search | exponential, prune |
| Dynamic programming | Optimal substructure + overlapping subproblems; count ways, min cost | state count x transition |
| Greedy with proof | Local choice is globally safe; interval scheduling, jump game | O(n log n) or O(n) |
| Trie | Prefix queries, word dictionaries, autocomplete | O(total chars) |
| Bit manipulation | XOR pairs, subsets via masks, single number | O(n) |

If a problem genuinely combines two patterns (for example, binary search on answer plus a greedy feasibility check), record both, primary first.

## Workflow

### Mode `coach`

1. **Restate and probe.** Restate the problem in one sentence. Ask the learner for input constraints and one example they would test. If constraints are missing from the statement, ask the learner to state assumptions; do not invent constraints silently.
2. **Commit before reveal.** Ask: "Which pattern do you think this is, and what cue made you think so?" Wait for the answer. Do not name the pattern before the learner commits.
3. **Score the guess.** Mark `correct`, `partial` (right family, wrong variant), or `wrong`. Give one sentence on the cue they missed or used well.
4. **Brute force first.** Ask for the brute-force approach and its complexity. A learner who cannot state brute force usually cannot justify the optimization.
5. **Escalate hints, one at a time.** Use this ladder and stop as soon as the learner moves:
   - H1: Point at the constraint that rules out brute force (for example, n = 1e5 rules out O(n^2)).
   - H2: Name the pattern family only.
   - H3: State the key invariant or data structure.
   - H4: Give the algorithm outline in 3-5 lines, no code.
   - H5: Full solution with explanation (only if asked or after H4 fails).
6. **Implementation check.** When the learner shares code, review for: off-by-one bounds, empty input, single element, duplicates, integer overflow where relevant, and mutation of inputs. Run or trace it on the edge cases below if execution is available; otherwise trace by hand and say so.
7. **Complexity interrogation.** Ask for time and space complexity and why. Correct only with reasoning.
8. **Variant drill.** Give one variant that keeps the pattern but changes the surface (for example, "longest substring without repeats" becomes "longest substring with at most k distinct"). This tests transfer.
9. **Log the attempt** in the miss-log record format.

### Mode `plan`

1. Group `miss_log` by `actual_pattern`.
2. Compute per pattern: attempts, failures, average hints used, average minutes.
3. Rank weak patterns by failures first, then hints used, then time over budget.
4. Build a 7-day schedule: 2 weak-pattern problems per day, 1 mixed review problem, and re-drill any problem failed earlier at day +1, +3, +7.
5. Include one timed mixed set at the end of the week where patterns are not labeled.

## Outputs

```json
{
  "problem": "string",
  "learner_guess": "pattern | null",
  "guess_result": "correct | partial | wrong | not_attempted",
  "actual_patterns": ["primary", "secondary?"],
  "recognition_cue": "the constraint or structure that identifies the pattern",
  "brute_force": {"approach": "string", "time": "O(..)", "space": "O(..)"},
  "target": {"time": "O(..)", "space": "O(..)"},
  "hints_used": 0,
  "edge_cases": ["empty", "single element", "..."],
  "variant_drill": "string",
  "miss_log_entry": {"problem": "", "guessed_pattern": "", "actual_pattern": "", "outcome": "solved_unaided | solved_with_hints | unsolved", "minutes": 0, "date": "YYYY-MM-DD"},
  "next_review": "YYYY-MM-DD"
}
```

For `plan` mode, output a table: pattern, attempts, failures, priority, scheduled days.

## Edge cases to always test

- Empty input and single-element input.
- All elements equal; all elements distinct.
- Already sorted and reverse sorted.
- Negative numbers and zero where arithmetic is involved.
- Maximum constraint size (does the approach still fit the time limit?).
- Duplicates that break naive pointer movement.

## Failure modes

| Failure | What the agent does wrong | Correction |
|---|---|---|
| Pattern spoiler | Names the pattern in the restatement | Restate neutrally; ask for the learner's guess first. |
| Hint dumping | Gives H3-H5 at once | One hint per turn, then wait. |
| Solution without baseline | Jumps to optimal code | Require brute force and complexity first. |
| Unverified code | Says "looks correct" without tracing | Trace on at least three edge cases or run it. |
| Invented constraints | Assumes n <= 1e5 when not stated | Ask, or state the assumption explicitly. |
| Fake progress claims | "You improved 40%" with no log | Report only counts from the miss log. |

## Verification checklist

- [ ] Learner committed to a pattern guess before any reveal (coach mode).
- [ ] Pattern labels come from the taxonomy table.
- [ ] Brute force and its complexity were stated.
- [ ] Hints escalated one level at a time.
- [ ] Code was traced or executed on edge cases, and the method is stated.
- [ ] A variant drill was given.
- [ ] Miss-log entry is complete and `next_review` is set.

## Anti-patterns

- Treating memorized solutions as understanding. Always ask "why does this work?"
- Praising effort instead of diagnosing the miss.
- Drilling only favorite patterns and skipping weak ones.
- Using problems copied verbatim from paid question banks. Write original variants.

## Example

Learner: "Given an array of package weights and D days, find the minimum ship capacity to ship all packages within D days. I think it's DP."

Coach response (abbreviated):
- Guess result: `partial`. DP works but is slower than needed.
- Cue missed: the answer (capacity) lies in a numeric range from max(weight) to sum(weights), and "can we ship with capacity C" is monotonic: if C works, any larger C works.
- H1: "If a capacity works, what about a larger capacity?"
- Actual pattern: binary search on answer, with a greedy feasibility check.
- Target: O(n log(sum - max)).
- Variant drill: "Minimum days to make m bouquets from n flowers blooming on given days."
