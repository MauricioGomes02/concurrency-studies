"""Note 02 · Dependencies as arrows.

Reproduces the lemma checks, the counts and the answer table from
docs/02-dependencias.md.

A dependency graph is a set of nodes plus arrows (a, b) meaning "a before b".
The allowed orders are its topological orders, also called linear extensions.

Run with:  python3 code/02_dependencies.py
"""

from collections.abc import Callable, Iterator
from dataclasses import dataclass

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


# --- Counting and measuring the partial order --------------------------------

def minimal(nodes: frozenset[str], closure: set[Edge]) -> list[str]:
    return sorted(m for m in nodes if not any((a, m) in closure for a in nodes))


def count_extensions(nodes: frozenset[str], closure: set[Edge], memo=None) -> int:
    """e(P) by the recurrence e(P) = sum over minimal m of e(P minus m)."""
    memo = {} if memo is None else memo
    if not nodes:
        return 1
    if nodes not in memo:
        memo[nodes] = sum(count_extensions(nodes - {m}, closure, memo)
                          for m in minimal(nodes, closure))
    return memo[nodes]


def height(nodes: list[str], edges: set[Edge]) -> int:
    """Size of the longest chain (longest path counted in nodes)."""
    closure = reachable(nodes, edges)
    longest = {}
    for node in kahn(nodes, edges):
        longest[node] = 1 + max((longest[a] for a in longest if (a, node) in closure), default=0)
    return max(longest.values())


def width(nodes: list[str], edges: set[Edge]) -> int:
    """Size of the largest antichain, by brute force over subsets."""
    closure = reachable(nodes, edges)
    best = 0
    for mask in range(1 << len(nodes)):
        chosen = [n for i, n in enumerate(nodes) if mask >> i & 1]
        if all((a, b) not in closure and (b, a) not in closure
               for i, a in enumerate(chosen) for b in chosen[i + 1:]):
            best = max(best, len(chosen))
    return best


# --- Affine operations x -> a*x + b ------------------------------------------

@dataclass(frozen=True)
class Affine:
    a: int
    b: int

    def __call__(self, x: int) -> int:
        return self.a * x + self.b

    def then(self, g: "Affine") -> "Affine":
        """Apply self first, then g: g(self(x)) = g.a*self.a*x + (g.a*self.b + g.b)."""
        return Affine(g.a * self.a, g.a * self.b + g.b)

    def commutes_with(self, g: "Affine") -> bool:
        """Criterion of note 02: b_f (a_g - 1) == b_g (a_f - 1)."""
        return self.b * (g.a - 1) == g.b * (self.a - 1)

    def gap(self, g: "Affine") -> int:
        """g(f(x)) - f(g(x)), which does not depend on x."""
        return self.b * (g.a - 1) - g.b * (self.a - 1)

    def __str__(self) -> str:
        a = "x" if self.a == 1 else f"{self.a}x"
        return a if self.b == 0 else f"{a} + {self.b}"


IDENTITY = Affine(1, 0)


def report(title: str, ops: dict[str, Affine], edges: set[Edge]) -> None:
    nodes = list(ops)
    closure = reachable(nodes, edges)
    layers = waves(nodes, edges)
    h, w = height(nodes, edges), width(nodes, edges)
    orders = list(all_orders(nodes, edges))
    e = count_extensions(frozenset(nodes), closure)
    assert len(layers) == h, "Mirsky's theorem"
    assert e == len(orders), "recurrence for e(P)"

    print(f"\n{title}")
    print("  waves:", " | ".join(", ".join(layer) for layer in layers))
    print(f"  height h = {h} (= number of waves), width w = {w}, e(P) = {e}")
    for order in orders:
        total = IDENTITY
        for name in order:
            total = total.then(ops[name])
        print(f"  {', '.join(order):<11} {str(total):<9} at x = 0: {total(0)}")
    for a, b in incomparable_pairs(nodes, edges):
        f, g = ops[a], ops[b]
        if f.commutes_with(g):
            print(f"  free pair {a}–{b}: commute")
        else:
            print(f"  free pair {a}–{b}: do NOT commute, "
                  f"{a}-then-{b} minus {b}-then-{a} = {f.gap(g)} for every x")


if __name__ == "__main__":
    add = lambda k: Affine(1, k)
    mul = lambda c: Affine(c, 0)

    edges = {("A", "B"), ("A", "C"), ("C", "D")}

    report("Exercise (B multiplies by 3):",
           {"A": add(1), "B": mul(3), "C": add(2), "D": add(4)}, edges)

    report("Fix 1, add the arrow B → C:",
           {"A": add(1), "B": mul(3), "C": add(2), "D": add(4)}, edges | {("B", "C")})

    report("Fix 2, keep the arrows and make B add 3:",
           {"A": add(1), "B": add(3), "C": add(2), "D": add(4)}, edges)

    print("\nSpecial cases of e(P):")
    for n in range(1, 6):
        names = [chr(ord("A") + i) for i in range(n)]
        chain = {(names[i], names[i + 1]) for i in range(n - 1)}
        e_chain = count_extensions(frozenset(names), reachable(names, chain))
        e_anti = count_extensions(frozenset(names), set())
        print(f"  n = {n}: chain e = {e_chain}, antichain e = {e_anti} (= {n}!)")

    print("\nA cycle has no allowed order:")
    try:
        kahn(["A", "B", "C"], {("A", "B"), ("B", "C"), ("C", "A")})
    except CycleError as error:
        print(" ", error)
