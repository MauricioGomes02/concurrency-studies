"""Note 01 · When does swapping the order change the result?

Reproduces the examples, the checks of the properties of composition and the
answer table from docs/01-comutatividade.md.

Run with:  python3 code/01_commutativity.py
"""

from itertools import permutations
from typing import Callable

Operation = Callable[[int], int]


def compose(*ops: Operation) -> Operation:
    """Apply operations left to right: compose(f, g)(x) == g(f(x))."""

    def composed(x: int) -> int:
        for op in ops:
            x = op(x)
        return x

    return composed


def counterexample(f: Operation, g: Operation, domain) -> int | None:
    """Return the first x where f-then-g differs from g-then-f, or None.

    Testing a finite range can only REFUTE commutativity. Claiming that f and g
    commute for every integer requires an algebraic proof.
    """
    for x in domain:
        if compose(f, g)(x) != compose(g, f)(x):
            return x
    return None


def respects(order: tuple[str, ...], precedences: set[tuple[str, str]]) -> bool:
    """True if, for every pair (a, b), a appears before b in the order."""
    position = {name: i for i, name in enumerate(order)}
    return all(position[a] < position[b] for a, b in precedences)


def allowed_orders(names, precedences):
    """Return the permutations that respect the precedences.

    Checking all n! permutations is only feasible for small n. Note 02 replaces
    this brute force with topological sorting.
    """
    return [p for p in permutations(names) if respects(p, precedences)]


def print_table(ops: dict[str, Operation], precedences, initial: int = 0) -> None:
    for order in allowed_orders(ops, precedences):
        steps = [initial]
        for name in order:
            steps.append(ops[name](steps[-1]))
        print(f"  {', '.join(order):<8} {' → '.join(map(str, steps)):<18} {steps[-1]}")


def translation(k: int) -> Operation:
    return lambda x: x + k


def report_line(name: str, f: Operation, g: Operation, domain) -> None:
    x = counterexample(f, g, domain)
    if x is None:
        print(f"  {name}: no counterexample in the domain")
    else:
        print(f"  {name}: counterexample at x = {x} ({compose(f, g)(x)} ≠ {compose(g, f)(x)})")


if __name__ == "__main__":
    add1 = translation(1)
    add2 = translation(2)
    double: Operation = lambda x: 2 * x
    identity: Operation = lambda x: x
    # Outward from 0 (0, -1, 1, -2, 2, ...): the first counterexample is the smallest in absolute value.
    domain = sorted(range(-100, 101), key=abs)

    print("Two operations:")
    report_line("add 1 and add 2", add1, add2, domain)
    report_line("add 1 and double", add1, double, domain)

    print("\nTranslations: t_j then t_k equals t_(j+k), in both orders")
    for j, k in [(1, 2), (-3, 5), (7, 7)]:
        assert all(compose(translation(j), translation(k))(x) == translation(j + k)(x)
                   == compose(translation(k), translation(j))(x) for x in domain)
        print(f"  t_{j} and t_{k}: both orders equal t_{j + k} on the domain")

    print("\nComposition is associative, and 'commutes with' is not transitive:")
    assert all(compose(add1, compose(double, add2))(x) == compose(compose(add1, double), add2)(x)
               for x in domain)
    print("  (add 1, double), add 2  ==  add 1, (double, add 2) on the domain")
    report_line("add 1 and identity", add1, identity, domain)
    report_line("identity and double", identity, double, domain)
    report_line("add 1 and double", add1, double, domain)

    print("\nExercise item 5, which functions commute with add 1?")
    candidates = {"x + 7": translation(7), "-x": lambda x: -x, "x^2": lambda x: x * x}
    for name, f in candidates.items():
        report_line(f"{name:>5} and add 1", f, add1, domain)

    ops = {"A": add1, "B": add2, "C": double}

    print("\nExercise, with A before C:")
    print_table(ops, {("A", "C")})
    total = len(allowed_orders(ops, set()))
    print(f"  {len(allowed_orders(ops, {('A', 'C')}))} of the {total} permutations: exactly half")

    print("\nAdding B before C:")
    print_table(ops, {("A", "C"), ("B", "C")})
    print(f"  {len(allowed_orders(ops, {('A', 'C'), ('B', 'C')}))} orders: C is forced to be last")
