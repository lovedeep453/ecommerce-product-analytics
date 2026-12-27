import math
from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import proportion_effectsize

baseline = 336071 / 3022130
relative_uplift = 0.10

target = baseline * (1 + relative_uplift)

alpha = 0.05
power = 0.80

effect_size = proportion_effectsize(
    baseline, target
)

analysis = NormalIndPower()

sample_size = analysis.solve_power(
    effect_size=abs(effect_size),
    alpha=alpha,
    power=power,
    ratio=1,
    alternative="two-sided"
)

sample_size = math.ceil(sample_size)

print(f"Baseline conversion: {baseline:.4%}")
print(f"Target conversion: {target:.4%}")
print(f"Effect size: {effect_size:.6f}")
print(f"Sample size per group: {sample_size:,}")
print(f"Total required users: {2 * sample_size:,}")