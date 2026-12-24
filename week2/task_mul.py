"""Candidate task 1: multiplication with difficulty knob."""
import random
import re


def generate(level, n, seed=0):
    rng = random.Random(f"mul-{level}-{seed}")
    problems = []
    for _ in range(n):
        if level <= 1:
            a = rng.randint(10, 99)
            b = rng.randint(2, 9)
        elif level == 2:
            a = rng.randint(10, 99)
            b = rng.randint(10, 99)
        else:
            a = rng.randint(100, 999)
            b = rng.randint(10, 99)
        problems.append({"question": f"What is {a} * {b}?", "answer": a * b})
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
