---
name: referral-outreach-humanizer
description: Draft short, specific referral and networking messages that sound like a real person. Uses only true details about the sender, makes one clear low-effort ask, gives the recipient an easy way to decline, and produces drafts only, never sends.
category: career-intelligence
tags: [referral, outreach, networking, messaging, apexed]
version: 1.0.0
author: jyotirawattech
license: MIT
---

# Referral Outreach Humanizer

Referral requests often fail because they are generic, long, flattering in a hollow way, or ask for too much. This skill drafts messages that are short, specific, and easy to respond to, using only facts the sender provides. It drafts; the sender decides whether and how to send.

Career-decision companion: [Apexed Pro](https://apexed.pro).

## When to use

- Asking a former colleague, alumnus, or acquaintance for a referral.
- Reaching out to someone at a target company for information about a role.
- Following up politely after no response.

## Inputs

| Field | Type | Required | Notes |
|---|---|---|---|
| `sender_background` | string | yes | True summary of the sender's experience. |
| `recipient` | object | yes | `{name, role, company, relationship}`. Relationship: `former_colleague`, `alumni`, `met_once`, `online_acquaintance`, `stranger`. |
| `target_role` | object | no | `{title, job_link, job_id}`. |
| `shared_context` | string | no | Real shared history or specific reason for contacting this person. |
| `channel` | enum | no | `linkedin_connection_note`, `linkedin_message`, `email`, `x_dm`. Default `linkedin_message`. |
| `ask_type` | enum | no | `referral`, `info_chat`, `resume_feedback`, `hiring_manager_intro`. Default depends on relationship. |
| `follow_up` | boolean | no | True if drafting a follow-up. |

## Workflow

1. **Check relationship and ask fit.** Strangers and online acquaintances usually get an `info_chat` or a specific question first, not a direct referral ask. Former colleagues can be asked for a referral directly if the sender's work is known to them.
2. **Pick true specifics.** Choose 1-2 concrete details from `sender_background` and `shared_context` that explain relevance. No invented shared history.
3. **Draft structure:**
   - Opener: who the sender is and the real connection (1 sentence).
   - Context: why this role or company, specifically (1 sentence).
   - Relevance: one concrete, true qualification (1 sentence).
   - Ask: one clear, low-effort request (1 sentence).
   - Easy out: a line that makes declining comfortable (1 sentence).
4. **Fit channel limits.** Connection notes are short (LinkedIn limits connection notes to a few hundred characters; check the current limit). Emails can be slightly longer with a subject line.
5. **Tone pass.** Remove: excessive flattery, "I hope this finds you well", "pick your brain", guilt, urgency, and exaggerated claims. Keep it warm and direct.
6. **Follow-up draft** if requested: one follow-up after about 7-10 days, adding something useful or simply restating the ask briefly. No more than one follow-up unless the sender decides otherwise.
7. **Provide variants.** Two drafts: direct and warmer. Include a short checklist for the sender.

## Outputs

```json
{
  "relationship": "",
  "recommended_ask": "referral | info_chat | resume_feedback | hiring_manager_intro",
  "drafts": [
    {"variant": "direct", "subject": "email only", "message": "", "character_count": 0},
    {"variant": "warm", "subject": "", "message": "", "character_count": 0}
  ],
  "follow_up_draft": "",
  "facts_used": ["..."],
  "removed_phrases": [{"text": "", "reason": ""}],
  "sender_checklist": ["Verify the job link", "Attach resume only if asked or appropriate", "Send yourself; this is a draft"]
}
```

## Failure modes

| Failure | Symptom | Correction |
|---|---|---|
| Invented connection | "We met at the conference" when not provided | Use only `shared_context`. |
| Overclaiming | Inflates sender's experience | Use `sender_background` wording. |
| Big ask too early | Asks a stranger for a referral immediately | Recommend a smaller first ask. |
| Too long | Multi-paragraph message | Keep to about 5 sentences. |
| Pressure | "I'd really owe you" or urgency | Add easy out; remove pressure. |
| Sending | Sends the message | Draft only. |
| Mass template | Same message for every recipient | Require recipient-specific detail. |

## Verification checklist

- [ ] Every personal detail is from the inputs.
- [ ] Exactly one ask.
- [ ] Includes an easy way to decline.
- [ ] Length fits the channel.
- [ ] No flattery, guilt, or urgency phrases remain.
- [ ] Ask fits the relationship.
- [ ] Clearly marked as a draft.

## Anti-patterns

- Opening with "I know you're busy, but..." followed by a long pitch.
- Asking "Can you refer me anywhere?"
- Sending the resume unrequested to strangers.
- Following up multiple times in a few days.

## Example (former colleague, LinkedIn message)

> "Hi Priya, hope you're doing well. I saw the platform engineer opening on your team (job ID 1234). I worked with you on the device update pipeline, where I owned the rollback logic. Would you be comfortable referring me for this role? If it's not a fit or you'd rather not, no problem at all."
