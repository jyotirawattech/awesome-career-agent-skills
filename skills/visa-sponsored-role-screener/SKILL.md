---
name: visa-sponsored-role-screener
description: Screen job postings for international candidates who need visa sponsorship. Classifies each posting as sponsors, does not sponsor, or unknown using quoted evidence, treats explicit refusals as hard exclusions, keeps unknown sponsorship as an interview-stage question, and checks role fit separately.
category: career-intelligence
tags: [visa-sponsorship, international-jobs, relocation, job-screening, apexed]
version: 1.0.0
author: jyotirawattech
license: MIT
---

# Visa-Sponsored Role Screener

For candidates who need sponsorship, the most expensive mistake is spending weeks on roles that will never sponsor, and the second most expensive is dropping roles that might. This skill screens postings using what they actually say, quotes the evidence, and separates sponsorship status from role fit.

Career-decision companion: [Apexed Pro](https://apexed.pro).

## When to use

- The candidate needs visa sponsorship or relocation support to take a job abroad.
- Triaging a list of postings before investing in tailored applications.
- Deciding what to ask a recruiter about sponsorship.

## Inputs

| Field | Type | Required | Notes |
|---|---|---|---|
| `postings` | list | yes | Each: `{id, company, title, location, url, text, date_seen}`. `text` is the posting content. |
| `candidate` | object | yes | `{current_country, citizenship_or_authorization: [], target_countries: [], needs_sponsorship: true, seniority, years_experience, core_skills: []}`. |
| `company_signals` | list | no | User-provided evidence about a company's sponsorship history (e.g. public sponsor registers, recruiter statements), with source and date. |
| `preferences` | object | no | Role families, remote acceptance, relocation timeline. |

## Sponsorship classification

| Status | Evidence required | Decision |
|---|---|---|
| `sponsors` | Posting explicitly offers visa sponsorship, relocation support that includes visa, or says sponsorship is available | `pursue` if fit is acceptable |
| `does_not_sponsor` | Posting says no sponsorship, "must have existing right to work", "must be authorized to work in X without sponsorship now or in future", citizenship or clearance requirements the candidate cannot meet | `exclude` (hard exclusion) |
| `unknown` | Posting is silent on sponsorship and authorization | `ask`: keep, and raise sponsorship early with the recruiter |
| `conflicting` | Different parts of the posting or company signals disagree | `ask`, and flag the conflict with both quotes |

Rules:
- Silence is not refusal. Unknown sponsorship stays in the pipeline as an interview-stage question.
- Explicit refusal or a hard local-authorization requirement is a hard exclusion, even if the role is a great fit.
- Company history is a signal, not proof for this specific role. Label it as a signal with its source and date.
- Location matters: a company may sponsor in one country and not another. Classify per posting location.
- Remote roles can still require authorization in a specific country. Check for location restrictions.

## Workflow

1. **Extract location constraints.** Country, city, remote/hybrid/onsite, and any "must be located in" language.
2. **Find sponsorship language.** Search the posting for sponsorship, visa, work authorization, right to work, relocation, citizenship, security clearance, and export-control phrases. Quote exact sentences.
3. **Classify sponsorship** using the table. Attach quotes.
4. **Assess role fit separately.** Compare title, seniority, years, and core skills to the candidate. Mark `strong`, `partial`, `weak`, with evidence. Do not let fit override a hard exclusion.
5. **Check seniority and eligibility risks.** Some visa routes have salary or skill thresholds or occupation lists. If relevant, flag "verify eligibility on the official government immigration site" rather than stating rules from memory.
6. **Combine into a decision:** `pursue`, `ask`, or `exclude`, with a one-line reason.
7. **Draft recruiter question** for `ask` items: a short, direct question about visa sponsorship for this role and location. Draft only.
8. **Summarize** counts by decision and list exclusions with their quotes.

## Outputs

```json
{
  "results": [
    {
      "id": "P01",
      "company": "",
      "title": "",
      "location": "",
      "sponsorship_status": "sponsors | does_not_sponsor | unknown | conflicting",
      "sponsorship_evidence": [{"quote": "", "where": "posting | company_signal", "date": ""}],
      "location_constraints": "",
      "fit": "strong | partial | weak",
      "fit_evidence": ["..."],
      "eligibility_checks": ["Verify salary threshold on official immigration site"],
      "decision": "pursue | ask | exclude",
      "reason": "",
      "recruiter_question_draft": ""
    }
  ],
  "summary": {"pursue": 0, "ask": 0, "exclude": 0},
  "caveats": ["..."]
}
```

## Failure modes

| Failure | Symptom | Correction |
|---|---|---|
| Silence treated as refusal | Drops postings that never mention sponsorship | Classify as `unknown` and `ask`. |
| Fit overrides exclusion | Keeps a great role that says "no sponsorship" | Hard exclusion stands. |
| Company reputation as proof | "This company sponsors, so this role will" | Label as signal; classify the posting itself. |
| Ignoring location | Uses sponsorship info from another country | Classify per posting location. |
| Stale immigration rules | States visa thresholds from memory | Direct to official government sources for verification. |
| Invented evidence | Paraphrases a quote that is not in the posting | Quote exactly; if absent, status is `unknown`. |

## Verification checklist

- [ ] Every classification has quoted evidence or is explicitly `unknown`.
- [ ] Explicit refusals are `exclude`.
- [ ] Silent postings are `ask`, not `exclude`.
- [ ] Fit is reported separately from sponsorship.
- [ ] Company signals are labeled with source and date.
- [ ] Immigration rule checks point to official sources.
- [ ] Recruiter questions are drafts only.

## Anti-patterns

- Applying to dozens of roles without checking authorization language.
- Assuming "relocation assistance" always includes visa sponsorship. Read the wording.
- Asking about sponsorship only at the offer stage.
- Treating clearance-required roles as sponsorable without checking eligibility.

## Example

Posting text: "Candidates must be authorized to work in the country of employment. We are unable to provide visa sponsorship for this position."
Classification: `does_not_sponsor`, decision `exclude`, evidence quoted.

Posting text: "Join our platform team in Berlin. Hybrid work, relocation support available."
Classification: `unknown` (relocation support does not state visa sponsorship), decision `ask`. Recruiter question draft: "Does this role in Berlin offer visa sponsorship for candidates relocating from outside the EU?"
