---
name: anti-slop-product-ui-audit
description: Audit a product UI for generic AI-generated patterns and real usability problems. Checks visual hierarchy, copy specificity, states, accessibility, responsiveness, and trust signals, ties each finding to evidence on the screen, and proposes concrete fixes ranked by user impact.
category: builder-growth
tags: [ui-audit, ux, design-quality, accessibility, anti-slop]
version: 1.0.0
author: jyotirawattech
license: MIT
---

# Anti-Slop Product UI Audit

Many AI-built interfaces look polished at a glance but share the same tells: gradient hero sections, vague headlines, three identical feature cards, placeholder logos, and missing empty or error states. Users notice when a product feels generic or unfinished. This skill audits a UI for both generic patterns and real usability issues, with evidence and fixes.

## When to use

- Before launching or sharing a product page, dashboard, or app screen.
- When a UI "looks AI-generated" and you want specific reasons and fixes.
- Reviewing UI produced by coding agents.

## Inputs

| Field | Type | Required | Notes |
|---|---|---|---|
| `screens` | list | yes | Screenshots or descriptions of screens, with names and URLs. |
| `product_purpose` | string | yes | What the product does and for whom. |
| `primary_action` | string | no | The main action a user should take on each screen. |
| `html_css` | string | no | Markup and styles if available. |
| `brand` | object | no | Colors, fonts, tone if defined. |
| `viewports` | list | no | Widths checked, e.g. 375, 768, 1440. |

## Audit checklist

### Generic-pattern tells
- Headline could apply to any product ("Supercharge your workflow").
- Purple-blue gradients, glassmorphism, or glowing blobs used without purpose.
- Three or four identical icon cards as the only explanation of the product.
- Stock illustrations or fake logos, fake testimonials, fake metrics.
- Emoji used as icons inconsistently.
- Every section has the same layout and spacing rhythm.

### Clarity and hierarchy
- The first screen says what the product is, who it is for, and what to do next.
- One clear primary action per screen.
- Visual hierarchy matches importance.

### Copy
- Specific nouns and verbs; real product terms.
- Buttons describe the action ("Upload resume", not "Get started" everywhere).
- No invented claims.

### States
- Loading, empty, error, success, disabled, and permission-denied states exist for key flows.
- Forms show validation messages next to fields.

### Accessibility
- Text contrast meets WCAG AA (4.5:1 for normal text, 3:1 for large text).
- Keyboard navigation and visible focus.
- Labels for inputs; alt text for meaningful images.
- Touch targets large enough on mobile.

### Responsiveness
- No horizontal scrolling at mobile widths.
- Text remains readable; navigation usable.

### Trust
- Real contact, privacy, and pricing information where relevant.
- Consistent naming.

## Workflow

1. **Identify the job of each screen** and its primary action.
2. **First-screen test.** From the first viewport, answer: what is this, who is it for, what do I do? Record what is unclear.
3. **Walk the checklist** and record findings with evidence: screen name, element, and what is visible.
4. **Separate taste from problems.** Mark findings as `usability`, `accessibility`, `trust`, or `generic_style`. Do not treat style preferences as defects unless they hurt clarity or trust.
5. **Rank by user impact:** blocking, high, medium, low.
6. **Propose fixes** that are concrete: replacement copy, layout change, state to add, contrast adjustment.
7. **Summarize** the top five fixes and quick wins.

## Outputs

```json
{
  "screens": [{"name": "", "job": "", "primary_action": "", "first_screen_clarity": "clear | partial | unclear"}],
  "findings": [
    {"screen": "", "element": "", "category": "usability | accessibility | trust | generic_style", "severity": "blocking | high | medium | low", "evidence": "", "fix": ""}
  ],
  "missing_states": [{"flow": "", "state": "empty | error | loading | success"}],
  "top_fixes": ["", "", "", "", ""],
  "quick_wins": ["..."]
}
```

## Failure modes

| Failure | Symptom | Correction |
|---|---|---|
| Taste as defect | Flags a style just because it is common | Explain the user impact or mark as preference. |
| Vague findings | "Make it more modern" | Cite element and give a concrete fix. |
| Ignoring states | Reviews only the happy path | Check empty, error, loading states. |
| Accessibility skipped | No contrast or keyboard checks | Include accessibility checks with measurements where possible. |
| Invented proof suggested | Suggests adding testimonials | Never suggest fake proof. |
| Desktop only | Misses mobile issues | Check provided viewports or request mobile screenshots. |

## Verification checklist

- [ ] Each screen's job and primary action are identified.
- [ ] First-screen clarity is assessed.
- [ ] Every finding has evidence and a concrete fix.
- [ ] Findings are categorized and ranked.
- [ ] Missing states are listed.
- [ ] Accessibility checks are included.
- [ ] No fake social proof is recommended.

## Anti-patterns

- Redesigning everything instead of fixing the highest-impact issues.
- Adding animation to hide unclear content.
- Using placeholder content in production.
- Copying another product's layout without considering the user's task.

## Example finding

| Screen | Element | Category | Severity | Evidence | Fix |
|---|---|---|---|---|---|
| Home | Hero headline | generic_style | medium | "Unlock your potential with AI" does not say what the product does | "Practice coding interviews with timed drills and feedback on your approach" |
