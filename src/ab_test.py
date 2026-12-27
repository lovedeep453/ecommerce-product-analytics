import numpy as np
import pandas as pd
from statsmodels.stats.proportion import (
    proportions_ztest,
    confint_proportions_2indep
)

np.random.seed(42)

sample_size = 13085

baseline = 336071 / 3022130
target = baseline * 1.10

control = np.random.binomial(
    1, baseline, sample_size
)

treatment = np.random.binomial(
    1, target, sample_size
)

control_conversions = control.sum()
treatment_conversions = treatment.sum()

control_rate = control.mean()
treatment_rate = treatment.mean()

absolute_uplift = treatment_rate - control_rate

relative_uplift = absolute_uplift / control_rate

z_stat, p_value = proportions_ztest(
    [treatment_conversions, control_conversions],
    [sample_size, sample_size]
)

ci_lower, ci_upper = confint_proportions_2indep(
    treatment_conversions,
    sample_size,
    control_conversions,
    sample_size,
    method="newcomb",
    compare="diff",
    alpha=0.05
)

print("A/B EXPERIMENT RESULTS")
print("-" * 40)

print(f"Users per group: {sample_size:,}")

print(f"Control conversions: {control_conversions}")
print(f"Treatment conversions: {treatment_conversions}")

print(f"Control rate: {control_rate:.4%}")
print(f"Treatment rate: {treatment_rate:.4%}")

print(f"Absolute uplift: {absolute_uplift * 100:.4f} pp")
print(f"Relative uplift: {relative_uplift:.2%}")

print(f"Z-statistic: {z_stat:.4f}")
print(f"P-value: {p_value:.6f}")

print(
    f"95% Confidence Interval: "
    f"[{ci_lower * 100:.4f}, "
    f"{ci_upper * 100:.4f}] pp"
)

if p_value < 0.05:
    print("Result: Statistically significant")

    if absolute_uplift > 0:
        print("Recommendation: Consider rollout after guardrail validation")
    else:
        print("Recommendation: Retain control")
else:
    print("Result: Not statistically significant")
    print("Recommendation: Inconclusive experiment")

results = pd.DataFrame({
    "group": ["Control", "Treatment"],
    "users": [sample_size, sample_size],
    "conversions": [
        control_conversions,
        treatment_conversions
    ],
    "conversion_rate": [
        control_rate,
        treatment_rate
    ],
    "simulated": [True, True]
})

results.to_csv(
    "data/exports/ab_test_results.csv",
    index=False
)

print("\nExperiment results exported successfully")

