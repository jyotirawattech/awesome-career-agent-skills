---
name: pr-blast-radius-reviewer
description: Review a pull request by tracing what else it can break. Maps changed symbols to callers, contracts, data, configuration, permissions, and rollout paths, ranks risks with evidence, lists missing tests, and produces a review summary with blocking and non-blocking findings.
category: engineering
tags: [code-review, pull-request, blast-radius, regression-risk, testing]
version: 1.0.0
author: jyotirawattech
license: MIT
---

# PR Blast Radius Reviewer

Many review comments focus on style inside the diff and miss the code outside the diff that depends on it. This skill reviews a pull request by following its effects outward: who calls the changed code, which contracts change, what data or config is affected, and how the change would be rolled back.

## When to use

- Reviewing a PR before merge, especially changes to shared utilities, APIs, schemas, auth, or configuration.
- Checking an agent-generated PR for hidden scope.
- Preparing a risk summary for a release.

## Inputs

| Field | Type | Required | Notes |
|---|---|---|---|
| `diff` | string | yes | Unified diff or list of changed files with changes. |
| `pr_description` | string | no | Stated intent. |
| `repo_context` | string | no | Call sites, module map, dependency info, or search results for changed symbols. |
| `tests_changed` | list | no | Tests added or modified. |
| `ci_results` | list | no | CI checks and status. |
| `deploy_model` | string | no | e.g. "rolling deploy", "feature flags", "mobile clients with old versions". |

## Workflow

1. **State intent vs diff.** Summarize what the PR says it does and what the diff actually changes. Flag unrelated changes.
2. **Inventory changes.** For each file: change type (logic, signature, schema, config, dependency, UI, test), and symbols added, changed, or removed.
3. **Trace outward** for each changed symbol:
   - **Callers**: direct and indirect users, including other packages, jobs, scripts.
   - **Contracts**: API request/response shapes, function signatures, event schemas, CLI flags, error codes.
   - **Data**: migrations, stored formats, backfills, default values, nullability.
   - **Configuration**: env vars, feature flags, secrets references.
   - **Permissions and security**: auth checks, access policies, input validation.
   - **Performance**: new loops, queries in loops, removed caching, payload size.
   - **Compatibility**: old clients, rolling deploys where old and new versions run together.
4. **Check tests.** Which changed behaviors are covered? Which callers' behaviors are untested? Are tests asserting behavior or just executing code?
5. **Check CI.** Note failing or skipped checks. A skipped check is not a pass.
6. **Rank risks.**

   | Severity | Meaning |
   |---|---|
   | Blocking | Likely breakage, data loss, security exposure, or contract break without migration |
   | High | Plausible regression in important path, missing coverage |
   | Medium | Edge case or maintainability risk |
   | Low | Minor, optional improvement |

7. **Rollback check.** Can this be reverted safely? Do migrations reverse? Are flags available?
8. **Write the review** with findings, evidence, and suggested tests.

## Outputs

```json
{
  "intent_summary": "",
  "diff_summary": "",
  "unrelated_changes": ["..."],
  "change_inventory": [{"file": "", "type": "", "symbols": []}],
  "impact_map": [
    {"changed_symbol": "", "callers": [], "contracts": [], "data": [], "config": [], "permissions": [], "compatibility": []}
  ],
  "findings": [{"severity": "blocking", "title": "", "evidence": "file:line or diff hunk", "suggestion": ""}],
  "missing_tests": [{"behavior": "", "suggested_test": ""}],
  "ci_status": [{"check": "", "status": "pass | fail | skipped | unknown"}],
  "rollback": {"safe": true, "notes": ""},
  "verdict": "approve | approve_with_comments | request_changes"
}
```

## Failure modes

| Failure | Symptom | Correction |
|---|---|---|
| Diff-only review | Ignores callers outside changed files | Trace callers using repo context; if unavailable, list as unknown and request search. |
| Style nit flood | Many low findings hide real risks | Group nits; lead with blocking and high. |
| Invented callers | Names call sites not shown | Only list callers found in context; mark others unknown. |
| Skipped CI as pass | Treats skipped checks as green | Report skipped separately. |
| Missing migration risk | Schema change without compatibility plan | Check rolling deploy compatibility and rollback. |
| Trusting description | Accepts PR description as truth | Compare description to diff. |

## Verification checklist

- [ ] Intent and diff are compared.
- [ ] Unrelated changes are flagged.
- [ ] Each changed public symbol has an impact entry or is marked unknown.
- [ ] Findings cite evidence.
- [ ] Severity is assigned consistently.
- [ ] Missing tests are listed with suggested tests.
- [ ] CI skipped/failed checks are reported.
- [ ] Rollback safety is assessed.

## Anti-patterns

- Approving because tests pass without checking what tests cover.
- Reviewing generated code less carefully than human code.
- Ignoring configuration and environment changes.
- Treating database migrations as reversible by default.
