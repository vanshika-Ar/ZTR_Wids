# Week 2 Results: Language Models as Policies

## Scorecard Summary (n=50, k=4, temperature=1.0)

| Task | Level | Base Accuracy | Mixed Groups | Mean Length (tokens) | Truncated |
| --- | :---: | :---: | :---: | :---: | :---: |
| `task_mul.py` | 1 | 24.5% | 68.0% | 68 | 1.0% |
| `task_countdown.py` | 1 | 12.5% | 46.0% | 165 | 25.5% |
| `task_seq.py` | 1 | 6.5% | 24.0% | 153 | 8.0% |

## Chosen Task & Rationale

I picked **`task_mul.py`** for the rest of the project. At Level 1 it lands cleanly inside the target accuracy band (24.5%) with a strong share of mixed groups (68.0%) and minimal truncation (1.0%), giving GRPO plenty of within-group contrast without wasting rollouts on length cutoffs. Across the three tasks, failures looked like:
- **Missing `<answer>` tags:** The model sometimes computes the right value (e.g., `58 * 6 = 348` or `26` in a sequence) but writes plain text instead of `<answer>...</answer>`.
- **Truncation / rambling:** `task_countdown.py` (25.5% truncated) and `task_seq.py` (8.0% truncated) often burn tokens on circular or multi-step explanations before closing an answer.
- **Arithmetic & rule drift:** In countdown and sequences, the model occasionally invents non-existent rules (like alternating `+2/-2`) or contradicts its own arithmetic (claiming `10 + 8 - 10 = 8` equals `12`).

## Think About Notes

- **Sampling vs. policy log-probs:** If you sample with top-k, top-p, or repetition penalty enabled but score log-probs with the plain model, the importance weights/ratios mismatch the actual sampling distribution. GRPO samples from the policy so `log pi(a|s)` matches the behavior policy.
- **Length bias in summed log-probs:** Summing log-probabilities over more tokens makes total sequence log-prob more negative, penalizing longer completions unless normalized or handled carefully by the objective.
- **All-wrong / all-right groups:** When all 4 completions have reward 0 (or all 4 have reward 1), every sample has zero relative advantage, producing zero policy-gradient learning signal for that prompt.
- **LoRA share:** `--lora` (`r=16`, `lora_alpha=32`) trained **2,162,688 / 496,195,456** parameters (**0.4359%**). Low-rank updates on attention/projection layers are enough to shift task formatting and reasoning behavior without rewriting all base weights.
