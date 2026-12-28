---
name: ats-gap-diagnoser
description: Diagnose why a resume may be filtered or misread by applicant tracking systems and recruiters. Checks parseability, section structure, dates, and requirement coverage against a job description, separates real gaps from wording gaps, and avoids fake ATS scores.
category: career-intelligence
tags: [ats, resume, parsing, keyword-coverage, apexed]
version: 1.0.0
author: jyotirawattech
license: MIT
---

# ATS Gap Diagnoser

Applicant tracking systems (ATS) differ by vendor and configuration, and many rejections come from humans, not software. This skill checks the things that commonly cause problems: resumes that parse badly, missing standard sections, unclear dates, and requirements that the resume supports but does not state in recognizable words. It reports findings with evidence and does not produce a made-up "ATS score".

Career-decision companion: [Apexed Pro](https://apexed.pro).

## When to use

- The candidate applies often and hears nothing back, and wants to check resume readability and coverage.
- Before submitting through an online portal.
- After converting a resume between formats (PDF, DOCX, designed templates).

## Inputs

| Field | Type | Required | Notes |
|---|---|---|---|
| `resume_text` | string | yes | Plain text extracted from the resume. If extracted from PDF, note the extraction method. |
| `resume_file_info` | object | no | `{format, pages, has_columns, has_tables, has_text_boxes, has_images_of_text, header_footer_content}`. |
| `job_description` | string | yes | Posting text. |
| `application_questions` | list | no | Knockout questions if known (work authorization, location, years of experience). |

## Workflow

1. **Parseability check.** Look for signs of extraction problems:
   - Scrambled reading order (columns merged).
   - Contact details missing from extracted text (often placed in headers).
   - Words broken by spacing or ligatures.
   - Section headings missing or unusual.
   - Tables that flatten into unreadable lines.
   Mark each as `issue`, `ok`, or `unknown` if file info is missing.
2. **Structure check.** Standard sections present and clearly named: experience, education, skills, projects if relevant. Dates consistent in format and attached to the right roles. Job titles and employers identifiable.
3. **Requirement extraction.** From the JD, list must-have and nice-to-have requirements, plus exact tool, skill, and certification names.
4. **Coverage classification** for each requirement:
   - `stated`: resume uses the same or a clearly equivalent term.
   - `implied`: resume describes the work but not the term. This is a wording gap, fixable by truthful rewording.
   - `missing`: no evidence. This is a real gap.
   - `unclear`: cannot tell from the resume.
5. **Knockout risks.** If application questions are known, flag answers that could auto-reject (for example, work authorization mismatch). Do not advise misrepresenting answers.
6. **Prioritize fixes.** Order by impact: parse failures first, then missing must-have wording that is actually supported, then structure, then nice-to-haves.
7. **Report.** Findings table, coverage table, prioritized fixes, and real gaps the candidate should address honestly elsewhere.

## Outputs

```json
{
  "parseability": [{"check": "contact info in body", "status": "issue | ok | unknown", "evidence": ""}],
  "structure": [{"check": "consistent dates", "status": "issue | ok", "evidence": ""}],
  "coverage": [
    {"requirement": "", "type": "must_have | nice_to_have", "status": "stated | implied | missing | unclear", "resume_evidence": "", "suggested_wording": ""}
  ],
  "knockout_risks": [{"question": "", "risk": "", "note": ""}],
  "fixes_prioritized": [{"fix": "", "why": "", "truthfulness_note": ""}],
  "real_gaps": ["..."],
  "limitations": ["ATS behavior varies by vendor; this is a diagnostic, not a score."]
}
```

## Failure modes

| Failure | Symptom | Correction |
|---|---|---|
| Fake ATS score | "Your ATS score is 62%" | Do not invent scores; report findings and coverage counts. |
| Keyword advice that lies | Suggest adding tools the candidate never used | Suggested wording only for `implied` items with evidence. |
| Blaming ATS for everything | Assumes silence means ATS rejection | List ATS-related findings as possible factors, not proven causes. |
| Ignoring extraction quality | Diagnoses from badly extracted text without saying so | Note extraction method and mark uncertain checks `unknown`. |
| Hidden text tricks | Suggests white text or hidden keywords | Never suggest; it is deceptive and often detected. |
| Knockout coaching to mislead | Suggests answering authorization questions falsely | Flag the risk; advise truthful answers. |

## Verification checklist

- [ ] No numeric ATS score is given.
- [ ] Parseability checks cite evidence or are marked `unknown`.
- [ ] Each requirement is classified with resume evidence.
- [ ] `implied` vs `missing` are separated.
- [ ] Suggested wording is truthful and tied to evidence.
- [ ] Fixes are prioritized.
- [ ] Limitations about vendor differences are stated.

## Anti-patterns

- Stuffing a skills section with every JD keyword.
- Using graphics-heavy templates that export text as images.
- Putting essential contact details only in the page header.
- Treating nice-to-have gaps as blockers.

## Example coverage rows

| Requirement | Type | Status | Resume evidence | Suggested wording |
|---|---|---|---|---|
| Python | must_have | stated | "Python test automation" | none needed |
| Observability | must_have | implied | "Added dashboards and alerts for service latency" | "Set up observability dashboards and alerts for service latency" |
| Go | nice_to_have | missing | none | none; real gap |
