"""Note 01 · When does swapping the order change the result?

Reproduces the examples and the answer table from docs/01-comutatividade.md.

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


if __name__ == "__main__":
    add1: Operation = lambda x: x + 1
    add2: Operation = lambda x: x + 2
    double: Operation = lambda x: 2 * x
    # Outward from 0 (0, -1, 1, -2, 2, ...): the first counterexample is the smallest in absolute value.
    domain = sorted(range(-100, 101), key=abs)

    print("Do add 1 and add 2 commute?", counterexample(add1, add2, domain) is None)
    x = counterexample(add1, double, domain)
    print(f"Add 1 and double: counterexample at x = {x} "
          f"({compose(add1, double)(x)} ≠ {compose(double, add1)(x)})")

    ops = {"A": add1, "B": add2, "C": double}

    print("\nExercise, with A before C:")
    print_table(ops, {("A", "C")})

    print("\nAdding B before C:")
    print_table(ops, {("A", "C"), ("B", "C")})
