---
name: multi-platform-launch-hooks
description: Write launch posts for a real product that fit each platform instead of cross-posting one text. Builds different hooks and formats for GitHub, LinkedIn, X, Reddit, and newsletters from verified product facts, respects community rules, and produces drafts only.
category: builder-growth
tags: [launch, distribution, linkedin, x, reddit, github, copywriting]
version: 1.0.0
author: jyotirawattech
license: MIT
---

# Multi-Platform Launch Hooks

The same launch text pasted everywhere usually underperforms: LinkedIn readers want context and lessons, X readers want a sharp first line, Reddit communities punish promotion, and GitHub visitors want to know what the repo does in seconds. This skill writes platform-specific drafts from verified facts about the product, and keeps claims honest.

## When to use

- Launching an open-source repo, product, or feature.
- Rewriting a launch post that reads like generic marketing.
- Planning a sequence of posts across platforms over several days.

## Inputs

| Field | Type | Required | Notes |
|---|---|---|---|
| `product` | object | yes | `{name, url, one_liner, what_it_does, who_it_is_for}`. |
| `verified_facts` | list | yes | Facts that can be stated publicly: features, counts from the repo, dates, license. Each with source. |
| `builder_story` | string | no | Why it was built, true details only. |
| `platforms` | list | no | Default: `github_readme`, `linkedin`, `x`, `reddit`, `newsletter`. |
| `reddit_targets` | list | no | Subreddits with their self-promotion rules as read by the user. |
| `assets` | list | no | Screenshots, demo GIF, catalog link. |
| `forbidden_mentions` | list | no | Names or details that must not appear publicly. |

## Platform rules

| Platform | Reader intent | Hook style | Format notes |
|---|---|---|---|
| GitHub README | Evaluate quickly | What it is, who it is for, how to install in the first screen | Badges only if real; install command; examples |
| LinkedIn | Professional context | A lesson, problem, or decision behind the build | 1-3 short paragraphs, line breaks, one link, no engagement bait |
| X | Scroll-stopping | Specific claim or surprising detail in the first line | Short; thread only if each post adds value; image or GIF helps |
| Reddit | Community value | Useful content first; the product is secondary | Follow each subreddit's rules; disclose authorship; avoid link drops |
| Newsletter | Subscribers who opted in | What changed and why it matters to them | Short intro, what's inside, how to use it |

## Workflow

1. **Verify facts.** Build a fact list from `verified_facts`. Anything not listed (user counts, stars, testimonials, rankings) cannot be claimed. Remove items in `forbidden_mentions`.
2. **Find the core angle.** Choose one primary angle: the problem solved, a specific workflow, a lesson learned, or a concrete artifact (e.g. a checklist inside the repo).
3. **Write platform drafts** following the platform rules. Each draft must differ in hook and structure, not just length.
4. **Reddit check.** For each target subreddit, check the provided rules. If self-promotion is restricted or AI-generated content is banned, recommend not posting or contributing a genuinely useful text post without a link, and say why.
5. **Truth and tone pass.** Remove hype words ("revolutionary", "game-changing"), fake urgency, invented social proof, and engagement bait ("Comment YES").
6. **Human voice pass.** Read aloud. Vary sentence length. Keep the builder's own phrasing where provided.
7. **Sequence plan.** Suggest an order and spacing (for example, README first, then X and LinkedIn, then community posts where allowed). Drafts only; the user decides what to publish.

## Outputs

```json
{
  "fact_list": [{"fact": "", "source": ""}],
  "core_angle": "",
  "drafts": [
    {"platform": "x", "hook": "", "body": "", "character_count": 0, "assets": []}
  ],
  "reddit_checks": [{"subreddit": "", "rule_summary": "", "recommendation": "post | text_only | do_not_post", "reason": ""}],
  "removed_claims": [{"text": "", "reason": "not in verified facts"}],
  "sequence": [{"day": 1, "platform": "github_readme", "note": ""}],
  "status": "drafts_only"
}
```

## Failure modes

| Failure | Symptom | Correction |
|---|---|---|
| Cross-posting | Same text on every platform | Rewrite hook and structure per platform. |
| Invented traction | "Loved by thousands" without data | Remove; list in `removed_claims`. |
| Ignoring subreddit rules | Promotional post in a no-promo community | Follow rules or do not post. |
| Forbidden mention | Includes a name the user excluded | Remove and re-check all drafts. |
| Engagement bait | "Like if you agree" | Replace with useful content. |
| Publishing | Posts automatically | Drafts only. |

## Verification checklist

- [ ] Every factual claim is in the verified fact list.
- [ ] Forbidden mentions are absent from all drafts.
- [ ] Each platform draft has a distinct hook.
- [ ] Reddit recommendations reflect subreddit rules.
- [ ] No hype, fake urgency, or engagement bait.
- [ ] Drafts are marked drafts only.

## Anti-patterns

- Leading with "Excited to announce".
- Listing every feature instead of one clear value.
- Posting links without context in communities.
- Using identical hashtags everywhere.

## Example hooks for an open-source skills repo

- GitHub: "20 agent skills for interview prep, career decisions, and coding-agent specs. Each skill has inputs, outputs, failure modes, and a verification checklist."
- X: "Most coding-agent specs fail because 'done' is never defined. I wrote a spec template that lists forbidden shortcuts and requires a completion report."
- LinkedIn: "When I hand tasks to coding agents, the weak point is rarely the code. It is the spec. Here is the checklist I now use before delegating a task."
