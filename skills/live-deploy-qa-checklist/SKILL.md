---
name: live-deploy-qa-checklist
description: Verify a live deployment with evidence. Confirms the deployed revision, checks public and signed-in routes, status codes, redirects, API health, assets, caching, migrations, and error logs, separates "not checked" from "passed", and decides go, watch, or roll back.
category: engineering
tags: [deployment, qa, smoke-test, release, rollback]
version: 1.0.0
author: jyotirawattech
license: MIT
---

# Live Deploy QA Checklist

A deploy that returns HTTP 200 on the homepage can still be broken: the wrong revision may be live, signed-in pages may fail, an API may 404, or a migration may not have run. This skill produces an evidence-based post-deploy check and a clear release decision.

## When to use

- Right after deploying to production or a preview environment.
- When a release merged several PRs and signed-in flows were not tested.
- Before announcing a launch.

## Inputs

| Field | Type | Required | Notes |
|---|---|---|---|
| `base_url` | string | yes | Live site URL. |
| `expected_revision` | string | no | Commit SHA or version expected to be live. |
| `changed_areas` | list | no | Features or routes affected by the release. |
| `routes` | list | no | Routes to check, with expected status and auth requirement. |
| `api_endpoints` | list | no | API endpoints to check, with expected status. |
| `test_account` | string | no | Reference to a test account for signed-in checks. Never paste passwords into reports. |
| `previous_revision` | string | no | For rollback planning. |
| `migrations` | list | no | Migrations expected to be applied. |

## Workflow

1. **Confirm the revision.** Find the deployed commit via a version endpoint, response header, build metadata, or hosting dashboard. Compare with `expected_revision`. If it cannot be confirmed, mark `unknown`; do not assume.
2. **Public routes.** For each public route record status code, redirect chain, final URL, and response time. Check that 404 pages return 404, not 200.
3. **Changed areas.** Prioritize routes and flows touched by the release.
4. **API health.** Check health endpoints and key APIs for status, content type, and expected shape. Record 404s on endpoints that should exist.
5. **Assets.** Check CSS, JS, images, and fonts load; look for mixed content and broken links on key pages.
6. **Signed-in flows.** If a test account is available, check login, the main authenticated pages, and one write action in a safe test context. If not available, mark these `not_checked` and state why.
7. **Forms and payments (if changed).** Use test mode only. Do not create real charges.
8. **Migrations.** Confirm expected migrations are applied, using migration status output or schema checks.
9. **Errors and logs.** Check browser console errors on key pages and server error logs for new error patterns since deploy.
10. **Caching.** Check that cached pages or CDN responses reflect the new revision where expected.
11. **Mobile and basic accessibility spot check** on changed pages: layout at narrow width, keyboard focus visible.
12. **Decide.**

| Decision | Condition |
|---|---|
| `go` | Revision confirmed; all critical checks passed; no new errors |
| `watch` | Non-critical issues, or important checks `not_checked` |
| `rollback` | Critical flow broken, data risk, or revision mismatch with broken behavior |

## Outputs

```json
{
  "base_url": "",
  "revision": {"expected": "", "observed": "", "status": "match | mismatch | unknown", "evidence": ""},
  "checks": [
    {"area": "public_route", "target": "/", "expected": "200", "observed": "200", "result": "pass | fail | not_checked", "evidence": ""}
  ],
  "signed_in": {"status": "pass | fail | not_checked", "reason": ""},
  "migrations": [{"name": "", "status": "applied | missing | unknown"}],
  "new_errors": ["..."],
  "not_checked": [{"check": "", "reason": ""}],
  "decision": "go | watch | rollback",
  "rollback_plan": ""
}
```

## Failure modes

| Failure | Symptom | Correction |
|---|---|---|
| Homepage-only QA | Only "/" checked | Check changed areas, APIs, and signed-in flows. |
| Assumed revision | Says new version is live without evidence | Confirm revision or mark unknown. |
| Skipped equals passed | Signed-in QA skipped but reported as fine | Mark `not_checked` with reason. |
| Soft 404 ignored | Missing page returns 200 | Check status and content. |
| Real payments in QA | Creates live charges | Use test mode only. |
| Credentials in report | Pastes passwords or tokens | Never include secrets. |
| No rollback plan | Failure found, no next step | Include previous revision and rollback steps. |

## Verification checklist

- [ ] Deployed revision is confirmed or marked unknown.
- [ ] Changed areas are prioritized.
- [ ] Public routes, redirects, and 404 behavior are checked.
- [ ] API endpoints are checked.
- [ ] Signed-in flows are checked or explicitly `not_checked`.
- [ ] Migrations are verified if any.
- [ ] New errors are reviewed.
- [ ] Every check has evidence.
- [ ] Decision follows the decision table.
- [ ] No secrets appear in the report.

## Anti-patterns

- Declaring a release healthy from CI status alone.
- Testing only in the browser cache of the developer who deployed.
- Ignoring redirects that send users to login unexpectedly.
- Rolling forward fixes without assessing rollback.
