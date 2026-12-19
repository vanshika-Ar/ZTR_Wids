# Week 1 Note: CartPole REINFORCE (Vanilla vs. Value Baseline)

## Experiment Summary (Seeds 0, 1, 2)
- Seed 0: vanilla last-50 mean = 411.2, baseline last-50 mean = 500.0
- Seed 1: vanilla last-50 mean = 500.0, baseline last-50 mean = 470.2
- Seed 2: vanilla last-50 mean = 500.0, baseline last-50 mean = 382.7
- Overall last-50 mean: vanilla = 470.4, baseline = 451.0
- Plot: `week1/baseline_vs_vanilla.png` (6 curves across seeds 0, 1, and 2).

## Why a Value Baseline Lowers Variance Without Bias
- Subtracting a state-dependent baseline V(s) keeps the policy gradient unbiased because E[grad log pi(a|s) * V(s)] = V(s) * grad sum_a pi(a|s) = 0.
- Training V(s) with MSE on discounted returns removes state-level reward scale/offset noise.

## Think About Questions
- **Log-derivative trick:** Estimates grad E[R] without differentiating through environment dynamics.
- **Return normalization:** Removing it leaves updates exposed to raw return scale and swingier steps.
- **Connection to GRPO:** Uses group-average reward as a baseline instead of a learned value network.
