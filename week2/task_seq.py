"""Candidate task 2: number sequence completion with difficulty knob."""
import random
import re


def generate(level, n, seed=0):
    rng = random.Random(f"seq-{level}-{seed}")
    problems = []
    for _ in range(n):
        start = rng.randint(1, 20)
        if level <= 1:
            step = rng.randint(2, 9)
            seq = [start + i * step for i in range(4)]
            ans = start + 4 * step
        elif level == 2:
            ratio = rng.randint(2, 3)
            seq = [start * (ratio ** i) for i in range(4)]
            ans = start * (ratio ** 4)
        else:
            step0 = rng.randint(1, 5)
            inc = rng.randint(1, 4)
            seq = [start]
            cur = start
            step = step0
            for _ in range(3):
                cur += step
                seq.append(cur)
                step += inc
            ans = cur + step
        seq_str = ", ".join(str(x) for x in seq)
        problems.append({
            "question": f"What is the next number in the sequence: {seq_str}, ?",
            "answer": ans,
        })
    return problems


def extract_answer(completion):
    found = re.findall(r"<answer>(.*?)</answer>", completion, re.DOTALL)
    return found[-1].strip() if found else None


def reward(problem, completion):
    ans = extract_answer(completion)
    if ans is None:
        return 0.0
    try:
        return 1.0 if int(ans.replace(",", "")) == problem["answer"] else 0.0
    except ValueError:
        return 0.0
