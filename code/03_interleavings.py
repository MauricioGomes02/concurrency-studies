"""Note 03 · Interleavings and atomicity.

Reproduces the definitions, the lemma check, the lattice argument and the
answer table from docs/03-intercalacoes.md.

The state is a vector s = (x, p, q): x is shared, p and q are the private
registers of processes P and Q. The statement `x = f(x)` run by P is split
into three functions of the state:

    L_P(x, p, q) = (x, x, q)       read      R = {x}  W = {p}
    C_P(x, p, q) = (x, f(p), q)    compute   R = {p}  W = {p}
    E_P(x, p, q) = (p, p, q)       write     R = {p}  W = {x}

Run with:  python3 code/03_interleavings.py
"""

from collections import Counter
from collections.abc import Callable, Iterator
from dataclasses import dataclass
from itertools import combinations, product
from math import comb, factorial, pi, sqrt

State = tuple[int, int, int]  # (x, p, q)
X = 0
COORD = {"x": 0, "p": 1, "q": 2}


@dataclass(frozen=True)
class Step:
    name: str
    reads: frozenset[str]
    writes: frozenset[str]
    apply: Callable[[State], State]


def replace(s: State, index: int, value: int) -> State:
    out = list(s)
    out[index] = value
    return tuple(out)


def split_assignment(process: str, f: Callable[[int], int]) -> list[Step]:
    """The three steps L, C, E that implement `x = f(x)` for process P or Q."""
    r = process.lower()  # name of the private register: "p" or "q"
    i = COORD[r]
    return [
        Step(f"L_{process}", frozenset({"x"}), frozenset({r}), lambda s: replace(s, i, s[X])),
        Step(f"C_{process}", frozenset({r}), frozenset({r}), lambda s: replace(s, i, f(s[i]))),
        Step(f"E_{process}", frozenset({r}), frozenset({"x"}), lambda s: replace(s, X, s[i])),
    ]


def atomic_assignment(process: str, f: Callable[[int], int]) -> list[Step]:
    """`x = f(x)` as one indivisible step A(x, p, q) = (f(x), p, q)."""
    return [Step(f"A_{process}", frozenset({"x"}), frozenset({"x"}),
                 lambda s: replace(s, X, f(s[X])))]


def compose(steps: list[Step], s: State) -> State:
    for step in steps:
        s = step.apply(s)
    return s


# --- The lemma -------------------------------------------------------------

def bernstein(a: Step, b: Step) -> bool:
    """Bernstein's conditions: no read/write and no write/write overlap."""
    return not (a.reads & b.writes or a.writes & b.reads or a.writes & b.writes)


def counterexample(a: Step, b: Step, states) -> State | None:
    """Return a state where a-then-b differs from b-then-a, or None."""
    for s in states:
        if b.apply(a.apply(s)) != a.apply(b.apply(s)):
            return s
    return None


def check_lemma(p_steps: list[Step], q_steps: list[Step]) -> None:
    """For every pair (P step, Q step), compare the lemma with brute force."""
    states = list(product(range(-3, 4), repeat=3))
    print("Bernstein's conditions vs brute force on every state in [-3, 3]^3:")
    for a, b in product(p_steps, q_steps):
        predicted = bernstein(a, b)
        witness = counterexample(a, b, states)
        commute = witness is None
        # The lemma is a sufficient condition: predicted must imply commute.
        assert not predicted or commute, f"lemma violated for {a.name}, {b.name}"
        detail = f"   counterexample s = {witness}" if witness else ""
        print(f"  {a.name} with {b.name}: {'commute ' if commute else 'conflict'}{detail}")


# --- Interleavings as lattice paths ----------------------------------------

def interleavings(m: int, n: int) -> Iterator[list[str]]:
    """Every lattice path from (0, 0) to (m, n): choose which moves are P's."""
    for p_slots in combinations(range(m + n), m):
        yield ["P" if i in p_slots else "Q" for i in range(m + n)]


def lattice_points(path: list[str]) -> list[tuple[int, int]]:
    i = j = 0
    points = [(0, 0)]
    for who in path:
        i, j = (i + 1, j) if who == "P" else (i, j + 1)
        points.append((i, j))
    return points


def passes_corner(path: list[str], m: int, n: int) -> bool:
    points = set(lattice_points(path))
    return (m, 0) in points or (0, n) in points


def draw(path: list[str], m: int, n: int) -> str:
    """Draw the path. ■ marks the region where both read and neither wrote."""
    on_path = set(lattice_points(path))
    rows = []
    for j in range(n, -1, -1):
        cells = []
        for i in range(m + 1):
            if (i, j) in on_path:
                cells.append("●")
            elif 1 <= i < m and 1 <= j < n:
                cells.append("■")
            else:
                cells.append("·")
        rows.append(f"    {j}  " + "  ".join(cells))
    rows.append("       " + "  ".join(str(i) for i in range(m + 1)))
    return "\n".join(rows)


def step_names(path: list[str], programs: dict[str, list[Step]]) -> list[str]:
    done = Counter()
    names = []
    for who in path:
        names.append(programs[who][done[who]].name)
        done[who] += 1
    return names


def run(path: list[str], programs: dict[str, list[Step]], s: State) -> State:
    done = Counter()
    for who in path:
        s = programs[who][done[who]].apply(s)
        done[who] += 1
    return s


def report(title: str, programs: dict[str, list[Step]], x0: int) -> None:
    m, n = len(programs["P"]), len(programs["Q"])
    s0: State = (x0, 0, 0)
    sequential = {run(["P"] * m + ["Q"] * n, programs, s0)[X],
                  run(["Q"] * n + ["P"] * m, programs, s0)[X]}
    outcomes: Counter[int] = Counter()
    example: dict[int, list[str]] = {}
    for path in interleavings(m, n):
        x = run(path, programs, s0)[X]
        outcomes[x] += 1
        example.setdefault(x, path)
        if m == n == 3:
            # Theorem of note 03: a sequential result iff the path passes a corner.
            assert (x in sequential) == passes_corner(path, m, n)

    print(f"\n{title}")
    print(f"  interleavings: {sum(outcomes.values())} = C({m + n}, {m})")
    print(f"  sequential results: {sorted(sequential)}")
    for value in sorted(outcomes):
        count = outcomes[value]
        noun = "interleaving" if count == 1 else "interleavings"
        mark = "" if value in sequential else "   ← no sequential order produces this"
        print(f"  final {value}: {count:>2} {noun}{mark}")
    for value in sorted(outcomes):
        if value not in sequential:
            print(f"  a path reaching {value}: {' · '.join(step_names(example[value], programs))}")
            print(draw(example[value], m, n))


def growth_table() -> None:
    print("\nInterleavings of k processes with n steps each: (k·n)! / (n!)^k")
    print(f"  {'n':>3} {'k = 2':>16} {'Stirling 4^n/√(πn)':>20} {'k = 3':>40}")
    for n in (1, 3, 5, 10, 20):
        two = comb(2 * n, n)
        approx = 4 ** n / sqrt(pi * n)
        three = factorial(3 * n) // factorial(n) ** 3
        print(f"  {n:>3} {two:>16,} {approx:>20,.0f} {three:>40,}")


if __name__ == "__main__":
    inc = lambda v: v + 1
    dbl = lambda v: 2 * v

    p_steps = split_assignment("P", inc)
    q_steps = split_assignment("Q", inc)

    s = (5, 0, 0)
    print(f"E_P ∘ C_P ∘ L_P applied to {s} = {compose(p_steps, s)}   (x became f(x))\n")
    check_lemma(p_steps, q_steps)

    report("Both processes run x = x + 1, starting at 0:",
           {"P": p_steps, "Q": q_steps}, 0)

    report("Exercise: P runs x = x + 1, Q runs x = 2 * x, starting at 1:",
           {"P": split_assignment("P", inc), "Q": split_assignment("Q", dbl)}, 1)

    report("Same exercise with atomic assignments:",
           {"P": atomic_assignment("P", inc), "Q": atomic_assignment("Q", dbl)}, 1)

    growth_table()
