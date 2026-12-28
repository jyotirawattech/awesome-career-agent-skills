---
name: codex-zero-laziness-spec
description: Write implementation specs for coding agents (Codex, Claude Code, Cursor, and others) that leave no room for shortcuts. Defines scope, non-goals, exact files, acceptance criteria, required tests, verification commands, forbidden shortcuts, and a completion report format, with one change per task.
category: engineering
tags: [codex, specs, coding-agents, acceptance-criteria, definition-of-done]
version: 1.0.0
author: jyotirawattech
license: MIT
---

# Codex Zero-Laziness Spec

Coding agents often do the minimum that looks like completion: they stub a function, skip tests, change unrelated files, or report success without running anything. The fix is a spec that defines done precisely and requires evidence. This skill turns a rough request into a spec an agent cannot satisfy halfway.

## When to use

- Before handing a coding task to Codex or another coding agent.
- After an agent delivered partial work and you need to re-issue the task precisely.
- When splitting a large feature into small, verifiable tasks.

## Inputs

| Field | Type | Required | Notes |
|---|---|---|---|
| `request` | string | yes | The rough task in the user's words. |
| `repo_context` | string | no | Relevant files, frameworks, commands, conventions. |
| `known_constraints` | list | no | e.g. "do not change public API", "no new dependencies". |
| `verification_commands` | list | no | Test, lint, build commands that exist in the repo. |
| `task_size_rule` | string | no | Default: one fix or one feature slice per task. |

## Spec template

Every spec produced must contain these sections, in this order:

1. **Goal**: one or two sentences describing the observable outcome.
2. **Context**: current behavior, relevant files, and why the change is needed.
3. **Scope**: exact files or modules expected to change. If unknown, instruct the agent to list them before editing.
4. **Non-goals**: what must not change (APIs, unrelated refactors, formatting sweeps, dependency upgrades).
5. **Requirements**: numbered, testable statements. Each starts with "The system must" or "The change must".
6. **Edge cases**: explicit list the implementation must handle.
7. **Acceptance criteria**: checklist that a reviewer can verify without reading the agent's claims.
8. **Required tests**: specific test cases to add or update, including at least one failure or edge case.
9. **Verification commands**: exact commands to run, and what passing looks like.
10. **Forbidden shortcuts**: explicit list (see below).
11. **Unknowns and decisions**: questions the agent must resolve by reading the code, and decisions it must not make alone.
12. **Completion report format**: what the agent must report back.

## Forbidden shortcuts (default list)

- Marking the task complete without running the verification commands.
- Reporting tests as passing without including the command output summary.
- Skipping, deleting, or weakening existing tests to make the suite pass.
- Adding `skip`, `only`, or broad lint disables to hide failures.
- Leaving TODO stubs, placeholder returns, or mocked behavior in production code.
- Changing files outside scope without explaining why.
- Hardcoding values that should come from configuration or inputs.
- Claiming a UI works without checking the rendered result when UI is in scope.
- Introducing new dependencies without approval.
- Catching and swallowing errors to avoid failures.

## Workflow

1. **Restate the request** as an observable outcome. If the request contains several independent changes, split into separate tasks and say so.
2. **Inspect context.** If repo context is provided, identify files, test framework, and commands. If not, write the spec so the agent must discover and list them first.
3. **Write requirements** that are testable. Replace vague words ("improve", "handle properly", "robust") with measurable behavior.
4. **List edge cases** relevant to the change: empty input, nulls, large input, concurrency, permissions, time zones, encoding, network failure, as applicable.
5. **Define acceptance criteria** as observable checks.
6. **Specify tests** with names and expected results.
7. **Add verification commands** from the repo, or instruct the agent to find and report them.
8. **Add forbidden shortcuts**, tailored to the task.
9. **Define the completion report**: files changed, requirements mapped to evidence, commands run with results, tests added, anything not done and why.
10. **Review the spec** against the checklist below.

## Outputs

A Markdown spec following the template, plus:

```json
{
  "task_title": "",
  "split_into": ["task 1", "task 2"],
  "requirements_count": 0,
  "edge_cases_count": 0,
  "acceptance_criteria_count": 0,
  "open_questions_for_user": ["..."]
}
```

## Completion report format (included in every spec)

```
## Completion report
- Files changed: <list with one-line reason each>
- Requirements: <R1: done/not done, evidence>, ...
- Commands run: <command> -> <pass/fail, key output>
- Tests added/updated: <names>
- Not done: <items and reasons>
- Risks / follow-ups: <list>
```

## Failure modes

| Failure | Symptom | Correction |
|---|---|---|
| Vague spec | "Make it better" | Convert to observable requirements. |
| Multi-change task | Several fixes bundled | Split; one change per task. |
| No verification | Spec lacks commands | Add commands or discovery instruction. |
| Over-prescription | Dictates internal implementation unnecessarily | Specify behavior and constraints, not every line. |
| Missing non-goals | Agent refactors unrelated code | Add explicit non-goals. |
| Hidden unknowns | Spec assumes architecture not confirmed | List unknowns to resolve by reading code. |

## Verification checklist

- [ ] Spec has all 12 sections.
- [ ] Task covers one change.
- [ ] Requirements are testable and numbered.
- [ ] Edge cases are listed.
- [ ] Acceptance criteria can be checked independently.
- [ ] Required tests include an edge or failure case.
- [ ] Verification commands are present.
- [ ] Forbidden shortcuts are present.
- [ ] Completion report format is included.

## Anti-patterns

- "Fix the bug" with no reproduction or expected behavior.
- Asking for "production-ready" without defining what that means.
- Accepting an agent's summary as proof instead of command output.
- Letting the agent decide scope when scope is known.

## Example requirement rewrite

Vague: "Handle errors properly in the upload endpoint."

Testable:
- R1: The upload endpoint must return HTTP 413 with error code `FILE_TOO_LARGE` when the file exceeds the configured limit.
- R2: The upload endpoint must return HTTP 415 with error code `UNSUPPORTED_TYPE` for file types not in the allowlist.
- R3: Failed uploads must not leave partial files in storage.
