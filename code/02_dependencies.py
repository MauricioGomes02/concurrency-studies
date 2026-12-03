"""Note 02 · Dependencies as arrows.

Reproduces the examples and the answer table from docs/02-dependencias.md.

A dependency graph is a set of nodes plus arrows (a, b) meaning "a before b".
The allowed orders are its topological orders, also called linear extensions.

Run with:  python3 code/02_dependencies.py
"""

from collections.abc import Callable, Iterator

Operation = Callable[[int], int]
Edge = tuple[str, str]


class CycleError(ValueError):
    """Raised when the arrows form a cycle, so no order can satisfy them."""


def predecessors_count(nodes: list[str], edges: set[Edge]) -> dict[str, int]:
    count = {n: 0 for n in nodes}
    for _, b in edges:
        count[b] += 1
    return count


def kahn(nodes: list[str], edges: set[Edge]) -> list[str]:
    """Kahn (1962): repeatedly remove a node with no incoming arrows.

    Returns one topological order. Whenever more than one node is ready,
    the choice is free: that freedom is exactly where concurrency lives.
    """
    pending = predecessors_count(nodes, edges)
    ready = [n for n in nodes if pending[n] == 0]
    order = []
    while ready:
        node = ready.pop(0)
        order.append(node)
        for a, b in sorted(edges):
            if a == node:
                pending[b] -= 1
                if pending[b] == 0:
                    ready.append(b)
    if len(order) != len(nodes):
        stuck = sorted(n for n in nodes if n not in order)
        raise CycleError(f"cycle among {stuck}")
    return order


def waves(nodes: list[str], edges: set[Edge]) -> list[list[str]]:
    """Group nodes into waves: every node in a wave can run at the same time.

    The number of waves is the shortest possible schedule length when there
    are as many workers as needed and every step takes one unit of time.
    """
    pending = predecessors_count(nodes, edges)
    current = [n for n in nodes if pending[n] == 0]
    result, done = [], 0
    while current:
        result.append(current)
        done += len(current)
        following = []
        for node in current:
            for a, b in sorted(edges):
                if a == node:
                    pending[b] -= 1
                    if pending[b] == 0:
                        following.append(b)
        current = following
    if done != len(nodes):
        raise CycleError("cycle detected")
    return result


def all_orders(nodes: list[str], edges: set[Edge]) -> Iterator[list[str]]:
    """Generate every topological order by trying each ready node in turn."""
    pending = predecessors_count(nodes, edges)
    order: list[str] = []

    def backtrack() -> Iterator[list[str]]:
        if len(order) == len(nodes):
            yield list(order)
            return
        for node in nodes:
            if pending[node] == 0 and node not in order:
                order.append(node)
                for a, b in edges:
                    if a == node:
                        pending[b] -= 1
                yield from backtrack()
                for a, b in edges:
                    if a == node:
                        pending[b] += 1
                order.pop()

    yield from backtrack()


def reachable(nodes: list[str], edges: set[Edge]) -> set[Edge]:
    """Transitive closure: (a, b) is in the result if some path goes from a to b."""
    closure = set(edges)
    for k in nodes:
        for i in nodes:
            for j in nodes:
                if (i, k) in closure and (k, j) in closure:
                    closure.add((i, j))
    return closure


def incomparable_pairs(nodes: list[str], edges: set[Edge]) -> list[Edge]:
    """Pairs with no path in either direction: the order between them is free."""
    closure = reachable(nodes, edges)
    return [
        (a, b)
        for i, a in enumerate(nodes)
        for b in nodes[i + 1:]
        if (a, b) not in closure and (b, a) not in closure
    ]


def commute(f: Operation, g: Operation, domain=range(-50, 51)) -> bool:
    """Finite check: can refute commutativity, never prove it (see note 01)."""
    return all(g(f(x)) == f(g(x)) for x in domain)


def run(order: list[str], ops: dict[str, Operation], initial: int = 0) -> list[int]:
    steps = [initial]
    for name in order:
        steps.append(ops[name](steps[-1]))
    return steps


def report(title: str, ops: dict[str, Operation], edges: set[Edge]) -> None:
    nodes = list(ops)
    print(f"\n{title}")
    print("  waves:", " | ".join(", ".join(w) for w in waves(nodes, edges)))
    for order in all_orders(nodes, edges):
        steps = run(order, ops)
        print(f"  {', '.join(order):<11} {' → '.join(map(str, steps)):<22} {steps[-1]}")
    for a, b in incomparable_pairs(nodes, edges):
        verdict = "commute" if commute(ops[a], ops[b]) else "do NOT commute"
        print(f"  free pair {a}–{b}: {verdict}")


if __name__ == "__main__":
    add = lambda k: (lambda x: x + k)
    mul = lambda k: (lambda x: x * k)

    edges = {("A", "B"), ("A", "C"), ("C", "D")}

    report("Exercise (B multiplies by 3):",
           {"A": add(1), "B": mul(3), "C": add(2), "D": add(4)}, edges)

    report("Fix 1, add the arrow B → C:",
           {"A": add(1), "B": mul(3), "C": add(2), "D": add(4)}, edges | {("B", "C")})

    report("Fix 2, keep the arrows and make B add 3:",
           {"A": add(1), "B": add(3), "C": add(2), "D": add(4)}, edges)

    print("\nA cycle has no allowed order:")
    try:
        kahn(["A", "B", "C"], {("A", "B"), ("B", "C"), ("C", "A")})
    except CycleError as error:
        print(" ", error)
