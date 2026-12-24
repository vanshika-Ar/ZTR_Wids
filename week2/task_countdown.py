"""Candidate task 3: arithmetic target expression with difficulty knob."""
import ast
import random
import re


def generate(level, n, seed=0):
    rng = random.Random(f"countdown-{level}-{seed}")
    problems = []
    for _ in range(n):
        if level <= 1:
            nums = [rng.randint(1, 10) for _ in range(3)]
            a, b, c = nums
            op = rng.choice(["+", "-"])
            target = (a + b - c) if op == "-" else (a + b + c)
            ops_desc = "addition and subtraction"
        elif level == 2:
            nums = [rng.randint(2, 12) for _ in range(3)]
            a, b, c = nums
            target = a * b + c
            ops_desc = "addition, subtraction, and multiplication"
        else:
            nums = [rng.randint(2, 15) for _ in range(4)]
            a, b, c, d = nums
            target = (a + b) * c - d
            ops_desc = "addition, subtraction, multiplication, and parentheses"
        problems.append({
            "question": (
                f"Using the numbers {nums} (each at most once) and {ops_desc}, "
                f"write an expression that equals {target}."
            ),
            "answer": target,
            "nums": nums,
        })
    return problems


def extract_answer(completion):
    found = re.findall(r"<answer>(.*?)</answer>", completion, re.DOTALL)
    return found[-1].strip() if found else None


def _safe_eval_expr(expr):
    tree = ast.parse(expr, mode="eval")
    allowed_nodes = (
        ast.Expression,
        ast.BinOp,
        ast.UnaryOp,
        ast.Add,
        ast.Sub,
        ast.Mult,
        ast.Div,
        ast.UAdd,
        ast.USub,
        ast.Constant,
    )
    for node in ast.walk(tree):
        if not isinstance(node, allowed_nodes):
            raise ValueError("Disallowed syntax")
        if isinstance(node, ast.Constant) and not isinstance(node.value, (int, float)):
            raise ValueError("Non-numeric constant")

    def eval_node(node):
        if isinstance(node, ast.Expression):
            return eval_node(node.body)
        if isinstance(node, ast.Constant):
            return node.value
        if isinstance(node, ast.UnaryOp):
            val = eval_node(node.operand)
            return val if isinstance(node.op, ast.UAdd) else -val
        if isinstance(node, ast.BinOp):
            left = eval_node(node.left)
            right = eval_node(node.right)
            if isinstance(node.op, ast.Add):
                return left + right
            if isinstance(node.op, ast.Sub):
                return left - right
            if isinstance(node.op, ast.Mult):
                return left * right
            if isinstance(node.op, ast.Div):
                if right == 0:
                    raise ZeroDivisionError()
                return left / right
        raise ValueError("Unsupported node")

    return eval_node(tree)


def reward(problem, completion):
    expr = extract_answer(completion)
    if not expr:
        return 0.0
    expr = expr.split("=")[-1].strip() if "=" in expr else expr
    try:
        val = _safe_eval_expr(expr)
    except Exception:
        return 0.0
    return 1.0 if abs(val - problem["answer"]) < 1e-6 else 0.0
