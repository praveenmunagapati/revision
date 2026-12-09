#!/usr/bin/env python3
"""LEVEL 9 MATHEMATICS PLAY LAB (AGES 22–24: MASTER'S DEGREE IN MATHEMATICS).

An interactive, standard-library-only Python laboratory bridging advanced
graduate theory and mathematical research exploration across:
1. Measure theory & Lebesgue integration
2. Functional analysis: Lp norms, Banach fixed points & Hilbert projections
3. Advanced algebra: Sylow subgroups & finite extension fields
4. Topology: finite topological spaces, Hausdorff separation & connectedness
5. Complex analysis: contour integration & the Residue Theorem
6. Number theory: Chinese Remainder Theorem, Pell's equation & prime density
7. Stochastic processes: Markov chains & Brownian variance scaling
8. Partial differential equations: 1D Heat equation (FTCS finite differences)
9. Differential geometry & manifolds: stereographic charts on S^2
10. Convexity & constrained optimisation: projected gradient descent
11. Research skills: reading papers, conjectures, lemmas & dissertation structure
12. Master's mathematical theory challenge

Run:
    python level9_age22_24_math_lab.py            # interactive menu
    python level9_age22_24_math_lab.py --all      # print all lesson demos
    python level9_age22_24_math_lab.py --lesson 5 # print one lesson demo
    python level9_age22_24_math_lab.py --self-test
"""

from __future__ import annotations

import argparse
import cmath
import math
import random
import statistics
import sys
from typing import Callable, Sequence, TypeVar


T = TypeVar("T")
TITLE = "LEVEL 9 | MASTER'S MATHEMATICS LAB | AGES 22-24"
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


def cantor_remaining_measure(steps: int) -> float:
    """Return total Lebesgue measure of the middle-thirds Cantor set after `steps` removals."""
    if steps < 0:
        raise ValueError("steps must be non-negative")
    return (2.0 / 3.0) ** steps


def lebesgue_simple_integral(values: Sequence[float], measures: Sequence[float]) -> float:
    """Compute Lebesgue integral sum_k a_k * mu(E_k) of a simple function."""
    if len(values) != len(measures):
        raise ValueError("values and measures must have equal length")
    if any(m < 0 for m in measures):
        raise ValueError("Measures must be non-negative")
    return sum(a * m for a, m in zip(values, measures))


def lp_norm(vec: Sequence[float], p: float | str) -> float:
    """Compute the l^p norm for p >= 1 or p == 'inf'."""
    if p == "inf":
        return max((abs(x) for x in vec), default=0.0)
    if isinstance(p, str):
        raise ValueError(f"Unsupported norm parameter: {p}")
    if p < 1.0:
        raise ValueError("Need p >= 1 for a valid norm")
    return sum(abs(x) ** p for x in vec) ** (1.0 / p)


def banach_fixed_point(
    contraction: Callable[[float], float], x0: float, tol: float = 1e-10, max_iter: int = 300
) -> tuple[float, int]:
    """Iterate x_{k+1} = T(x_k) until |x_{k+1} - x_k| <= tol."""
    x = float(x0)
    for k in range(1, max_iter + 1):
        nx = contraction(x)
        if abs(nx - x) <= tol:
            return nx, k
        x = nx
    return x, max_iter


def sylow_counts(order: int, prime: int) -> list[int]:
    """Return admissible Sylow p-subgroup counts n_p for a group of given order."""
    if order <= 0 or prime < 2:
        raise ValueError("Require order > 0 and prime >= 2")
    if any(prime % d == 0 for d in range(2, math.isqrt(prime) + 1)):
        raise ValueError("prime must be prime")
    m = order
    while m % prime == 0:
        m //= prime
    return [np for np in range(1, m + 1) if m % np == 0 and np % prime == 1]


def classify_topology(
    universe: set[T], open_sets: Sequence[frozenset[T]]
) -> dict[str, bool]:
    """Verify topology axioms on a finite set and check Hausdorff (T2) and connectedness."""
    topo = set(open_sets)
    u = frozenset(universe)
    has_bounds = frozenset() in topo and u in topo
    closed_union = all((a | b) in topo for a in topo for b in topo)
    closed_inter = all((a & b) in topo for a in topo for b in topo)
    valid = has_bounds and closed_union and closed_inter

    hausdorff = False
    connected = False
    if valid:
        elems = list(universe)
        hausdorff = all(
            any(a in u_set and b in v_set and not (u_set & v_set) for u_set in topo for v_set in topo)
            for i, a in enumerate(elems)
            for b in elems[i + 1 :]
        )
        # Connected iff no nontrivial open set has an open complement
        clopen = [s for s in topo if s and s != u and (u - s) in topo]
        connected = len(clopen) == 0

    return {
        "valid_topology": valid,
        "hausdorff": hausdorff,
        "connected": connected,
    }


def contour_residue(
    fn: Callable[[complex], complex], center: complex, radius: float, steps: int = 512
) -> complex:
    """Compute (1 / (2*pi*i)) * oint_{|z - center|=radius} fn(z) dz numerically."""
    if radius <= 0 or steps <= 0:
        raise ValueError("Require positive radius and steps")
    dt = (2.0 * math.pi) / steps
    total = 0j
    for k in range(steps):
        theta = (k + 0.5) * dt
        offset = cmath.rect(radius, theta)
        z = center + offset
        # (1 / (2*pi*i)) * dz = (1 / (2*pi)) * offset * dtheta
        total += fn(z) * offset * dt
    return total / (2.0 * math.pi)


def crt_solve(remainders: Sequence[int], moduli: Sequence[int]) -> tuple[int, int]:
    """Solve x == r_i (mod m_i) for pairwise coprime moduli using Chinese Remainder Theorem."""
    if len(remainders) != len(moduli) or not moduli:
        raise ValueError("Need non-empty equal-length remainders and moduli")
    total_mod = 1
    for m in moduli:
        if m <= 0:
            raise ValueError("Moduli must be positive")
        total_mod *= m
    for i in range(len(moduli)):
        for j in range(i + 1, len(moduli)):
            if math.gcd(moduli[i], moduli[j]) != 1:
                raise ValueError("Moduli must be pairwise coprime")
    x = 0
    for r, m in zip(remainders, moduli):
        mi = total_mod // m
        inv = pow(mi, -1, m)
        x += r * mi * inv
    return x % total_mod, total_mod


def pell_fundamental_solution(d: int) -> tuple[int, int]:
    """Find the fundamental integer solution (x, y) > 0 to x^2 - d*y^2 = 1."""
    if d <= 0:
        raise ValueError("d must be positive")
    a0 = math.isqrt(d)
    if a0 * a0 == d:
        raise ValueError("d must not be a perfect square")
    m, denom, a = 0, 1, a0
    p_prev, p = 1, a0
    q_prev, q = 0, 1
    while p * p - d * q * q != 1:
        m = denom * a - m
        denom = (d - m * m) // denom
        a = (a0 + m) // denom
        p_prev, p = p, a * p + p_prev
        q_prev, q = q, a * q + q_prev
    return p, q


def markov_stationary_power(
    transition: Sequence[Sequence[float]], steps: int = 200
) -> list[float]:
    """Approximate stationary distribution pi satisfying pi * P = pi via power iteration."""
    n = len(transition)
    if n == 0 or any(len(row) != n for row in transition):
        raise ValueError("Transition matrix must be square and non-empty")
    pi = [1.0 / n] * n
    for _ in range(steps):
        pi = [sum(pi[i] * transition[i][j] for i in range(n)) for j in range(n)]
    return pi


def heat_equation_1d_ftcs(
    u0: Sequence[float], alpha: float, dx: float, dt: float, steps: int
) -> list[float]:
    """Evolve 1D heat equation u_t = alpha * u_xx with homogeneous Dirichlet boundaries."""
    r = alpha * dt / (dx * dx)
    if r > 0.5:
        raise ValueError(f"Unstable FTCS ratio r={r:.3f} > 0.5; reduce dt")
    u = [float(v) for v in u0]
    u[0] = 0.0
    u[-1] = 0.0
    n = len(u)
    for _ in range(steps):
        nxt = [0.0] * n
        for i in range(1, n - 1):
            nxt[i] = u[i] + r * (u[i + 1] - 2.0 * u[i] + u[i - 1])
        u = nxt
    return u


def stereographic_to_plane(point: tuple[float, float, float]) -> tuple[float, float]:
    """Map unit-sphere point (x, y, z) != (0, 0, 1) stereographically onto R^2."""
    x, y, z = point
    if math.isclose(z, 1.0, abs_tol=1e-12):
        raise ValueError("North pole (0, 0, 1) is outside this chart")
    denom = 1.0 - z
    return (x / denom, y / denom)


def plane_to_sphere(u: float, v: float) -> tuple[float, float, float]:
    """Inverse stereographic chart R^2 -> S^2 \\ {(0, 0, 1)}."""
    s = u * u + v * v + 1.0
    return (2.0 * u / s, 2.0 * v / s, (u * u + v * v - 1.0) / s)


def project_box(vec: Sequence[float], low: float, high: float) -> list[float]:
    """Project a vector onto the convex box [low, high]^n."""
    return [min(high, max(low, x)) for x in vec]


def projected_gradient_descent(
    grad_fn: Callable[[Sequence[float]], Sequence[float]],
    proj_fn: Callable[[Sequence[float]], list[float]],
    x0: Sequence[float],
    lr: float = 0.1,
    steps: int = 100,
) -> list[float]:
    """Minimise convex f over a closed convex set via projected gradient descent."""
    x = proj_fn(list(x0))
    for _ in range(steps):
        grad = grad_fn(x)
        x = proj_fn([xi - lr * gi for xi, gi in zip(x, grad)])
    return x


def is_ring_ideal_zn(subset: set[int], n: int) -> bool:
    """Verify whether `subset` is a two-sided ideal of the ring Z_n."""
    if n <= 0 or not subset or 0 not in subset:
        return False
    add_closed = all((a - b) % n in subset for a in subset for b in subset)
    absorbs = all((r * a) % n in subset for r in range(n) for a in subset)
    return add_closed and absorbs


def conformal_angle_preservation(
    fn: Callable[[complex], complex], z0: complex, v1: complex, v2: complex, h: float = 1e-6
) -> tuple[float, float]:
    """Compare angle (degrees) between pushforward tangent directions under fn at z0."""
    w1 = (fn(z0 + h * v1) - fn(z0 - h * v1)) / (2.0 * h)
    w2 = (fn(z0 + h * v2) - fn(z0 - h * v2)) / (2.0 * h)
    if abs(w1) < 1e-12 or abs(w2) < 1e-12:
        raise ValueError("Conformal map check requires nonzero directional derivatives")
    ang_before = math.degrees(abs(cmath.phase(v2 / v1)))
    ang_after = math.degrees(abs(cmath.phase(w2 / w1)))
    return ang_before, ang_after


# ---------------------------------------------------------------------------
# INTERACTIVE & DEMO LESSONS
# ---------------------------------------------------------------------------


def lesson_measure_and_lebesgue(demo: bool = False) -> None:
    heading("1. Measure Theory & Lebesgue Integration")
    steps = 10 if demo else get_int("Cantor removal steps n [10]: ", 10, 0, 50)
    print(f"After {steps} steps, Cantor set measure = (2/3)^{steps} = {cantor_remaining_measure(steps):.6f} -> 0")
    print("Yet the Cantor set has uncountably many points (measure zero != empty!).")

    # Simple function integral: f(x) = 3 on [0, 2], f(x) = 5 on (2, 2.5], f(x) = 0 on countable rationals
    integral = lebesgue_simple_integral([3.0, 5.0, 1000.0], [2.0, 0.5, 0.0])
    print(f"Lebesgue integral ignoring measure-zero spike of 1000 on Q: {integral:g}")


def lesson_functional_analysis(demo: bool = False) -> None:
    heading("2. Functional Analysis: Norms, Banach & Hilbert Spaces")
    vec = [3.0, -4.0, 12.0]
    print(f"Vector x = {vec}:")
    print(f"  ||x||_1 = {lp_norm(vec, 1):.4f}, ||x||_2 = {lp_norm(vec, 2):.4f}, ||x||_inf = {lp_norm(vec, 'inf'):.4f}")

    # Banach Contraction Mapping Theorem: x = cos(x) / 2 is a contraction with Lip constant <= 1/2
    x0 = 0.0 if demo else get_float("Banach fixed-point start x0 for T(x) = 0.5*cos(x) [0]: ", 0.0)
    fp, iters = banach_fixed_point(lambda x: 0.5 * math.cos(x), x0)
    print(f"Banach fixed point of T(x) = 0.5*cos(x): x* = {fp:.10f} in {iters} iterations (T(x*)={0.5*math.cos(fp):.10f})")


def lesson_advanced_algebra(demo: bool = False) -> None:
    heading("3. Advanced Algebra: Sylow Theorems & Extension Fields")
    order = 12 if demo else get_int("Inspect Sylow subgroup counts for group order [12]: ", 12, 2, 120)
    print(f"Group order |G| = {order}:")
    rem = order
    p = 2
    while p * p <= rem:
        if rem % p == 0:
            while rem % p == 0:
                rem //= p
            print(f"  Prime p={p}: admissible Sylow counts n_{p} = {sylow_counts(order, p)}")
        p += 1
    if rem > 1:
        print(f"  Prime p={rem}: admissible Sylow counts n_{rem} = {sylow_counts(order, rem)}")

    # Finite extension field GF(9) = F_3[i] with i^2 = -1 (2 mod 3), since x^2 + 1 is irreducible mod 3
    a = (1, 2)  # 1 + 2i in GF(9)
    b = (2, 1)  # 2 + 1i in GF(9)
    prod = ((a[0] * b[0] - a[1] * b[1]) % 3, (a[0] * b[1] + a[1] * b[0]) % 3)
    print(f"In GF(9) = F_3[x]/(x^2 + 1): (1 + 2i)*(2 + i) = {prod[0]} + {prod[1]}i")
    print(f"Ideal 3Z_6 = {{0, 3}} in Z_6 valid ideal? {is_ring_ideal_zn({0, 3}, 6)} | {{0, 1}} ideal? {is_ring_ideal_zn({0, 1}, 6)}")


def lesson_topology(demo: bool = False) -> None:
    heading("4. Topology: Open Sets, Hausdorffness & Connectedness")
    u = {1, 2}
    sierpinski = [frozenset(), frozenset({1}), frozenset({1, 2})]
    discrete = [frozenset(), frozenset({1}), frozenset({2}), frozenset({1, 2})]
    indiscrete = [frozenset(), frozenset({1, 2})]

    print("Topologies on {1, 2}:")
    print("  Sierpinski space:", classify_topology(u, sierpinski))
    print("  Discrete space:  ", classify_topology(u, discrete))
    print("  Indiscrete space:", classify_topology(u, indiscrete))


def lesson_complex_residues(demo: bool = False) -> None:
    heading("5. Complex Analysis: Residue Theorem")
    # f(z) = 1 / (z^2 + 1) has simple poles at +i (residue 1/(2i) = -0.5j) and -i (residue +0.5j)
    f = lambda z: 1.0 / (z * z + 1.0)
    r = 0.5 if demo else get_float("Contour radius around z = +i (< 2) [0.5]: ", 0.5, 0.05, 1.9)
    res_plus_i = contour_residue(f, center=1j, radius=r)
    res_both = contour_residue(f, center=0j, radius=2.5)
    print(f"Res(1/(z^2+1), z=+i): numerical = {res_plus_i.real:+.6f}{res_plus_i.imag:+.6f}j (exact -0.5j)")
    print(f"Sum of residues inside |z|=2.5: {res_both.real:+.6f}{res_both.imag:+.6f}j (exact 0)")
    b_ang, a_ang = conformal_angle_preservation(lambda z: z * z, 1.0 + 1j, 1.0 + 0j, 1.0 + 1j)
    print(f"Conformal check f(z)=z^2 at 1+i: angle before = {b_ang:.2f} deg, after = {a_ang:.2f} deg")


def lesson_number_theory(demo: bool = False) -> None:
    heading("6. Number Theory: CRT, Pell's Equation & Prime Density")
    sol, mod = crt_solve([2, 3, 2], [3, 5, 7])
    print(f"CRT solution to x==2(mod3), x==3(mod5), x==2(mod7): x = {sol} (mod {mod})")

    d = 13 if demo else get_int("Non-square D for Pell equation x^2 - D*y^2 = 1 [13]: ", 13, 2, 100)
    try:
        x, y = pell_fundamental_solution(d)
        print(f"Fundamental solution to x^2 - {d}*y^2 = 1: x = {x}, y = {y} (check: {x*x - d*y*y})")
    except ValueError as err:
        print(err)


def lesson_stochastic_processes(demo: bool = False) -> None:
    heading("7. Stochastic Processes: Markov Chains & Brownian Scaling")
    p_mat = [
        [0.7, 0.2, 0.1],
        [0.3, 0.5, 0.2],
        [0.2, 0.3, 0.5],
    ]
    pi = markov_stationary_power(p_mat, steps=100)
    print("3-state Markov chain stationary pi:", [round(v, 5) for v in pi], "sum =", round(sum(pi), 6))

    # Random walk scaling: E[W_t^2] = t
    steps = 100 if demo else get_int("Random walk steps t [100]: ", 100, 10, 1000)
    rng = random.Random(2026)
    end_sq = []
    for _ in range(1000):
        pos = sum(1 if rng.random() < 0.5 else -1 for _ in range(steps))
        end_sq.append(pos * pos)
    print(f"1D random walk (t={steps}): empirical E[W_t^2] = {statistics.mean(end_sq):.2f} (exact t = {steps})")


def lesson_pdes(demo: bool = False) -> None:
    heading("8. Partial Differential Equations: 1D Heat Equation")
    n_pts = 21
    dx = 1.0 / (n_pts - 1)
    alpha = 0.05
    dt = 0.01  # r = 0.05 * 0.01 / 0.0025 = 0.2 <= 0.5
    u0 = [math.sin(math.pi * (i * dx)) for i in range(n_pts)]
    steps = 50 if demo else get_int("FTCS time steps [50]: ", 50, 1, 500)
    u_final = heat_equation_1d_ftcs(u0, alpha, dx, dt, steps)
    t_final = steps * dt
    exact_mid = math.exp(-alpha * (math.pi ** 2) * t_final)
    print(f"1D Heat Equation u(0.5, t={t_final:.2f}): numerical = {u_final[n_pts // 2]:.6f}, exact = {exact_mid:.6f}")


def lesson_manifolds(demo: bool = False) -> None:
    heading("9. Differential Geometry & Manifolds: Stereographic Atlas")
    theta = math.radians(60.0 if demo else get_float("Colatitude theta on S^2 in degrees (1..179) [60]: ", 60.0, 1.0, 179.0))
    phi = math.radians(45.0)
    pt = (math.sin(theta) * math.cos(phi), math.sin(theta) * math.sin(phi), math.cos(theta))
    uv = stereographic_to_plane(pt)
    reconstructed = plane_to_sphere(*uv)
    err = math.sqrt(sum((a - b) ** 2 for a, b in zip(pt, reconstructed)))
    print(f"Sphere point: {[round(c, 5) for c in pt]}")
    print(f"Chart image in R^2: {[round(c, 5) for c in uv]}")
    print(f"Inverse round-trip error: {err:.2e}")


def lesson_optimisation(demo: bool = False) -> None:
    heading("10. Convexity & Constrained Optimisation")
    # Minimise f(x, y) = (x - 3)^2 + (y - 2)^2 subject to x, y in [-1, 1]
    grad = lambda v: [2.0 * (v[0] - 3.0), 2.0 * (v[1] - 2.0)]
    proj = lambda v: project_box(v, -1.0, 1.0)
    steps = 40 if demo else get_int("Projected GD steps [40]: ", 40, 5, 500)
    sol = projected_gradient_descent(grad, proj, [0.0, 0.0], lr=0.2, steps=steps)
    print("Unconstrained minimum of (x-3)^2 + (y-2)^2 is (3, 2).")
    print(f"Constrained to [-1, 1]^2 -> projected solution: {[round(c, 6) for c in sol]} (exact KKT optimum: [1, 1])")


def lesson_research_methods(demo: bool = False) -> None:
    heading("11. Research Methods & Writing a Master's Dissertation")
    stages = [
        ("1. Read papers systematically", "Read title/abstract/intro first, then statements of main theorems, then proof details."),
        ("2. Understand existing theorems", "Check hypotheses: which assumptions are necessary? Construct counterexamples when one fails."),
        ("3. Identify open questions", "Look for sharp constants, higher-dimensional generalisations, or missing bridges between fields."),
        ("4. Conjecture & test", "Use computational experiments (like Python/symbolic checks) to avoid dead ends before writing proofs."),
        ("5. Construct & refine proofs", "Verify edge cases, simplify notation, and seek supervisor/peer critique."),
        ("6. Present & defend", "Communicate intuition first, then technical structure clearly in papers and seminars."),
    ]
    for title, desc in stages:
        print(f"{title}:\n  {desc}")


def lesson_challenge(demo: bool = False) -> None:
    heading("12. Master's Mathematical Theory Challenge")
    questions = [
        ("Lebesgue measure of the standard middle-thirds Cantor set?", "0", "Sum of removed intervals equals 1, leaving measure 0."),
        ("Does every Cauchy sequence converge in an incomplete metric space?", "no", "Completeness (Banach/Hilbert) is specifically the property that Cauchy sequences converge inside the space."),
        ("Smallest positive integer x in x^2 - 2*y^2 = 1?", "3", "x=3, y=2 satisfies 9 - 8 = 1."),
        ("Residue of 1/(z - 5) at z = 5?", "1", "Simple pole with numerator 1 gives residue 1."),
        ("Is a discrete finite topological space with >=2 points connected?", "no", "Every singleton is both open and closed (clopen)."),
    ]
    print("Master's Challenge Review:")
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
    print(f"\nChallenge score: {score}/{len(questions)}")


def lesson_catalog() -> list[tuple[str, Callable[[bool], None]]]:
    return [
        ("Measure theory & Lebesgue integration", lesson_measure_and_lebesgue),
        ("Functional analysis: norms & Banach fixed points", lesson_functional_analysis),
        ("Advanced algebra: Sylow & finite fields", lesson_advanced_algebra),
        ("Topology: open sets, Hausdorff & connectedness", lesson_topology),
        ("Complex analysis: Residue Theorem", lesson_complex_residues),
        ("Number theory: CRT & Pell's equation", lesson_number_theory),
        ("Stochastic processes: Markov & random walks", lesson_stochastic_processes),
        ("Partial differential equations: 1D Heat", lesson_pdes),
        ("Differential geometry: stereographic charts", lesson_manifolds),
        ("Convexity & constrained optimisation", lesson_optimisation),
        ("Research methods & dissertation guide", lesson_research_methods),
        ("Master's theory challenge", lesson_challenge),
    ]


def run_all_lessons() -> None:
    """Print demonstrations for all 12 lessons."""
    for _, func in lesson_catalog():
        func(True)


def run_self_tests() -> bool:
    """Verify core Level 9 mathematical helpers."""
    fp, _ = banach_fixed_point(lambda x: 0.5 * math.cos(x), 0.0)
    topo_disc = classify_topology({1, 2}, [frozenset(), frozenset({1}), frozenset({2}), frozenset({1, 2})])
    res = contour_residue(lambda z: 1.0 / (z * z + 1.0), 1j, 0.5)
    pi = markov_stationary_power([[0.5, 0.5], [0.5, 0.5]], 20)
    u_heat = heat_equation_1d_ftcs([math.sin(math.pi * i / 10) for i in range(11)], 0.05, 0.1, 0.02, 20)
    pt = (0.6, 0.0, 0.8)
    back = plane_to_sphere(*stereographic_to_plane(pt))
    opt = projected_gradient_descent(lambda v: [2 * (v[0] - 3), 2 * (v[1] - 2)], lambda v: project_box(v, -1, 1), [0, 0], 0.2, 40)
    checks = [
        (math.isclose(cantor_remaining_measure(3), 8.0 / 27.0), "cantor_remaining_measure"),
        (lebesgue_simple_integral([2.0, 5.0], [3.0, 0.0]) == 6.0, "lebesgue_simple_integral"),
        (lp_norm([3.0, -4.0], 2) == 5.0 and lp_norm([3.0, -4.0], "inf") == 4.0, "lp_norm"),
        (math.isclose(fp, 0.5 * math.cos(fp), rel_tol=1e-9), "banach_fixed_point"),
        (sylow_counts(12, 3) == [1, 4], "sylow_counts"),
        (topo_disc == {"valid_topology": True, "hausdorff": True, "connected": False}, "classify_topology"),
        (cmath.isclose(res, -0.5j, rel_tol=1e-6), "contour_residue"),
        (crt_solve([2, 3, 2], [3, 5, 7]) == (23, 105), "crt_solve"),
        (pell_fundamental_solution(13) == (649, 180), "pell_fundamental_solution"),
        (all(math.isclose(v, 0.5, rel_tol=1e-6) for v in pi), "markov_stationary_power"),
        (0.0 < u_heat[5] < 1.0, "heat_equation_1d_ftcs"),
        (all(math.isclose(a, b, rel_tol=1e-9) for a, b in zip(pt, back)), "stereographic_charts"),
        (all(math.isclose(v, 1.0, rel_tol=1e-6) for v in opt), "projected_gradient_descent"),
        (is_ring_ideal_zn({0, 3}, 6) and not is_ring_ideal_zn({0, 1}, 6), "is_ring_ideal_zn"),
        (math.isclose(*conformal_angle_preservation(lambda z: z * z, 1 + 1j, 1, 1j), rel_tol=1e-6), "conformal_angle_preservation"),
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
        print("Bridge established theory to mathematical research (ages 22-24).\n")
        for idx, (name, _) in enumerate(catalog, 1):
            print(f"{idx:2}. {name}")
        print("13. Run all lesson demonstrations")
        print(" 0. Exit")

        choice = get_int("\nSelect a lesson: ", 0, minimum=0, maximum=13)
        if choice == 0:
            print("Ready for original doctoral research! Goodbye!")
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
        description="Master's-level mathematics lab for ages 22-24 (standard library only)."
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
