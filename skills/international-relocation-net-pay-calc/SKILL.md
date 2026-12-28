---
name: international-relocation-net-pay-calc
description: Compare job offers across countries on estimated net pay and cost of living, with every tax rate, contribution, exchange rate, and rent figure tied to a dated source or labeled as an assumption. Shows the formula, separates one-time relocation items, and avoids presenting estimates as financial advice.
category: career-intelligence
tags: [relocation, compensation, net-pay, cost-of-living, offer-comparison]
version: 1.0.0
author: jyotirawattech
license: MIT
---

# International Relocation Net Pay Calculator

A higher gross salary abroad can mean less money left each month after tax, social contributions, rent, and currency conversion. This skill builds a transparent comparison of offers across countries. It does not carry built-in tax tables, because rates change; it requires current figures from official or clearly cited sources, or labels them as assumptions.

Career-decision companion: [Apexed Pro](https://apexed.pro).

## When to use

- Comparing an offer abroad with the current job or another offer.
- Estimating monthly savings after relocation.
- Preparing questions for a recruiter about compensation structure.

## Inputs

| Field | Type | Required | Notes |
|---|---|---|---|
| `offers` | list | yes | Each: `{label, country, city, currency, gross_annual, bonus_target, equity, allowances, employer_pension_contribution, relocation_package, pay_periods}`. |
| `household` | object | no | `{adults, dependents, filing_status}` if relevant to tax. |
| `tax_inputs` | list | yes for computed net | Each: `{country, item, value, source_url, source_date, status: sourced \| assumption}`. Items include income tax brackets, social contributions, local taxes. |
| `fx_rates` | list | yes if currencies differ | `{pair, rate, source_url, date}`. |
| `living_costs` | list | no | Rent, transport, childcare, health insurance, with source and date. |
| `comparison_currency` | string | no | Currency to compare in. Default: candidate's home currency. |
| `one_time_costs` | list | no | Visa fees, flights, deposits, shipping. |

## Workflow

1. **Normalize compensation.** Convert each offer to annual gross in its own currency. Separate guaranteed pay (base + guaranteed allowances) from variable pay (target bonus, equity). Keep equity separate and do not treat it as cash unless the candidate specifies a valuation method.
2. **Collect deductions.** For each country, list income tax, employee social contributions, and local taxes from `tax_inputs`. If a required item is missing, ask for it or mark the result `incomplete`. Do not fill rates from memory.
3. **Compute net annual pay** per offer, showing each deduction line:
   `net_annual = gross_annual - income_tax - employee_social_contributions - local_taxes - employee_pension_if_deducted + tax_free_allowances`
   Show the bracket calculation if progressive tax applies.
4. **Convert currency** using the provided FX rate and date. Show both local and comparison currency.
5. **Subtract living costs** to estimate monthly remainder: `monthly_remainder = net_annual / 12 - monthly_living_costs`. Show which costs are included.
6. **Separate one-time items.** Relocation package vs one-time costs. Do not mix into monthly figures; show first-year totals separately.
7. **Sensitivity.** Show how results change if FX moves by ±5% and if rent is ±15%. Label as scenarios.
8. **Caveats.** Tax residency timing, special regimes for new arrivals, benefits in kind, and double taxation can change results. Flag them and recommend a qualified tax adviser for decisions.

## Outputs

```json
{
  "offers": [
    {
      "label": "",
      "currency": "",
      "gross_annual": 0,
      "deductions": [{"item": "income_tax", "amount": 0, "basis": "sourced | assumption", "source_url": "", "source_date": ""}],
      "net_annual_local": 0,
      "fx": {"pair": "", "rate": 0, "date": ""},
      "net_annual_comparison": 0,
      "monthly_living_costs": [{"item": "rent", "amount": 0, "source_url": "", "status": "sourced"}],
      "monthly_remainder_comparison": 0,
      "variable_pay": {"bonus_target": 0, "equity_note": ""},
      "first_year_one_time": {"relocation_package": 0, "one_time_costs": 0},
      "status": "complete | incomplete"
    }
  ],
  "sensitivity": [{"scenario": "FX -5%", "monthly_remainder_comparison": 0}],
  "assumptions": ["..."],
  "caveats": ["Estimates only; confirm with official sources or a qualified tax adviser."]
}
```

## Failure modes

| Failure | Symptom | Correction |
|---|---|---|
| Memorized tax rates | Uses rates without source or date | Require sourced inputs or label as assumption. |
| Gross comparison | Ranks offers by gross salary | Compare net and monthly remainder. |
| Equity as cash | Adds unvested equity to annual pay | Keep separate with valuation note. |
| Mixing one-time and recurring | Relocation bonus inflates monthly remainder | Separate first-year one-time items. |
| FX without date | Uses an undated rate | Require date; show sensitivity. |
| Advice overreach | "You should move" | Present numbers and trade-offs; decision stays with the candidate. |
| Ignoring household | Uses single-person assumptions for families | Use household inputs or flag. |

## Verification checklist

- [ ] Every tax, contribution, FX, and cost figure has a source and date or is labeled `assumption`.
- [ ] Deduction lines are shown, not just totals.
- [ ] Variable pay and equity are separated from guaranteed pay.
- [ ] One-time items are separate from monthly figures.
- [ ] Sensitivity scenarios are included.
- [ ] Incomplete offers are marked `incomplete`.
- [ ] Caveats recommend official sources or a qualified adviser.

## Anti-patterns

- Comparing cost of living using a single city index without checking rent specifically.
- Ignoring employee social contributions in countries where they are large.
- Forgetting health insurance costs where it is not publicly covered.
- Treating headline "tax-free" claims without checking conditions.

## Example deduction block (illustrative structure only; numbers are placeholders)

| Item | Amount | Basis | Source date |
|---|---|---|---|
| Gross annual | [gross] | offer | offer date |
| Income tax | [computed from brackets] | sourced | [date] |
| Employee social contributions | [computed] | sourced | [date] |
| Net annual | [gross - deductions] | computed | |
