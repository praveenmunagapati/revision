#!/usr/bin/env python3
"""LEVEL 10 MATHEMATICS PLAY LAB (AGES 24–30+: PhD IN MATHEMATICS).

A standard-library-only Python research companion exploring the six PhD
specialisations, the 8-step doctoral research workflow, computational conjecture
testing vs. rigorous proof, and the complete Birth-to-PhD knowledge map:
1. Number Theory: Zeta / Euler product, elliptic curves over F_p & Goldbach
2. Algebra & Topology: Simplicial homology, Betti numbers & Euler characteristic
3. Harmonic & Functional Analysis: DFT, Parseval identity & spectral radius
4. Stochastic Calculus & Statistics: Geometric Brownian Motion SDE & Hoeffding bound
5. Riemannian & Discrete Geometry: Discrete Gauss-Bonnet & metric arc length
6. Applied Math & PDEs: Advection/Burgers evolution & variational action
7. The 8-Step Doctoral Research Workflow
8. Conjectures vs. Proof: Fermat's F_5 = 641 * 6700417 & Pólya-style pitfalls
9. Complete Mathematical Knowledge Map (Birth to PhD)
10. Doctoral Seminar & Defense Challenge

Run:
    python level10_age24_30_math_lab.py            # interactive menu
    python level10_age24_30_math_lab.py --all      # print all module demos
    python level10_age24_30_math_lab.py --lesson 1 # print one module demo
    python level10_age24_30_math_lab.py --self-test
"""

from __future__ import annotations

import argparse
import cmath
import math
import random
import statistics
import sys
from typing import Callable, Sequence


TITLE = "LEVEL 10 | PhD MATHEMATICS RESEARCH LAB | AGES 24-30+"
DIVIDER = "=" * 76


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


def sieve_primes(limit: int) -> list[int]:
    """Return all primes <= limit using the Sieve of Eratosthenes."""
    if limit < 2:
        return []
    is_p = [True] * (limit + 1)
    is_p[0] = is_p[1] = False
    for p in range(2, math.isqrt(limit) + 1):
        if is_p[p]:
            for m in range(p * p, limit + 1, p):
                is_p[m] = False
    return [i for i, flag in enumerate(is_p) if flag]


def zeta_euler_comparison(s: float, n_terms: int = 2000, prime_limit: int = 2000) -> tuple[float, float]:
    """Compare Dirichlet partial sum sum(n^-s) and Euler product prod((1 - p^-s)^-1) for s > 1."""
    if s <= 1.0:
        raise ValueError("Convergence requires s > 1")
    dirichlet = sum(n ** (-s) for n in range(1, n_terms + 1))
    euler_prod = 1.0
    for p in sieve_primes(prime_limit):
        euler_prod /= 1.0 - (p ** (-s))
    return dirichlet, euler_prod


def ec_add(
    p1: tuple[int, int] | None,
    p2: tuple[int, int] | None,
    a: int,
    mod: int,
) -> tuple[int, int] | None:
    """Add two points on elliptic curve y^2 = x^3 + ax + b (mod p), where None is point at infinity."""
    if p1 is None:
        return p2
    if p2 is None:
        return p1
    x1, y1 = p1
    x2, y2 = p2
    if x1 == x2 and (y1 + y2) % mod == 0:
        return None
    if p1 == p2:
        slope = ((3 * x1 * x1 + a) * pow(2 * y1, -1, mod)) % mod
    else:
        slope = ((y2 - y1) * pow((x2 - x1) % mod, -1, mod)) % mod
    x3 = (slope * slope - x1 - x2) % mod
    y3 = (slope * (x1 - x3) - y1) % mod
    return (x3, y3)


def goldbach_pair(even_n: int) -> tuple[int, int]:
    """Find prime pair (p, q) such that p + q == even_n for even_n >= 4."""
    if even_n < 4 or even_n % 2 != 0:
        raise ValueError("Input must be an even integer >= 4")
    primes = sieve_primes(even_n)
    prime_set = set(primes)
    for p in primes:
        q = even_n - p
        if q in prime_set:
            return (p, q)
    raise RuntimeError(f"Counterexample to Goldbach found at {even_n}!")


def betti_numbers_1d(n_vertices: int, edges: Sequence[tuple[int, int]]) -> tuple[int, int]:
    """Compute Betti numbers (beta_0, beta_1) of a 1D simplicial complex via union-find rank."""
    if n_vertices <= 0:
        raise ValueError("Need at least one vertex")
    parent = list(range(n_vertices))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    rank_d1 = 0
    for u, v in edges:
        if not (0 <= u < n_vertices and 0 <= v < n_vertices):
            raise ValueError("Edge endpoint out of range")
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[rv] = ru
            rank_d1 += 1

    beta_0 = n_vertices - rank_d1
    beta_1 = len(edges) - rank_d1
    return beta_0, beta_1


def dft(signal: Sequence[complex]) -> list[complex]:
    """Compute the Discrete Fourier Transform X_k = sum_{n=0}^{N-1} x_n e^{-2*pi*i*k*n/N}."""
    n = len(signal)
    if n == 0:
        return []
    return [
        sum(signal[m] * cmath.exp(-2j * math.pi * k * m / n) for m in range(n))
        for k in range(n)
    ]


def idft(spectrum: Sequence[complex]) -> list[complex]:
    """Compute the Inverse Discrete Fourier Transform."""
    n = len(spectrum)
    if n == 0:
        return []
    return [
        sum(spectrum[k] * cmath.exp(2j * math.pi * k * m / n) for k in range(n)) / n
        for m in range(n)
    ]


def power_iteration_spectral_radius(
    matrix: Sequence[Sequence[float]], iters: int = 80
) -> tuple[float, list[float]]:
    """Estimate dominant eigenvalue and unit eigenvector of a real symmetric matrix."""
    n = len(matrix)
    if n == 0 or any(len(row) != n for row in matrix):
        raise ValueError("Matrix must be square and non-empty")
    v = [1.0 / math.sqrt(n)] * n
    lam = 0.0
    for _ in range(iters):
        w = [sum(matrix[i][j] * v[j] for j in range(n)) for i in range(n)]
        norm = math.sqrt(sum(x * x for x in w))
        if norm == 0.0:
            return 0.0, v
        v = [x / norm for x in w]
        lam = sum(v[i] * sum(matrix[i][j] * v[j] for j in range(n)) for i in range(n))
    return lam, v


def euler_maruyama_gbm(
    s0: float, mu: float, sigma: float, t_end: float, steps: int, rng: random.Random
) -> float:
    """Simulate Geometric Brownian Motion dS = mu*S*dt + sigma*S*dW using Euler-Maruyama."""
    if steps <= 0 or t_end <= 0 or s0 <= 0:
        raise ValueError("Require positive s0, t_end, and steps")
    dt = t_end / steps
    sqrt_dt = math.sqrt(dt)
    s = float(s0)
    for _ in range(steps):
        dw = rng.gauss(0.0, 1.0) * sqrt_dt
        s += mu * s * dt + sigma * s * dw
    return s


def hoeffding_bound(n: int, eps: float) -> float:
    """Return Hoeffding upper bound 2 * exp(-2 * n * eps^2) for bounded [0,1] sample mean deviation."""
    if n <= 0 or eps < 0:
        raise ValueError("Require n > 0 and eps >= 0")
    return min(1.0, 2.0 * math.exp(-2.0 * n * eps * eps))


def discrete_gauss_bonnet_defect(vertex_angle_sums_rad: Sequence[float]) -> tuple[float, float]:
    """Return total angular defect sum(2*pi - theta_v) and implied Euler characteristic chi = defect / (2*pi)."""
    if not vertex_angle_sums_rad:
        raise ValueError("Need at least one vertex")
    total_defect = sum(2.0 * math.pi - s for s in vertex_angle_sums_rad)
    chi = total_defect / (2.0 * math.pi)
    return total_defect, chi


def spherical_geodesic_length(
    theta1: float, phi1: float, theta2: float, phi2: float, radius: float = 1.0
) -> float:
    """Compute exact geodesic arc length on a sphere of radius R (angles in radians)."""
    if radius <= 0:
        raise ValueError("Radius must be positive")
    cos_ang = (
        math.sin(theta1) * math.sin(theta2) * math.cos(phi1 - phi2)
        + math.cos(theta1) * math.cos(theta2)
    )
    cos_ang = max(-1.0, min(1.0, cos_ang))
    return radius * math.acos(cos_ang)


def advection_1d_upwind(
    u0: Sequence[float], speed: float, dx: float, dt: float, steps: int
) -> list[float]:
    """Evolve 1D transport u_t + c*u_x = 0 (c >= 0) with periodic boundary via upwind scheme."""
    cfl = speed * dt / dx
    if speed < 0 or cfl > 1.0:
        raise ValueError(f"Require speed >= 0 and CFL <= 1.0 (got {cfl:.3f})")
    u = list(u0)
    n = len(u)
    for _ in range(steps):
        u = [u[i] - cfl * (u[i] - u[(i - 1) % n]) for i in range(n)]
    return u


def fermat_number(n: int) -> int:
    """Return F_n = 2^(2^n) + 1."""
    if n < 0:
        raise ValueError("n must be non-negative")
    return (1 << (1 << n)) + 1


def affine_variety_points_mod_p(poly_mod: Callable[[int, int, int], int], p: int) -> list[tuple[int, int]]:
    """Return all points (x, y) in F_p^2 on the affine algebraic curve poly_mod(x, y, p) == 0."""
    if p < 2:
        raise ValueError("Modulus p must be >= 2")
    return [(x, y) for x in range(p) for y in range(p) if poly_mod(x, y, p) % p == 0]


def mle_gaussian(sample: Sequence[float]) -> tuple[float, float]:
    """Compute Maximum Likelihood Estimates (mu_hat, sigma2_hat) for i.i.d. Normal data."""
    if not sample:
        raise ValueError("Sample cannot be empty")
    n = len(sample)
    mu_hat = sum(sample) / n
    sigma2_hat = sum((x - mu_hat) ** 2 for x in sample) / n
    return mu_hat, sigma2_hat


def chi_square_gof(observed: Sequence[float], expected: Sequence[float]) -> float:
    """Compute Pearson chi-square goodness-of-fit statistic sum((O - E)^2 / E)."""
    if len(observed) != len(expected) or not observed:
        raise ValueError("observed and expected must have equal non-empty length")
    if any(e <= 0 for e in expected):
        raise ValueError("Expected counts must be positive")
    return sum(((o - e) ** 2) / e for o, e in zip(observed, expected))


def burgers_1d_viscous(
    u0: Sequence[float], nu: float, dx: float, dt: float, steps: int
) -> list[float]:
    """Evolve 1D viscous Burgers fluid equation u_t + u*u_x = nu*u_xx (periodic)."""
    if nu < 0 or dx <= 0 or dt <= 0 or steps < 0:
        raise ValueError("Invalid PDE parameters")
    u = list(u0)
    n = len(u)
    for _ in range(steps):
        nxt = [0.0] * n
        for i in range(n):
            u_left = u[(i - 1) % n]
            u_right = u[(i + 1) % n]
            adv = u[i] * (u[i] - u_left) / dx if u[i] >= 0 else u[i] * (u_right - u[i]) / dx
            diff = nu * (u_right - 2.0 * u[i] + u_left) / (dx * dx)
            nxt[i] = u[i] - dt * adv + dt * diff
        u = nxt
    return u


def arc_length_functional(ys: Sequence[float], dx: float) -> float:
    """Compute discrete variational arc-length functional sum sqrt(dx^2 + dy^2)."""
    if len(ys) < 2 or dx <= 0:
        raise ValueError("Need at least two y points and positive dx")
    return sum(math.hypot(dx, ys[i + 1] - ys[i]) for i in range(len(ys) - 1))


# ---------------------------------------------------------------------------
# INTERACTIVE & DEMO LESSONS
# ---------------------------------------------------------------------------


def lesson_number_theory(demo: bool = False) -> None:
    heading("1. PhD Specialisation: Number Theory (Zeta, Elliptic Curves, Goldbach)")
    s = 2.0 if demo else get_float("Evaluate zeta(s) and Euler product at s > 1 [2.0]: ", 2.0, 1.1, 10.0)
    d_sum, e_prod = zeta_euler_comparison(s)
    print(f"zeta({s:g}): Dirichlet sum = {d_sum:.6f}, Euler product = {e_prod:.6f}")
    if math.isclose(s, 2.0):
        print(f"Basel exact pi^2 / 6 = {math.pi ** 2 / 6:.6f}")

    # Elliptic curve y^2 = x^3 + 2x + 2 (mod 17), generator G = (5, 1)
    p_mod, a_ec = 17, 2
    g = (5, 1)
    g2 = ec_add(g, g, a_ec, p_mod)
    g3 = ec_add(g2, g, a_ec, p_mod)
    print(f"Elliptic curve y^2 = x^3 + 2x + 2 (mod 17): G={g}, 2G={g2}, 3G={g3}")

    even_n = 100 if demo else get_int("Test Goldbach partition for even n >= 4 [100]: ", 100, 4, 10000)
    if even_n % 2 == 1:
        even_n += 1
    p, q = goldbach_pair(even_n)
    print(f"Goldbach witness: {even_n} = {p} + {q}")


def lesson_algebra_topology(demo: bool = False) -> None:
    heading("2. PhD Specialisation: Algebra & Algebraic Topology")
    # Compare Betti numbers of a tree (4V, 3E), a circle/cycle (4V, 4E), and two components (4V, 2E)
    tree_edges = [(0, 1), (1, 2), (2, 3)]
    cycle_edges = [(0, 1), (1, 2), (2, 3), (3, 0)]
    two_edges = [(0, 1), (2, 3)]
    print("Simplicial 1D homology Betti numbers (beta_0 components, beta_1 1-cycles):")
    print("  Tree (4V, 3E):           ", betti_numbers_1d(4, tree_edges))
    print("  Cycle S^1 (4V, 4E):      ", betti_numbers_1d(4, cycle_edges))
    print("  Two disjoint edges (4V): ", betti_numbers_1d(4, two_edges))

    # Euler-Poincare relation check: V - E = beta_0 - beta_1
    b0, b1 = betti_numbers_1d(4, cycle_edges)
    print(f"Euler-Poincare check for S^1: V - E = {4 - len(cycle_edges)} == beta_0 - beta_1 = {b0 - b1}")


def lesson_analysis(demo: bool = False) -> None:
    heading("3. PhD Specialisation: Harmonic & Functional Analysis")
    signal = [1.0, 2.0, -1.0, 0.5, 3.0, -2.0, 0.0, 1.5]
    spec = dft(signal)
    reconstructed = [z.real for z in idft(spec)]
    time_energy = sum(abs(x) ** 2 for x in signal)
    freq_energy = sum(abs(x) ** 2 for x in spec) / len(signal)
    print(f"Parseval check: time energy = {time_energy:.8f}, freq energy/N = {freq_energy:.8f}")
    print(f"DFT -> IDFT max reconstruction error: {max(abs(a - b) for a, b in zip(signal, reconstructed)):.2e}")

    op = [[4.0, 1.0, 0.0], [1.0, 3.0, 1.0], [0.0, 1.0, 2.0]]
    lam, eigvec = power_iteration_spectral_radius(op)
    print(f"Dominant eigenvalue of symmetric operator: lambda_max = {lam:.6f}, v = {[round(x, 4) for x in eigvec]}")


def lesson_probability_sde(demo: bool = False) -> None:
    heading("4. PhD Specialisation: Stochastic Calculus & Concentration")
    s0, mu, sigma, t_end = 100.0, 0.08, 0.25, 1.0
    paths = 500 if demo else get_int("Monte Carlo GBM SDE paths [500]: ", 500, 50, 5000)
    rng = random.Random(2026)
    finals = [euler_maruyama_gbm(s0, mu, sigma, t_end, 100, rng) for _ in range(paths)]
    theo_mean = s0 * math.exp(mu * t_end)
    print(f"GBM dS = {mu} S dt + {sigma} S dW (T={t_end}, {paths} paths):")
    print(f"  Empirical E[S_T] = {statistics.mean(finals):.2f} | Exact S0*exp(mu*T) = {theo_mean:.2f}")

    # Hoeffding concentration bound for n=200 Bernoulli(0.5) flips, deviation >= 0.1
    print(f"Hoeffding bound P(|mean - 0.5| >= 0.1) for n=200: <= {hoeffding_bound(200, 0.1):.5f}")
    mu_hat, var_hat = mle_gaussian(finals)
    print(f"MLE of simulated GBM terminal prices: mu_hat={mu_hat:.2f}, sigma_hat={math.sqrt(var_hat):.2f}")
    chi2 = chi_square_gof([48, 52, 49, 51], [50, 50, 50, 50])
    print(f"Chi-square goodness-of-fit (4 balanced bins): stat = {chi2:.3f}")


def lesson_geometry(demo: bool = False) -> None:
    heading("5. PhD Specialisation: Riemannian & Discrete Geometry")
    # Cube: 8 vertices, each has 3 right angles (3 * pi/2) -> total defect = 8 * (pi/2) = 4*pi -> chi = 2!
    cube_def, cube_chi = discrete_gauss_bonnet_defect([3 * math.pi / 2] * 8)
    # Regular tetrahedron: 4 vertices, each has 3 equilateral triangle angles (3 * pi/3 = pi) -> defect = 4*pi -> chi = 2!
    tet_def, tet_chi = discrete_gauss_bonnet_defect([math.pi] * 4)
    # Flat torus polyhedron (e.g. 9 vertices each with sum 2*pi) -> defect = 0 -> chi = 0!
    tor_def, tor_chi = discrete_gauss_bonnet_defect([2 * math.pi] * 9)
    print("Discrete Gauss-Bonnet Theorem (sum defects = 2*pi*chi):")
    print(f"  Tetrahedron: defect = {tet_def:.4f}, chi = {tet_chi:.1f}")
    print(f"  Cube:        defect = {cube_def:.4f}, chi = {cube_chi:.1f}")
    print(f"  Flat torus:  defect = {tor_def:.4f}, chi = {tor_chi:.1f}")

    arc = spherical_geodesic_length(math.pi / 2, 0.0, math.pi / 2, math.pi / 2, radius=1.0)
    print(f"Quarter-equator geodesic on unit sphere: {arc:.6f} (exact pi/2 = {math.pi / 2:.6f})")

    # Algebraic geometry: affine algebraic variety x^2 + y^2 - 1 == 0 over F_7
    circle_f7 = affine_variety_points_mod_p(lambda x, y, p: (x * x + y * y - 1) % p, 7)
    print(f"Algebraic geometry variety V(x^2 + y^2 - 1) over F_7: {len(circle_f7)} affine points")


def lesson_applied_math(demo: bool = False) -> None:
    heading("6. PhD Specialisation: Applied Mathematics & Transport PDEs")
    n = 40
    dx = 1.0 / n
    u0 = [math.exp(-100.0 * ((i * dx) - 0.3) ** 2) for i in range(n)]
    speed, dt, steps = 1.0, 0.0125, 40  # CFL = 0.5, total shift = 0.5
    u_final = advection_1d_upwind(u0, speed, dx, dt, steps)
    peak_idx = max(range(n), key=lambda i: u_final[i])
    print(f"1D Transport u_t + u_x = 0 (pulse started at x=0.30, shifted by +0.50):")
    print(f"  Peak located at x = {peak_idx * dx:.2f} (exact 0.80)")
    print(f"  Mass conservation check: sum(u0)*dx = {sum(u0)*dx:.6f}, sum(u_final)*dx = {sum(u_final)*dx:.6f}")

    # Fluid mechanics (1D viscous Burgers) + Variational principle (minimum arc length)
    u_fluid = burgers_1d_viscous([0.5 + 0.4 * math.sin(2 * math.pi * i / 20) for i in range(20)], 0.05, 0.05, 0.005, 25)
    print(f"Fluid Burgers equation max velocity after steepening/diffusion: {max(u_fluid):.4f}")
    straight_y = [0.1 * i for i in range(11)]
    wavy_y = [0.1 * i + (0.2 if 0 < i < 10 else 0.0) for i in range(11)]
    print(f"Variational action: straight = {arc_length_functional(straight_y, 0.1):.4f} < perturbed = {arc_length_functional(wavy_y, 0.1):.4f}")


def lesson_research_workflow(demo: bool = False) -> None:
    heading("7. The 8-Step PhD Research Workflow")
    steps = [
        "1. Read hundreds of research papers and master existing results.",
        "2. Identify a specific, worthwhile open mathematical question.",
        "3. Study every technical tool connected to that problem.",
        "4. Formulate conjectures and test small cases/counterexamples.",
        "5. Attempt to construct rigorous, airtight proofs.",
        "6. Spot hidden flaws, refine arguments, and collaborate with supervisors.",
        "7. Establish an original theorem, proof, or mathematical method.",
        "8. Write a doctoral thesis and defend your research.",
    ]
    for s in steps:
        print(s)


def lesson_conjecture_vs_proof(demo: bool = False) -> None:
    heading("8. Why Computation Assists—Never Replaces—Rigorous Proof")
    print("Fermat conjectured F_n = 2^(2^n) + 1 is ALWAYS prime after checking n=0..4:")
    for n in range(5):
        fn = fermat_number(n)
        prime = all(fn % d != 0 for d in range(2, math.isqrt(fn) + 1))
        print(f"  n={n}: F_{n} = {fn:5d} -> prime? {prime}")
    f5 = fermat_number(5)
    print(f"  n=5: F_5 = {f5} = 641 * {f5 // 641} (Euler 1732 counterexample!)")
    print("\nTakeaway: Testing thousands of examples builds intuition, but only a proof settles all n.")


def lesson_knowledge_map(demo: bool = False) -> None:
    heading("9. The Complete Mathematical Knowledge Map (Birth to PhD)")
    branches = [
        ("Foundations", "Logic, sets, proof, number systems"),
        ("Algebra", "Groups, rings, fields, linear algebra"),
        ("Analysis", "Calculus, real, complex & functional analysis"),
        ("Geometry", "Euclidean, differential & algebraic geometry"),
        ("Discrete Math", "Graph theory, combinatorics, number theory"),
        ("Probability & Stats", "Randomness, distributions, stochastic inference"),
        ("Applied Math", "Modelling, optimisation, differential equations"),
        ("Computational Math", "Algorithms, numerical analysis, simulation"),
    ]
    for name, desc in branches:
        print(f"  {name:<20} -> {desc}")

    print("\nCognitive Progression:")
    progression = [
        ("Young child (0-6)", "How many objects are there?"),
        ("Primary (6-10)", "What is 5 + 3?"),
        ("Middle school (10-13)", "Solve x + 3 = 8."),
        ("High school (13-18)", "Why does a quadratic equation have this formula?"),
        ("Bachelor's (18-22)", "Can I prove this mathematical statement?"),
        ("Master's (22-24)", "How does this theorem connect to other structures?"),
        ("PhD Researcher (24-30+)", "Can I discover and prove something mathematically new?"),
    ]
    for stage, q in progression:
        print(f"  {stage:<25} {q}")


def lesson_defense_challenge(demo: bool = False) -> None:
    heading("10. Doctoral Qualifying & Defense Challenge")
    questions = [
        ("Betti number beta_1 of a single cycle graph S^1?", "1", "One independent loop gives beta_1 = 1."),
        ("Discrete Gauss-Bonnet sum of angular defects on any topological sphere (in multiples of pi, e.g. 4pi)?", "4pi", "chi(S^2) = 2, so 2*pi*chi = 4*pi."),
        ("Does a PhD mathematician master ALL branches of mathematics?", "no", "Mathematics is too vast; a PhD develops deep research expertise plus a broad foundation."),
        ("Smallest factor dividing Fermat's fifth number F_5 = 2^32 + 1?", "641", "Euler factored 4,294,967,297 = 641 * 6,700,417."),
        ("In Parseval's identity for DFT of length N, sum|x_n|^2 equals (1/N) * sum|X_k|^2 (true/false)?", "true", "Unnormalized DFT scales L2 norm squared by N."),
    ]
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
    print(f"\nDefense challenge score: {score}/{len(questions)}")


def lesson_catalog() -> list[tuple[str, Callable[[bool], None]]]:
    return [
        ("Specialisation 1: Number Theory (Zeta, EC, Goldbach)", lesson_number_theory),
        ("Specialisation 2: Algebra & Simplicial Topology", lesson_algebra_topology),
        ("Specialisation 3: Harmonic & Functional Analysis", lesson_analysis),
        ("Specialisation 4: Stochastic Calculus & Concentration", lesson_probability_sde),
        ("Specialisation 5: Riemannian & Discrete Geometry", lesson_geometry),
        ("Specialisation 6: Applied Math & Transport PDEs", lesson_applied_math),
        ("The 8-Step PhD Research Workflow", lesson_research_workflow),
        ("Conjecture Testing vs. Rigorous Proof", lesson_conjecture_vs_proof),
        ("Complete Mathematical Knowledge Map (Birth to PhD)", lesson_knowledge_map),
        ("Doctoral Qualifying & Defense Challenge", lesson_defense_challenge),
    ]


def run_all_lessons() -> None:
    """Print demonstrations for all 10 doctoral modules."""
    for _, func in lesson_catalog():
        func(True)


def run_self_tests() -> bool:
    """Verify core Level 10 computational research helpers."""
    d_sum, e_prod = zeta_euler_comparison(2.0, n_terms=1000, prime_limit=1000)
    ec_double = ec_add((5, 1), (5, 1), 2, 17)
    sig = [1.0, -2.0, 3.0, 0.5]
    spec = dft(sig)
    rec = [z.real for z in idft(spec)]
    lam, _ = power_iteration_spectral_radius([[3.0, 0.0], [0.0, 1.0]])
    s_path = euler_maruyama_gbm(100.0, 0.05, 0.2, 1.0, 20, random.Random(1))
    defect, chi = discrete_gauss_bonnet_defect([math.pi] * 4)
    u_adv = advection_1d_upwind([0.0, 1.0, 0.0, 0.0], 1.0, 0.25, 0.25, 1)
    checks = [
        (sieve_primes(20) == [2, 3, 5, 7, 11, 13, 17, 19], "sieve_primes"),
        (abs(d_sum - e_prod) < 0.002, "zeta_euler_comparison"),
        (ec_double == (6, 3), "ec_add"),
        (sum(goldbach_pair(100)) == 100, "goldbach_pair"),
        (betti_numbers_1d(4, [(0, 1), (1, 2), (2, 3), (3, 0)]) == (1, 1), "betti_numbers_1d"),
        (max(abs(a - b) for a, b in zip(sig, rec)) < 1e-10, "dft_idft"),
        (math.isclose(lam, 3.0, rel_tol=1e-6), "power_iteration_spectral_radius"),
        (s_path > 0.0, "euler_maruyama_gbm"),
        (hoeffding_bound(200, 0.1) < 0.04, "hoeffding_bound"),
        (math.isclose(chi, 2.0, rel_tol=1e-9) and math.isclose(defect, 4.0 * math.pi), "discrete_gauss_bonnet"),
        (math.isclose(spherical_geodesic_length(math.pi / 2, 0.0, math.pi / 2, math.pi / 2), math.pi / 2), "spherical_geodesic"),
        (u_adv == [0.0, 0.0, 1.0, 0.0], "advection_1d_upwind"),
        (fermat_number(5) % 641 == 0, "fermat_number_counterexample"),
        (len(affine_variety_points_mod_p(lambda x, y, p: (x * x + y * y - 1) % p, 7)) == 8, "affine_variety_points_mod_p"),
        (mle_gaussian([2.0, 4.0]) == (3.0, 1.0) and chi_square_gof([50, 50], [50, 50]) == 0.0, "statistical_inference"),
        (len(burgers_1d_viscous([1.0, 0.5, 0.0, 0.5], 0.05, 0.25, 0.01, 5)) == 4, "burgers_1d_viscous"),
        (arc_length_functional([0.0, 1.0], 1.0) < arc_length_functional([0.0, 0.5, 1.0], 0.5) + 0.5, "arc_length_functional"),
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
        print("Explore doctoral specialisations, conjectures, and original research.\n")
        for idx, (name, _) in enumerate(catalog, 1):
            print(f"{idx:2}. {name}")
        print("11. Run all module demonstrations")
        print(" 0. Exit")

        choice = get_int("\nSelect a module: ", 0, minimum=0, maximum=11)
        if choice == 0:
            print("Go discover and prove something mathematically new!")
            break
        if choice == 11:
            run_all_lessons()
            pause()
        else:
            catalog[choice - 1][1](False)
            pause()


def main(argv: Sequence[str] | None = None) -> int:
    """Entry point supporting CLI flags and interactive exploration."""
    parser = argparse.ArgumentParser(
        description="PhD-level mathematics research lab for ages 24-30+ (standard library only)."
    )
    parser.add_argument("--all", action="store_true", help="run all module demonstrations")
    parser.add_argument("--lesson", type=int, choices=range(1, 11), help="run one module demo (1-10)")
    parser.add_argument("--self-test", action="store_true", help="verify computational research helpers")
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
