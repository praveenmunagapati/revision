#!/usr/bin/env python3
"""LEVEL 8 MATHEMATICS PLAY LAB (AGES 18–22: BACHELOR'S DEGREE IN MATHEMATICS).

An interactive, standard-library-only Python laboratory bridging school
calculation and university-level proof, abstraction, and rigor across:
1. Mathematical logic, quantifiers, mappings, and proof
2. Real analysis: sequences, epsilon-N convergence, and Darboux/Riemann sums
3. Abstract algebra: groups, subgroups, permutation groups, and finite fields
4. Linear algebra: RREF, rank-nullity, Gram-Schmidt, and eigenvalues
5. Discrete mathematics: graph algorithms, bipartiteness, and recurrences
6. Differential equations: RK4 integration of ODEs and dynamical systems
7. Complex analysis: Cauchy-Riemann checks and analytic mappings
8. Number theory: Euler's totient, modular inverses, and Fermat's Little Theorem
9. Probability theory: Law of Large Numbers and Central Limit Theorem
10. Numerical methods: bisection and Newton-Raphson root finding
11. Mathematical modelling: Lotka-Volterra / SIR dynamical systems
12. Differential geometry and degree capstone challenge

Run:
    python level8_age18_22_math_lab.py            # interactive menu
    python level8_age18_22_math_lab.py --all      # print all lesson demos
    python level8_age18_22_math_lab.py --lesson 4 # print one lesson demo
    python level8_age18_22_math_lab.py --self-test
"""

from __future__ import annotations

import argparse
import cmath
from collections import deque
import itertools
import math
import random
import statistics
import sys
from typing import Callable, Sequence, TypeVar


T = TypeVar("T")
TITLE = "LEVEL 8 | BACHELOR'S MATHEMATICS LAB | AGES 18-22"
DIVIDER = "=" * 74


def heading(text: str) -> None:
    """Print a section banner."""
    print(f"\n{DIVIDER}\n{text.upper()}\n{DIVIDER}")


def prompt_number(
    prompt: str,
    default: int | float,
    parser: Callable[[str], int | float],
    minimum: float | None = None,
    maximum: float | None = None,
) -> int | float:
    """Read a numeric input with default fallback and optional bounds."""
    try:
        raw = input(prompt).strip()
    except EOFError:
        return default
    if not raw:
        return default
    try:
        value = parser(raw)
    except ValueError:
        print(f"Invalid input; using default {default}.")
        return default
    if minimum is not None and value < minimum:
        print(f"Value must be >= {minimum}; using default {default}.")
        return default
    if maximum is not None and value > maximum:
        print(f"Value must be <= {maximum}; using default {default}.")
        return default
    return value


def get_int(
    prompt: str,
    default: int,
    minimum: int | None = None,
    maximum: int | None = None,
) -> int:
    """Read an integer from standard input, falling back to default."""
    return int(prompt_number(prompt, default, int, minimum, maximum))


def get_float(
    prompt: str,
    default: float,
    minimum: float | None = None,
    maximum: float | None = None,
) -> float:
    """Read a float from standard input, falling back to default."""
    return float(prompt_number(prompt, default, float, minimum, maximum))


def pause() -> None:
    """Wait for the user to press Enter in interactive mode."""
    try:
        input("\nPress Enter to return to the menu...")
    except (EOFError, KeyboardInterrupt):
        print()


# ---------------------------------------------------------------------------
# PURE MATHEMATICAL HELPERS (IMPORTABLE BY THE WORKBOOK & TESTS)
# ---------------------------------------------------------------------------


def is_tautology(expr: Callable[..., bool], n_vars: int) -> bool:
    """Return True if a Boolean formula is True under all 2^n_vars assignments."""
    return all(expr(*vals) for vals in itertools.product((False, True), repeat=n_vars))


def classify_mapping(
    domain: Sequence[object], codomain: Sequence[object], mapping: dict[object, object]
) -> dict[str, bool]:
    """Check whether a finite function f: domain -> codomain is injective/surjective/bijective."""
    if set(mapping.keys()) != set(domain):
        raise ValueError("Mapping must be defined on every element of domain")
    if not set(mapping.values()).issubset(set(codomain)):
        raise ValueError("Mapping produces value outside codomain")
    images = [mapping[x] for x in domain]
    injective = len(set(images)) == len(domain)
    surjective = set(images) == set(codomain)
    return {
        "injective": injective,
        "surjective": surjective,
        "bijective": injective and surjective,
    }


def epsilon_n_tail_index(
    seq_fn: Callable[[int], float], limit: float, epsilon: float, max_n: int = 2000
) -> int | None:
    """Find earliest N <= max_n such that |seq_fn(n) - limit| < epsilon for all N <= n <= max_n."""
    if epsilon <= 0:
        raise ValueError("epsilon must be positive")
    errors = [abs(seq_fn(n) - limit) < epsilon for n in range(1, max_n + 1)]
    if not errors or not errors[-1]:
        return None
    idx = len(errors)
    while idx > 0 and errors[idx - 1]:
        idx -= 1
    return idx + 1


def riemann_darboux_sums(
    f: Callable[[float], float], a: float, b: float, n: int, grid_per_cell: int = 20
) -> tuple[float, float]:
    """Approximate lower and upper Darboux sums of f on [a, b] over n subintervals."""
    if n <= 0 or b <= a:
        raise ValueError("Require n > 0 and b > a")
    width = (b - a) / n
    lower = 0.0
    upper = 0.0
    for i in range(n):
        left = a + i * width
        samples = [f(left + (k / grid_per_cell) * width) for k in range(grid_per_cell + 1)]
        lower += min(samples) * width
        upper += max(samples) * width
    return lower, upper


def is_finite_group(elements: Sequence[T], op: Callable[[T, T], T]) -> tuple[bool, T | None]:
    """Verify closure, associativity, identity, and inverses for a finite magma (G, op)."""
    elem_set = set(elements)
    if len(elem_set) != len(elements) or not elements:
        return False, None
    # Closure
    for a in elements:
        for b in elements:
            if op(a, b) not in elem_set:
                return False, None
    # Associativity
    for a in elements:
        for b in elements:
            for c in elements:
                if op(op(a, b), c) != op(a, op(b, c)):
                    return False, None
    # Identity
    identity = None
    for e in elements:
        if all(op(e, a) == a and op(a, e) == a for a in elements):
            identity = e
            break
    if identity is None:
        return False, None
    # Inverses
    for a in elements:
        if not any(op(a, b) == identity and op(b, a) == identity for b in elements):
            return False, None
    return True, identity


def element_order(g: T, identity: T, op: Callable[[T, T], T], max_steps: int = 1000) -> int:
    """Compute the smallest positive integer k such that g^k == identity."""
    cur = g
    for k in range(1, max_steps + 1):
        if cur == identity:
            return k
        cur = op(cur, g)
    raise ValueError("Element order exceeded max_steps")


def zn_inverse(a: int, n: int) -> int | None:
    """Compute multiplicative inverse of a mod n via extended Euclid, or None if gcd != 1."""
    if n <= 1:
        raise ValueError("Modulus n must be > 1")
    t, new_t = 0, 1
    r, new_r = n, a % n
    while new_r != 0:
        q = r // new_r
        t, new_t = new_t, t - q * new_t
        r, new_r = new_r, r - q * new_r
    if r != 1:
        return None
    return t % n


def rref(matrix: Sequence[Sequence[float]], tol: float = 1e-10) -> tuple[list[list[float]], list[int]]:
    """Compute Reduced Row Echelon Form (RREF) and pivot column indices without mutating input."""
    if not matrix or not matrix[0]:
        raise ValueError("Matrix must be non-empty")
    m = [[float(v) for v in row] for row in matrix]
    rows, cols = len(m), len(m[0])
    pivots: list[int] = []
    r = 0
    for c in range(cols):
        if r >= rows:
            break
        pivot_row = max(range(r, rows), key=lambda idx: abs(m[idx][c]))
        if abs(m[pivot_row][c]) <= tol:
            continue
        m[r], m[pivot_row] = m[pivot_row], m[r]
        scale = m[r][c]
        m[r] = [v / scale for v in m[r]]
        for i in range(rows):
            if i != r and abs(m[i][c]) > tol:
                factor = m[i][c]
                m[i] = [m[i][j] - factor * m[r][j] for j in range(cols)]
        pivots.append(c)
        r += 1
    cleaned = [[0.0 if abs(v) <= tol else v for v in row] for row in m]
    return cleaned, pivots


def gram_schmidt(vectors: Sequence[Sequence[float]], tol: float = 1e-10) -> list[list[float]]:
    """Return an orthonormal basis for the span of the given vectors."""
    basis: list[list[float]] = []
    for vec in vectors:
        w = [float(x) for x in vec]
        for q in basis:
            proj = sum(wi * qi for wi, qi in zip(w, q))
            w = [wi - proj * qi for wi, qi in zip(w, q)]
        norm = math.sqrt(sum(x * x for x in w))
        if norm > tol:
            basis.append([x / norm for x in w])
    return basis


def eigenvalues_2x2(m: Sequence[Sequence[float]]) -> tuple[complex | float, complex | float]:
    """Compute eigenvalues of a 2x2 matrix from trace and determinant."""
    tr = m[0][0] + m[1][1]
    det = m[0][0] * m[1][1] - m[0][1] * m[1][0]
    disc = tr * tr - 4.0 * det
    if disc >= 0:
        s = math.sqrt(disc)
        return ((tr - s) / 2.0, (tr + s) / 2.0)
    s = math.sqrt(-disc)
    return (complex(tr / 2.0, -s / 2.0), complex(tr / 2.0, s / 2.0))


def bfs_distances(adj: dict[T, Sequence[T]], start: T) -> dict[T, int]:
    """Compute shortest unweighted path distances from start in a graph."""
    dist: dict[T, int] = {start: 0}
    queue: deque[T] = deque([start])
    while queue:
        u = queue.popleft()
        for v in adj.get(u, ()):
            if v not in dist:
                dist[v] = dist[u] + 1
                queue.append(v)
    return dist


def is_bipartite(adj: dict[T, Sequence[T]]) -> bool:
    """Determine whether an undirected graph is 2-colorable (bipartite)."""
    color: dict[T, int] = {}
    for start in adj:
        if start in color:
            continue
        color[start] = 0
        queue: deque[T] = deque([start])
        while queue:
            u = queue.popleft()
            for v in adj[u]:
                if v not in color:
                    color[v] = 1 - color[u]
                    queue.append(v)
                elif color[v] == color[u]:
                    return False
    return True


def rk4_step(
    deriv: Callable[[float, Sequence[float]], Sequence[float]],
    t: float,
    y: Sequence[float],
    h: float,
) -> list[float]:
    """Advance an ODE system y' = deriv(t, y) by one step h using 4th-order Runge-Kutta."""
    k1 = deriv(t, y)
    k2 = deriv(t + 0.5 * h, [yi + 0.5 * h * ki for yi, ki in zip(y, k1)])
    k3 = deriv(t + 0.5 * h, [yi + 0.5 * h * ki for yi, ki in zip(y, k2)])
    k4 = deriv(t + h, [yi + h * ki for yi, ki in zip(y, k3)])
    return [
        yi + (h / 6.0) * (a + 2.0 * b + 2.0 * c + d)
        for yi, a, b, c, d in zip(y, k1, k2, k3, k4)
    ]


def simulate_ode(
    deriv: Callable[[float, Sequence[float]], Sequence[float]],
    t0: float,
    y0: Sequence[float],
    h: float,
    steps: int,
) -> list[tuple[float, list[float]]]:
    """Integrate y' = deriv(t, y) for `steps` RK4 steps starting at (t0, y0)."""
    if steps < 0:
        raise ValueError("steps must be non-negative")
    t = t0
    y = [float(v) for v in y0]
    history: list[tuple[float, list[float]]] = [(t, list(y))]
    for _ in range(steps):
        y = rk4_step(deriv, t, y, h)
        t += h
        history.append((t, list(y)))
    return history


def euler_totient(n: int) -> int:
    """Compute Euler's totient phi(n) via prime factorisation."""
    if n <= 0:
        raise ValueError("n must be positive")
    result = n
    rem = n
    p = 2
    while p * p <= rem:
        if rem % p == 0:
            while rem % p == 0:
                rem //= p
            result -= result // p
        p += 1
    if rem > 1:
        result -= result // rem
    return result


def bisection_root(
    f: Callable[[float], float], a: float, b: float, tol: float = 1e-10, max_iter: int = 100
) -> float:
    """Find a root of continuous f on bracket [a, b] where f(a)*f(b) <= 0."""
    fa, fb = f(a), f(b)
    if fa == 0:
        return a
    if fb == 0:
        return b
    if fa * fb > 0:
        raise ValueError("f(a) and f(b) must have opposite signs")
    lo, hi = a, b
    for _ in range(max_iter):
        mid = 0.5 * (lo + hi)
        fm = f(mid)
        if abs(fm) <= tol or 0.5 * (hi - lo) <= tol:
            return mid
        if fa * fm < 0:
            hi = mid
        else:
            lo, fa = mid, fm
    return 0.5 * (lo + hi)


def newton_raphson(
    f: Callable[[float], float],
    df: Callable[[float], float],
    x0: float,
    tol: float = 1e-12,
    max_iter: int = 50,
) -> float:
    """Find a root starting at x0 using Newton-Raphson iteration."""
    x = float(x0)
    for _ in range(max_iter):
        fx = f(x)
        if abs(fx) <= tol:
            return x
        dfx = df(x)
        if abs(dfx) <= 1e-14:
            raise ValueError("Zero derivative encountered during Newton-Raphson")
        x -= fx / dfx
    return x


def curve_curvature_2d(
    x_fn: Callable[[float], float], y_fn: Callable[[float], float], t: float, h: float = 1e-4
) -> float:
    """Approximate planar curvature kappa(t) = |x'y'' - y'x''| / (x'^2 + y'^2)^(3/2)."""
    xp = (x_fn(t + h) - x_fn(t - h)) / (2.0 * h)
    yp = (y_fn(t + h) - y_fn(t - h)) / (2.0 * h)
    xpp = (x_fn(t + h) - 2.0 * x_fn(t) + x_fn(t - h)) / (h * h)
    ypp = (y_fn(t + h) - 2.0 * y_fn(t) + y_fn(t - h)) / (h * h)
    denom = (xp * xp + yp * yp) ** 1.5
    if denom == 0:
        raise ValueError("Zero speed at t")
    return abs(xp * ypp - yp * xpp) / denom


def ring_zero_divisors(n: int) -> list[tuple[int, int]]:
    """Return all nonzero pairs (a, b) with a <= b in Z_n such that (a * b) % n == 0."""
    if n <= 1:
        raise ValueError("Modulus n must be > 1")
    return [
        (a, b)
        for a in range(1, n)
        for b in range(a, n)
        if (a * b) % n == 0
    ]


def kruskal_mst(
    n_vertices: int, weighted_edges: Sequence[tuple[float, int, int]]
) -> tuple[float, list[tuple[float, int, int]]]:
    """Compute a Minimum Spanning Tree via Kruskal's algorithm."""
    if n_vertices <= 0:
        raise ValueError("n_vertices must be positive")
    parent = list(range(n_vertices))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    total_weight = 0.0
    mst: list[tuple[float, int, int]] = []
    for w, u, v in sorted(weighted_edges):
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[rv] = ru
            mst.append((w, u, v))
            total_weight += w
    return total_weight, mst


def one_sample_z_test(sample: Sequence[float], mu0: float) -> dict[str, float]:
    """Compute sample mean, 95% CI bounds, z-statistic, and two-sided p-value (using sample std)."""
    if len(sample) < 2:
        raise ValueError("Need at least two observations")
    n = len(sample)
    mean = statistics.mean(sample)
    se = statistics.stdev(sample) / math.sqrt(n)
    margin = 1.96 * se
    z = (mean - mu0) / se if se > 0 else 0.0
    p_value = math.erfc(abs(z) / math.sqrt(2.0))
    return {
        "mean": mean,
        "ci_low": mean - margin,
        "ci_high": mean + margin,
        "z": z,
        "p_value": p_value,
    }


# ---------------------------------------------------------------------------
# INTERACTIVE & DEMO LESSONS
# ---------------------------------------------------------------------------


def lesson_logic_and_proof(demo: bool = False) -> None:
    heading("1. Mathematical Logic, Quantifiers, Mappings & Proof")
    # De Morgan's Law tautology check: not (P and Q) <-> ((not P) or (not Q))
    demorgan = is_tautology(lambda p, q: (not (p and q)) == ((not p) or (not q)), 2)
    contrapositive = is_tautology(lambda p, q: ((not p) or q) == ((not (not q)) or (not p)), 2)
    print("De Morgan's Law is a tautology:", demorgan)
    print("(P -> Q) <-> (~Q -> ~P) is a tautology:", contrapositive)

    # Bijection check on Z_5: f(x) = (2x + 1) mod 5
    dom = [0, 1, 2, 3, 4]
    f_map = {x: (2 * x + 1) % 5 for x in dom}
    print(f"Mapping f(x) = (2x + 1) mod 5 on Z_5: {classify_mapping(dom, dom, f_map)}")

    n_max = 25 if demo else get_int("\nProve 1+3+...+(2n-1) = n^2 empirically up to n [25]: ", 25, 1, 200)
    ok = all(sum(2 * k - 1 for k in range(1, n + 1)) == n * n for n in range(1, n_max + 1))
    print(f"Base case n=1 (1 = 1^2) + inductive step n^2 + (2n+1) = (n+1)^2; verified 1..{n_max}: {ok}")


def lesson_real_analysis(demo: bool = False) -> None:
    heading("2. Real Analysis: Convergence & Darboux Integration")
    eps = 0.01 if demo else get_float("Tolerance epsilon for a_n = 1 / n -> 0 [0.01]: ", 0.01, 1e-4, 1.0)
    n_idx = epsilon_n_tail_index(lambda n: 1.0 / n, limit=0.0, epsilon=eps, max_n=20_000)
    print(f"For a_n = 1/n and epsilon = {eps}: earliest tail index N = {n_idx} (Archimedean threshold ceil(1/eps)+1)")

    # Lower & upper Darboux sums for f(x) = x^2 on [0, 1] -> exact 1/3
    print("\nDarboux sums for f(x) = x^2 on [0, 1] (exact = 0.333333):")
    for n in [4, 20, 100]:
        lo, hi = riemann_darboux_sums(lambda x: x * x, 0.0, 1.0, n)
        print(f"  n={n:3d} -> Lower={lo:.6f}, Upper={hi:.6f}, Gap U - L = {hi - lo:.6f}")


def lesson_abstract_algebra(demo: bool = False) -> None:
    heading("3. Abstract Algebra: Groups, Subgroups & Finite Fields")
    # Symmetric group S_3 of permutations of (0, 1, 2)
    s3 = list(itertools.permutations((0, 1, 2)))
    compose_perm = lambda p, q: tuple(p[q[i]] for i in range(3))
    is_grp, ident = is_finite_group(s3, compose_perm)
    print(f"Permutation group S_3: order = {len(s3)}, group axioms hold = {is_grp}, identity = {ident}")
    a, b = (1, 0, 2), (1, 2, 0)
    print(f"Non-abelian witness: a*b = {compose_perm(a, b)} != b*a = {compose_perm(b, a)}")
    if ident is not None:
        print(f"Element orders (Lagrange divisors of 6): a has order {element_order(a, ident, compose_perm)}, b has order {element_order(b, ident, compose_perm)}")

    mod = 7 if demo else get_int("\nInspect multiplicative inverses in Z_n, n [7]: ", 7, 2, 29)
    invs = {x: zn_inverse(x, mod) for x in range(1, mod)}
    is_field = all(v is not None for v in invs.values())
    print(f"Z_{mod} inverses: {invs} -> Field? {is_field}")
    print(f"Ring Z_6 zero divisors (a*b == 0 mod 6): {ring_zero_divisors(6)}")


def lesson_linear_algebra(demo: bool = False) -> None:
    heading("4. Linear Algebra: RREF, Rank-Nullity, Gram-Schmidt & Eigenvalues")
    matrix = [[1, 2, -1, 3], [2, 4, 1, 9], [-1, -2, 2, -1]]
    reduced, pivots = rref(matrix)
    rank = len(pivots)
    nullity = 4 - rank  # 4 columns in coefficient/augmented demo -> treat 3x4 linear map R^4 -> R^3
    print(f"3x4 matrix rank = {rank}, nullity = {nullity} (rank + nullity = {rank + nullity})")
    print("RREF:", [[round(v, 4) for v in row] for row in reduced])

    # Gram-Schmidt on two vectors in R^3
    basis = gram_schmidt([[1, 1, 0], [1, 0, 1]])
    print("\nGram-Schmidt orthonormal basis:", [[round(v, 4) for v in vec] for vec in basis])
    dot_01 = sum(x * y for x, y in zip(basis[0], basis[1]))
    print(f"Orthogonality check q0 . q1 = {dot_01:.2e}")

    a_val = 4.0 if demo else get_float("\n2x2 symmetric matrix [[a, 1], [1, 3]] -> a [4]: ", 4.0)
    m2 = [[a_val, 1.0], [1.0, 3.0]]
    print(f"Eigenvalues of {m2}: {eigenvalues_2x2(m2)}")


def lesson_discrete_mathematics(demo: bool = False) -> None:
    heading("5. Discrete Mathematics: Graphs, Bipartiteness & Recurrences")
    adj = {
        "A": ["B", "C"],
        "B": ["A", "D"],
        "C": ["A", "D"],
        "D": ["B", "C", "E"],
        "E": ["D"],
    }
    print("BFS shortest distances from A:", bfs_distances(adj, "A"))
    print("Graph is bipartite (2-colorable):", is_bipartite(adj))

    # Linear recurrence F_n = F_{n-1} + F_{n-2} vs Binet's closed form
    n = 12 if demo else get_int("\nCompare recurrence vs Binet formula at n [12]: ", 12, 0, 40)
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    phi = (1.0 + math.sqrt(5.0)) / 2.0
    psi = (1.0 - math.sqrt(5.0)) / 2.0
    binet = round((phi ** n - psi ** n) / math.sqrt(5.0))
    print(f"F_{n}: recurrence = {a}, Binet formula = {binet}")
    mst_w, mst_edges = kruskal_mst(4, [(1.0, 0, 1), (4.0, 0, 2), (2.0, 1, 2), (3.0, 2, 3), (5.0, 1, 3)])
    print(f"Kruskal MST on 4-node weighted graph: weight = {mst_w:g}, edges = {mst_edges}")


def lesson_differential_equations(demo: bool = False) -> None:
    heading("6. Differential Equations: Harmonic Oscillator via RK4")
    print("System: y'' = -y  written as  y_0' = y_1,  y_1' = -y_0, with y(0)=1, y'(0)=0.")
    print("Exact solution: y(t) = cos(t), conserving energy E = 0.5*(y^2 + y'^2) = 0.5.")
    steps = 100 if demo else get_int("Number of RK4 steps to t = 2*pi [100]: ", 100, 10, 2000)
    h = (2.0 * math.pi) / steps
    traj = simulate_ode(lambda t, y: [y[1], -y[0]], 0.0, [1.0, 0.0], h, steps)
    t_end, y_end = traj[-1]
    energy = 0.5 * (y_end[0] ** 2 + y_end[1] ** 2)
    print(f"At t = {t_end:.4f}: numerical y = {y_end[0]:.8f} (exact cos(2pi) = 1.0), energy = {energy:.8f}")


def lesson_complex_analysis(demo: bool = False) -> None:
    heading("7. Complex Analysis: Cauchy-Riemann Equations")
    print("For f(z) = u(x,y) + i v(x,y) to be complex-differentiable (analytic),")
    print("it must satisfy Cauchy-Riemann: du/dx = dv/dy  and  du/dy = -dv/dx.")
    x0 = 2.0 if demo else get_float("Test at point x [2]: ", 2.0)
    y0 = 3.0 if demo else get_float("Test at point y [3]: ", 3.0)
    h = 1e-6
    f = lambda z: z * z  # analytic: (x^2 - y^2) + i(2xy)
    u = lambda x, y: f(complex(x, y)).real
    v = lambda x, y: f(complex(x, y)).imag
    du_dx = (u(x0 + h, y0) - u(x0 - h, y0)) / (2 * h)
    dv_dy = (v(x0, y0 + h) - v(x0, y0 - h)) / (2 * h)
    du_dy = (u(x0, y0 + h) - u(x0, y0 - h)) / (2 * h)
    dv_dx = (v(x0 + h, y0) - v(x0 - h, y0)) / (2 * h)
    print(f"f(z) = z^2 at ({x0:g}, {y0:g}):")
    print(f"  du/dx = {du_dx:.6f}, dv/dy = {dv_dy:.6f}")
    print(f"  du/dy = {du_dy:.6f}, -dv/dx = {-dv_dx:.6f}")


def lesson_number_theory(demo: bool = False) -> None:
    heading("8. Number Theory: Euler's Totient & Fermat's Little Theorem")
    n = 15 if demo else get_int("Compute Euler totient phi(n) for n [15]: ", 15, 2, 10000)
    phi_n = euler_totient(n)
    coprimes = [k for k in range(1, n) if math.gcd(k, n) == 1]
    print(f"phi({n}) = {phi_n} (coprimes <= {n}: {coprimes[:12]}{'...' if len(coprimes) > 12 else ''})")
    if coprimes:
        a = coprimes[1] if len(coprimes) > 1 else coprimes[0]
        print(f"Euler's theorem check: {a}^{phi_n} mod {n} = {pow(a, phi_n, n)} (always 1!)")


def lesson_probability_clt(demo: bool = False) -> None:
    heading("9. Probability Theory: Central Limit Theorem")
    print("Sample means of n i.i.d. Uniform(0, 1) draws approach a Normal bell curve")
    print("with mean 0.5 and standard error sigma / sqrt(n) = (1/sqrt(12)) / sqrt(n).")
    sample_size = 30 if demo else get_int("Sample size n [30]: ", 30, 1, 200)
    rng = random.Random(2026)
    means = [sum(rng.random() for _ in range(sample_size)) / sample_size for _ in range(1000)]
    theo_se = (1.0 / math.sqrt(12.0)) / math.sqrt(sample_size)
    print(f"1000 sample means (n={sample_size}):")
    print(f"  Empirical mean = {statistics.mean(means):.4f} (theory 0.5000)")
    print(f"  Empirical SE   = {statistics.pstdev(means):.4f} (theory {theo_se:.4f})")
    inf = one_sample_z_test(means[:40], mu0=0.5)
    print(f"Statistical inference (40 means vs H0: mu=0.5): 95% CI=[{inf['ci_low']:.4f}, {inf['ci_high']:.4f}], p={inf['p_value']:.4f}")


def lesson_numerical_methods(demo: bool = False) -> None:
    heading("10. Numerical Methods: Bisection vs Newton-Raphson")
    print("Solving x^3 - 2 = 0 (exact root cbrt(2) = 1.259921049895):")
    f = lambda x: x ** 3 - 2.0
    df = lambda x: 3.0 * x * x
    root_bi = bisection_root(f, 1.0, 2.0, tol=1e-10)
    x0 = 1.5 if demo else get_float("Initial guess x0 for Newton-Raphson [1.5]: ", 1.5, 0.2, 5.0)
    root_nr = newton_raphson(f, df, x0, tol=1e-12)
    print(f"  Bisection root      = {root_bi:.12f}")
    print(f"  Newton-Raphson root = {root_nr:.12f}")


def lesson_modelling(demo: bool = False) -> None:
    heading("11. Mathematical Modelling: SIR Epidemic Dynamics")
    print("Susceptible-Infected-Recovered (SIR) ODE model:")
    print("  dS/dt = -beta*S*I,  dI/dt = beta*S*I - gamma*I,  dR/dt = gamma*I")
    beta = 0.45 if demo else get_float("Infection rate beta [0.45]: ", 0.45, 0.01, 2.0)
    gamma = 0.15
    sir_deriv = lambda t, y: [-beta * y[0] * y[1], beta * y[0] * y[1] - gamma * y[1], gamma * y[1]]
    traj = simulate_ode(sir_deriv, 0.0, [0.99, 0.01, 0.0], h=0.5, steps=80)
    peak_t, peak_y = max(traj, key=lambda item: item[1][1])
    end_t, end_y = traj[-1]
    print(f"R0 = beta/gamma = {beta/gamma:.2f}")
    print(f"Peak infected I = {peak_y[1]:.3f} at t = {peak_t:.1f} days")
    print(f"Final state (t={end_t:.0f}d): S={end_y[0]:.3f}, I={end_y[1]:.3f}, R={end_y[2]:.3f}, sum={sum(end_y):.6f}")


def lesson_geometry_and_capstone(demo: bool = False) -> None:
    heading("12. Differential Geometry & Bachelor's Capstone")
    radius = 3.0 if demo else get_float("Circle radius R [3]: ", 3.0, 0.1, 100.0)
    kappa = curve_curvature_2d(lambda t: radius * math.cos(t), lambda t: radius * math.sin(t), t=0.7)
    print(f"Circle of radius R = {radius:g}: numerical curvature kappa = {kappa:.6f} (exact 1/R = {1/radius:.6f})")

    questions = [
        ("If a finite group has order 12, can it have a subgroup of order 5?", "no", "Lagrange's theorem: subgroup order must divide 12."),
        ("Value of Euler totient phi(7)?", "6", "7 is prime, so 1..6 are all coprime to 7."),
        ("If rank of a 3x5 matrix is 3, what is its nullity?", "2", "Rank-Nullity theorem: 3 + nullity = 5."),
        ("Exact curvature kappa of a circle of radius 4?", "1/4", "Curvature kappa = 1/R = 1/4."),
        ("What condition must |r| satisfy for sum r^n to converge?", "|r|<1", "Geometric series converges iff |r| < 1."),
    ]
    print("\nBachelor's Capstone Review:")
    if demo:
        for i, (q, ans, why) in enumerate(questions, 1):
            print(f"Q{i}. {q} -> {ans} ({why})")
        return

    score = 0
    for i, (q, ans, why) in enumerate(questions, 1):
        try:
            resp = input(f"\nQ{i}. {q} ").strip().lower().replace(" ", "")
        except EOFError:
            resp = ""
        if resp == ans:
            print("Correct!", why)
            score += 1
        else:
            print(f"Answer: {ans}. {why}")
    print(f"\nCapstone score: {score}/{len(questions)}")


def lesson_catalog() -> list[tuple[str, Callable[[bool], None]]]:
    return [
        ("Mathematical logic, quantifiers & mappings", lesson_logic_and_proof),
        ("Real analysis: convergence & Darboux sums", lesson_real_analysis),
        ("Abstract algebra: groups & finite fields", lesson_abstract_algebra),
        ("Linear algebra: RREF, Gram-Schmidt & eigenvalues", lesson_linear_algebra),
        ("Discrete math: BFS, bipartiteness & recurrences", lesson_discrete_mathematics),
        ("Differential equations: RK4 oscillator", lesson_differential_equations),
        ("Complex analysis: Cauchy-Riemann check", lesson_complex_analysis),
        ("Number theory: totient & Euler's theorem", lesson_number_theory),
        ("Probability theory: Central Limit Theorem", lesson_probability_clt),
        ("Numerical methods: bisection & Newton-Raphson", lesson_numerical_methods),
        ("Mathematical modelling: SIR dynamics", lesson_modelling),
        ("Differential geometry & Bachelor's capstone", lesson_geometry_and_capstone),
    ]


def run_all_lessons() -> None:
    """Print demonstrations for all 12 lessons."""
    for _, func in lesson_catalog():
        func(True)


def run_self_tests() -> bool:
    """Verify core Level 8 mathematical helpers."""
    s3 = list(itertools.permutations((0, 1, 2)))
    compose_perm = lambda p, q: tuple(p[q[i]] for i in range(3))
    grp_ok, ident = is_finite_group(s3, compose_perm)
    lo, hi = riemann_darboux_sums(lambda x: x * x, 0.0, 1.0, 50)
    reduced, pivots = rref([[1, 2, 3], [2, 4, 6]])
    basis = gram_schmidt([[1, 1, 0], [1, 0, 1]])
    checks = [
        (is_tautology(lambda p, q: (not (p and q)) == ((not p) or (not q)), 2), "is_tautology"),
        (classify_mapping([0, 1, 2], [0, 1, 2], {0: 1, 1: 2, 2: 0})["bijective"], "classify_mapping"),
        (epsilon_n_tail_index(lambda n: 1.0 / n, 0.0, 0.1, 200) == 11, "epsilon_n_tail_index"),
        (lo <= 1.0 / 3.0 <= hi and (hi - lo) < 0.03, "riemann_darboux_sums"),
        (grp_ok and ident == (0, 1, 2) and element_order((1, 2, 0), ident, compose_perm) == 3, "finite_group"),
        (zn_inverse(3, 7) == 5 and zn_inverse(2, 6) is None, "zn_inverse"),
        (pivots == [0] and math.isclose(reduced[1][0], 0.0), "rref"),
        (len(basis) == 2 and abs(sum(x * y for x, y in zip(basis[0], basis[1]))) < 1e-10, "gram_schmidt"),
        (eigenvalues_2x2([[2, 0], [0, 5]]) == (2.0, 5.0), "eigenvalues_2x2"),
        (bfs_distances({"A": ["B"], "B": ["C"], "C": []}, "A")["C"] == 2 and is_bipartite({0: [1], 1: [0]}), "graphs"),
        (euler_totient(15) == 8, "euler_totient"),
        (math.isclose(newton_raphson(lambda x: x * x - 2, lambda x: 2 * x, 1.5), math.sqrt(2), rel_tol=1e-10), "newton_raphson"),
        (math.isclose(curve_curvature_2d(math.cos, math.sin, 0.5), 1.0, rel_tol=1e-4), "curve_curvature_2d"),
        (ring_zero_divisors(6) == [(2, 3), (3, 4)], "ring_zero_divisors"),
        (kruskal_mst(4, [(1, 0, 1), (4, 0, 2), (2, 1, 2), (3, 2, 3)])[0] == 6.0, "kruskal_mst"),
        (one_sample_z_test([9.8, 10.1, 10.0, 10.2, 9.9], 10.0)["p_value"] > 0.05, "one_sample_z_test"),
    ]
    heading("SELF-TESTS")
    passed_all = True
    for ok, label in checks:
        print(f"{'PASS' if ok else 'FAIL'}  {label}")
        passed_all = passed_all and ok
    print("\nAll checks passed." if passed_all else "Some checks failed.")
    return passed_all


def interactive_menu() -> None:
    """Run the interactive terminal menu."""
    catalog = lesson_catalog()
    while True:
        heading(TITLE)
        print("Construct, test, and prove university mathematics (ages 18-22).\n")
        for idx, (name, _) in enumerate(catalog, 1):
            print(f"{idx:2}. {name}")
        print("13. Run all lesson demonstrations")
        print(" 0. Exit")

        choice = get_int("\nSelect a lesson: ", 0, minimum=0, maximum=13)
        if choice == 0:
            print("Continue onward to rigorous theory and research. Goodbye!")
            break
        if choice == 13:
            run_all_lessons()
            pause()
        else:
            catalog[choice - 1][1](False)
            pause()


def main(argv: Sequence[str] | None = None) -> int:
    """Entry point supporting CLI flags and interactive exploration."""
    parser = argparse.ArgumentParser(
        description="Bachelor's-level mathematics lab for ages 18-22 (standard library only)."
    )
    parser.add_argument("--all", action="store_true", help="run all lesson demonstrations")
    parser.add_argument("--lesson", type=int, choices=range(1, 13), help="run one lesson demo (1-12)")
    parser.add_argument("--self-test", action="store_true", help="verify mathematical helpers")
    args = parser.parse_args(argv)

    if args.self_test:
        return 0 if run_self_tests() else 1
    if args.all:
        run_all_lessons()
        return 0
    if args.lesson is not None:
        lesson_catalog()[args.lesson - 1][1](True)
        return 0
    interactive_menu()
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (KeyboardInterrupt, BrokenPipeError):
        print("\nSession ended.", file=sys.stderr)
        raise SystemExit(130)
