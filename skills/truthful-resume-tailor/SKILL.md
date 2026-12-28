---
name: truthful-resume-tailor
description: Tailor a resume to a job description by reordering, rewording, and emphasizing evidence that already exists in the candidate's resume. Produces a requirement-to-evidence map, never adds skills, titles, or metrics the candidate did not provide, and lists real gaps separately.
category: career-intelligence
tags: [resume, tailoring, job-description, truthfulness, apexed]
version: 1.0.0
author: jyotirawattech
license: MIT
---

# Truthful Resume Tailor

Tailoring a resume should change emphasis, not facts. This skill maps each job requirement to evidence in the candidate's existing resume, rewrites bullets to surface that evidence in the employer's language, and keeps a separate list of gaps. It refuses to invent experience.

Career-decision companion: [Apexed Pro](https://apexed.pro).

## When to use

- The candidate has a resume and a job description and wants a tailored version.
- The candidate wants to know which requirements their resume already supports.
- Before applying, to check that a tailored resume still matches what the candidate can defend in an interview.

## Inputs

| Field | Type | Required | Notes |
|---|---|---|---|
| `resume` | string | yes | Current resume text. This is the source of truth. |
| `job_description` | string | yes | Full posting text. |
| `extra_facts` | list | no | Additional true details the candidate supplies (projects, metrics, scope). Treated as source evidence. |
| `target_title` | string | no | Role title being applied for. |
| `constraints` | object | no | `{max_pages, format, region_conventions}`. |
| `keep_sections` | list | no | Sections that must not be removed. |

## Workflow

1. **Parse the job description.** Extract requirements and label each `must_have`, `nice_to_have`, or `responsibility`. Keep the posting's wording.
2. **Parse the resume into evidence units.** Each role, project, bullet, skill, education item becomes an evidence unit with an ID.
3. **Map requirements to evidence.** For each requirement, assign:
   - `direct`: resume states it explicitly.
   - `adjacent`: resume shows closely related work (e.g. requirement "Kubernetes", resume shows "container orchestration with Docker Swarm"). Adjacent matches must be worded honestly.
   - `none`: no evidence.
   Record evidence IDs for every match.
4. **Rewrite bullets** only by:
   - Reordering bullets so the most relevant appear first.
   - Replacing wording with the posting's terminology **only when the meaning is the same**.
   - Making the candidate's action and outcome clearer using existing facts.
   - Trimming irrelevant detail to fit length constraints.
5. **Summary / headline.** Draft a 2-3 line summary using only mapped evidence. Do not adopt the target title as the candidate's title unless they held it.
6. **Gap list.** For `none` and weak `adjacent` matches, list the gap and honest options: address in a cover letter, prepare to discuss learning plan, or skip the role. Do not suggest adding the skill to the resume.
7. **Defensibility check.** For each changed bullet, write the interview question it invites and confirm the candidate's evidence answers it.
8. **Diff.** Show original vs tailored bullets side by side with the evidence IDs used.

## Outputs

```json
{
  "requirements": [
    {"id": "R1", "text": "", "type": "must_have", "match": "direct | adjacent | none", "evidence_ids": ["E3"], "note": ""}
  ],
  "evidence_units": [{"id": "E3", "source_text": ""}],
  "tailored_resume_markdown": "string",
  "changes": [{"evidence_id": "E3", "before": "", "after": "", "reason": "", "interview_question": ""}],
  "gaps": [{"requirement_id": "R5", "gap": "", "honest_options": []}],
  "coverage": {"must_have_direct": 0, "must_have_total": 0},
  "warnings": ["..."]
}
```

## Failure modes

| Failure | Symptom | Correction |
|---|---|---|
| Keyword stuffing | Adds JD skills not in resume | Only use terms supported by evidence; list others as gaps. |
| Metric invention | Adds percentages or scale | Use only numbers in the resume or `extra_facts`. |
| Title upgrade | Changes "Engineer" to "Lead" or "Manager" | Keep actual titles; describe scope factually. |
| Adjacent presented as direct | "Docker Swarm" rewritten as "Kubernetes" | Say what was actually used; mention transferable concepts separately. |
| Date or tenure changes | Adjusts dates to hide gaps | Never change dates. |
| Confidential leakage | Adds internal project names or customer data from extra facts | Generalize and warn. |

## Verification checklist

- [ ] Every tailored bullet maps to at least one evidence ID.
- [ ] No skill, tool, title, metric, employer, or date appears that is absent from the sources.
- [ ] Adjacent matches are worded to reflect what was actually done.
- [ ] Gaps are listed separately and not hidden in the resume.
- [ ] Coverage counts are computed from the mapping.
- [ ] Each change has a defensibility question.
- [ ] Length constraints are respected.

## Anti-patterns

- Producing a resume that matches the JD perfectly but the candidate cannot defend.
- Copying JD sentences verbatim into bullets.
- Removing all non-matching experience, leaving unexplained gaps.
- Using one generic tailored resume for very different roles.

## Example

Requirement: "Experience with CI/CD pipelines and release automation."
Resume evidence E4: "Built Jenkins jobs to run unit tests and package firmware images for each commit."
Tailored bullet: "Built CI/CD pipelines in Jenkins that ran unit tests and packaged firmware images on every commit."
Why allowed: same work, posting's terminology, no new claims.
