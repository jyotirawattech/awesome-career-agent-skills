---
name: supabase-rls-policy-gate
description: Defensive review of Supabase and Postgres Row Level Security for a project you maintain. Checks that RLS is enabled, that each table has policies for the operations it needs, that policies bind rows to the authenticated user, and that privileged keys and views do not bypass protection, then produces a policy matrix and a CI gate checklist.
category: engineering
tags: [supabase, postgres, rls, security-review, ci-gate]
version: 1.0.0
author: jyotirawattech
license: MIT
---

# Supabase RLS Policy Gate

Row Level Security (RLS) mistakes are easy to ship: a table without RLS, a policy that allows every authenticated user to read every row, or a view that bypasses policies. This skill is a defensive checklist for reviewing the database policies of a project you own or maintain, and for turning that review into a CI gate that fails when protection is missing.

Scope: review and hardening only. It does not produce attack steps. Test cases are written as expected allow/deny outcomes for accounts you control in a test environment.

## When to use

- A CI job named like "Supabase policy gate" fails and you need to find which table or policy violates the rules.
- Before shipping a new table, view, function, or storage bucket.
- Periodic audit of access policies.

## Inputs

| Field | Type | Required | Notes |
|---|---|---|---|
| `schema_sql` | string | yes | Migrations or schema dump: tables, RLS enable statements, policies, views, functions, grants. |
| `table_intent` | list | no | For each table: who should read/write which rows, e.g. `{table, owner_column, public_read, roles}`. |
| `ci_log` | string | no | Output of the failing policy gate, if any. |
| `storage_config` | string | no | Storage bucket policies, if used. |
| `client_usage` | string | no | Where the anon key, authenticated client, and service role key are used. |

## Review rules

| ID | Rule | Why |
|---|---|---|
| RLS-1 | Every table in an exposed schema (e.g. `public`) has RLS enabled. | Without RLS, grants decide access and rows are not restricted. |
| RLS-2 | Tables with RLS enabled have policies for each operation the app needs; otherwise access is denied by default. | Missing policies can break features; overly broad ones expose data. |
| RLS-3 | Per-user tables restrict rows using the authenticated user, e.g. `auth.uid() = user_id`, in `USING` and, for writes, `WITH CHECK`. | Prevents reading or writing other users' rows. |
| RLS-4 | `WITH CHECK` is present for INSERT and UPDATE where ownership must be enforced. | Without it, a user may write rows owned by someone else. |
| RLS-5 | Policies do not use `USING (true)` for sensitive tables unless public read is intended and documented. | Broad conditions expose all rows. |
| RLS-6 | Policies specify roles (`TO authenticated`, `TO anon`) intentionally. | Avoids granting anon unintended access. |
| RLS-7 | Views exposed through the API use `security_invoker = true` (Postgres 15+) or are otherwise protected. | Default views can run with owner rights and bypass RLS. |
| RLS-8 | `SECURITY DEFINER` functions set a safe `search_path` and check authorization explicitly. | Definer functions run with elevated rights. |
| RLS-9 | The service role key is used only on trusted servers, never in client bundles. | Service role bypasses RLS. |
| RLS-10 | Storage buckets have policies matching intended access. | Storage uses its own policy table. |
| RLS-11 | Columns used in policies are indexed where tables are large. | Performance, not security, but common regression. |

## Workflow

1. **Inventory objects.** List tables, views, functions, and buckets in exposed schemas.
2. **Check RLS enabled** per table (RLS-1). Record evidence line.
3. **Build the policy matrix.** Rows: tables. Columns: SELECT, INSERT, UPDATE, DELETE. Cells: policy name, roles, `USING`, `WITH CHECK`, or `none`.
4. **Compare with intent.** For each cell, compare against `table_intent`. Mark `ok`, `too_broad`, `too_strict`, `missing`, or `unknown_intent`.
5. **Check views, functions, storage, and keys** (RLS-7 to RLS-10).
6. **If a CI log is provided**, map each failure line to a rule ID and object.
7. **Propose fixes** as migration SQL for the maintainer to review, with a comment explaining the rule. Keep fixes minimal.
8. **Define defensive tests** as expected outcomes in a test environment with test users A and B:
   - User A can read A's rows.
   - User A cannot read B's rows.
   - Anonymous cannot read private tables.
   - User A cannot insert a row with B's `user_id`.
9. **CI gate recommendation.** A script that queries catalog tables (`pg_tables.rowsecurity`, `pg_policies`, view options) and fails on RLS-1, RLS-5 for sensitive tables, and RLS-7 violations.

## Outputs

```json
{
  "objects": [{"name": "", "kind": "table | view | function | bucket", "schema": "public"}],
  "rls_enabled": [{"table": "", "enabled": true, "evidence": ""}],
  "policy_matrix": [
    {"table": "", "select": {"policy": "", "roles": [], "using": "", "status": "ok"}, "insert": {}, "update": {}, "delete": {}}
  ],
  "findings": [{"rule": "RLS-4", "object": "", "severity": "blocking | high | medium | low", "evidence": "", "fix_summary": ""}],
  "ci_log_mapping": [{"log_line": "", "rule": "", "object": ""}],
  "proposed_migration_sql": "string",
  "defensive_tests": [{"actor": "user A", "action": "select B rows", "expected": "denied or empty"}],
  "gate_checks": ["..."]
}
```

## Failure modes

| Failure | Symptom | Correction |
|---|---|---|
| Assuming RLS by default | New tables treated as protected | Check explicit enable statement. |
| Ignoring WITH CHECK | Only USING reviewed | Review write checks separately. |
| Views overlooked | Tables secure, view exposes data | Check view security options. |
| Service role in client | Key shipped to browser | Flag as blocking; move to server. |
| Fix without intent | Tightens policy and breaks public pages | Use `table_intent`; mark unknown intent. |
| Gate passes on skipped check | CI skipped treated as success | Treat skipped as not verified. |

## Verification checklist

- [ ] Every exposed table is listed with RLS status and evidence.
- [ ] Policy matrix covers all four operations.
- [ ] USING and WITH CHECK are both reviewed for writes.
- [ ] Views, SECURITY DEFINER functions, storage, and service role usage are checked.
- [ ] Findings map to rule IDs.
- [ ] Proposed SQL is minimal and commented.
- [ ] Defensive tests state expected allow/deny outcomes for test accounts.
- [ ] CI failures are mapped if a log was provided.

## Anti-patterns

- Disabling RLS to "fix" failing queries.
- Using the service role key in frontend code.
- Copying policies between tables without checking owner columns.
- Granting broad access temporarily and forgetting to revert.
