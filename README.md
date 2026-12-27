# E-commerce Product Analytics & Growth Strategy

An end-to-end product analytics case study leveraging SQL, Python, behavioural analytics and experimentation to identify growth opportunities and develop a data-driven product roadmap.

## Business Objective

Analyse customer behaviour across an e-commerce platform to identify conversion bottlenecks, understand customer retention, prioritise growth initiatives and design statistically rigorous product experiments.

## Dataset

- 42.4M+ behavioural events
- 3M+ unique users
- 9.2M+ sessions
- October 2019 e-commerce behavioural data
- Product views, cart additions and purchases

## Technology Stack

- **Database:** MySQL
- **Programming:** Python
- **Libraries:** Pandas, NumPy, Statsmodels
- **Product Frameworks:** RICE, Funnel Analysis, Cohort Analysis, A/B Testing
- **Version Control:** Git, GitHub

## Key Product KPIs

| Metric | Value |
|---|---:|
| Total events | 42,448,764 |
| Unique users | 3,022,290 |
| Paying users | 347,118 |
| User purchase conversion | 11.49% |
| Session purchase conversion | 6.81% |
| Purchase events | 742,849 |

## Conversion Funnel

| Funnel Stage | Sessions |
|---|---:|
| Product viewed | 9,243,001 |
| Added to cart after view | 570,518 |
| Purchased after cart | 284,360 |

### Key Findings

- 93.83% view-to-cart drop-off.
- 50.16% cart-to-purchase drop-off within the measured sequential funnel.
- 3.08% end-to-end sequential funnel conversion.

The findings highlight opportunities to investigate product discovery, product page usability and checkout friction.

## Customer Segmentation

| Segment | Users |
|---|---:|
| Single-session browsers | 1,388,888 |
| Returning browsers | 1,151,944 |
| Single-session buyers | 235,461 |
| Cart abandoners | 134,340 |
| Repeat buyers | 111,657 |

Repeat buyers represent approximately 3.69% of users but contribute 69.5% of estimated revenue.

## Retention Analysis

Developed date-based customer cohorts to measure Day 1, Day 3, Day 7 and Day 14 retention using first-observed activity.

The analysis identifies declining engagement and opportunities for customer reactivation and retention initiatives.

## RICE Prioritisation

| Growth Initiative | RICE Score | Roadmap |
|---|---:|---|
| Product detail page improvement | 175,000 | Now |
| Personalised cart reminders | 143,296 | Now |
| Personalised recommendations | 115,194.40 | Next |
| Checkout simplification | 60,000 | Next |
| Loyalty programme | 41,654.16 | Later |

RICE inputs combine observed customer segments with explicitly assumed reach, impact, confidence and engineering effort estimates.

## A/B Experimentation

Designed a controlled experiment to evaluate product detail page improvements.

- Historical user-level baseline: 11.12%
- Minimum detectable relative uplift: 10%
- Statistical power: 80%
- Significance level: 5%
- Required sample size: 26,170 users

### Simulated Experiment Results

| Metric | Result |
|---|---:|
| Control conversion | 10.96% |
| Treatment conversion | 12.68% |
| Absolute uplift | 1.72 percentage points |
| Relative uplift | 15.69% |
| P-value | 0.000016 |
| 95% confidence interval | 0.94–2.50 pp |

The simulated experiment demonstrates statistical significance. A live controlled experiment and guardrail validation are required before recommending production rollout.

## Product Recommendations

1. Improve product detail page CTA visibility and information clarity.
2. Introduce personalised cart abandonment reminders.
3. Improve product discovery through personalised recommendations.
4. Investigate checkout friction and event instrumentation gaps.
5. Develop targeted retention initiatives for repeat buyers.

## Project Structure

- `sql/` — Data preparation, KPI analysis, funnel analysis, segmentation, retention and experiment baseline queries.
- `src/` — Python reporting, RICE prioritisation, sample-size calculation and experiment simulation.
- `data/exports/` — Aggregated analytical outputs.
- `docs/` — Experiment design and supporting documentation.

## Limitations

- Historical data covers a single month.
- Retention cohorts represent first-observed activity rather than confirmed customer acquisition.
- Sequential funnel analysis uses first-event timestamps and may undercount some valid conversion journeys.
- RICE estimates require stakeholder validation.
- Experiment results are simulated and do not represent actual production improvements.

## Author

Lovedeep Sharma | IIT Kanpur

[LinkedIn](https://www.linkedin.com/in/lovedeep003) | [GitHub](https://github.com/lovedeep453)