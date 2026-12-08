"""Truth tables, tautology checks and De Morgan verification. Standard library only."""
from itertools import product


def implies(p: bool, q: bool) -> bool:
    """p -> q is false only when p is true and q is false."""
    return (not p) or q


def rows(vars_):
    """Yield one truth assignment at a time for a list of variable names."""
    for values in product([False, True], repeat=len(vars_)):
        yield dict(zip(vars_, values))


def evaluate(formula, assignment):
    """Small explicit evaluator so the table is visible, not hidden in one expression."""
    return formula(assignment)


def main():
    print("p | q | r | (p and q) -> r")
    print("--|---|---|---------------")
    for a in rows(["p", "q", "r"]):
        antecedent = a["p"] and a["q"]
        print(f"{int(a['p'])} | {int(a['q'])} | {int(a['r'])} | {int(implies(antecedent, a['r']))}")

    always_true = all(
        implies(a["p"] and a["q"] and a["r"], a["p"]) for a in rows(["p", "q", "r"])
    )
    print(f"\n(p and q and r) -> p is a tautology: {always_true}")

    de_morgan_ok = True
    for a in rows(["p", "q"]):
        lhs = not (a["p"] and a["q"])
        rhs = (not a["p"]) or (not a["q"])
        de_morgan_ok = de_morgan_ok and (lhs == rhs)
    print(f"De Morgan: not (p and q) == not p or not q: {de_morgan_ok}")


if __name__ == "__main__":
    main()
