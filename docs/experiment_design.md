# A/B Experiment — Product Detail Page Optimisation

## Problem Statement
The historical conversion funnel revealed a 93.83% view-to-cart drop-off, indicating an opportunity to investigate product discovery and product detail page friction.

## Hypothesis
Improving CTA visibility and delivery information on product detail pages will increase user-level add-to-cart conversion.

## Experiment Design

| Parameter | Value |
|---|---|
| Control | Existing product detail page |
| Treatment | Enhanced CTA and delivery information |
| Randomisation unit | User |
| Traffic allocation | 50:50 |
| Historical baseline | 11.1203% |
| Target relative uplift | 10% |
| Significance level | 5% |
| Statistical power | 80% |
| Sample size per group | 13,085 |
| Total sample size | 26,170 |
| Minimum proposed duration | 14 days |

## Success Metrics
- Primary: User-level add-to-cart conversion
- Secondary: Purchase conversion and revenue per exposed user
- Guardrails: Page latency, bounce rate and purchase conversion deterioration

## Simulated Results

| Metric | Result |
|---|---:|
| Control conversions | 1,434 |
| Treatment conversions | 1,659 |
| Control conversion rate | 10.9591% |
| Treatment conversion rate | 12.6786% |
| Absolute uplift | 1.7195 percentage points |
| Relative uplift | 15.69% |
| Z-statistic | 4.3083 |
| P-value | 0.000016 |
| 95% confidence interval | 0.9375–2.5019 pp |

## Recommendation
Validate the proposed treatment through a live controlled experiment. Consider phased rollout only after confirming statistical significance, practical business value and acceptable guardrail performance.

## Limitations
- Experiment outcomes are simulated using Bernoulli distributions.
- Historical baseline is derived from October 2019 activity.
- Historical and proposed experiment observation windows require alignment.
- Proposed UI improvements have not been validated through user research.
- Guardrail metrics have not been experimentally evaluated.
- Results do not represent actual production conversion improvements.