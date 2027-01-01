# Week 3: GRPO from Scratch

## GRPO loss (line by line)
1. **Group sampling (`sample_groups`):** Samples `G` completions per prompt and scores them (`1.0` for exact match with `answer + "$"`) so rewards are compared within each group.
2. **Group advantages (`group_advantages`):** Normalizes rewards per group using population std (`(r - mean) / (std + eps)`); all-right or all-wrong groups give zero advantage.
3. **Frozen log-probs (`no_grad`):** Computes `old_logp` (policy before inner updates) and `ref_logp` (frozen base model) under `torch.no_grad()` so gradients only flow through the active policy's `logp`.
4. **Clipped objective (`clipped_objective`):** Computes `ratio = exp(logp - old_logp)` and takes `min(ratio * adv, clamp(ratio, 1-clip, 1+clip) * adv)` to limit drift across epochs.
5. **KL penalty (`kl_per_token`):** Uses `exp(d) - d - 1` with `d = ref_logp - logp` as the leash against the base model.
6. **Masking & loss (`grpo_loss`):** Averages `L - beta * KL` over each sample's non-padding tokens first, then takes `-mean()` across samples.

## Results & Break-it notes
- **Training curve:** See `reward_curve.png` for held-out accuracy, mixed-group share, and KL over 300 steps.
- **Ablations:** See `experiments.png` comparing the default run against the single-factor changes (`G=2, P=128` and `beta=0.0`).
- **Surprises:** Even with a pure right/wrong reward, held-out accuracy jumped from ~25% to over 60% across all three runs. I was surprised how close `G=2, P=128`, `beta=0.0`, and the default run stayed through 300 steps, though removing the KL leash (`beta=0.0`) or changing group size shifted how smoothly the curve climbed. In the sample completions, simple single-digit mistakes tended to clear up first while carry-over errors were more likely to linger.
