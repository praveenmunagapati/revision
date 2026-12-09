#!/usr/bin/env python3
"""LEVEL 7 MATHEMATICS PLAY LAB (AGES 16–18: ADVANCED SECONDARY MATHEMATICS).

An interactive, standard-library-only Python laboratory connecting advanced
secondary mathematics—sets, functions, calculus, complex numbers, matrices,
conics, vectors, combinatorics, and probability distributions—to numerical
exploration and real-world modelling.

Run:
    python level7_age16_18_math_lab.py            # interactive menu
    python level7_age16_18_math_lab.py --all      # print all lesson demos
    python level7_age16_18_math_lab.py --lesson 3 # print one lesson demo
    python level7_age16_18_math_lab.py --self-test
"""

from __future__ import annotations

import argparse
import cmath
import math
import random
import sys
from typing import Callable, Sequence


TITLE = "LEVEL 7 | ADVANCED SECONDARY MATHEMATICS LAB | AGES 16-18"
DIVIDER = "=" * 72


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
    """Read a numeric input with default fallback and optional inclusive bounds."""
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


def relation_properties(
    domain: Sequence[object], pairs: set[tuple[object, object]]
) -> dict[str, bool]:
    """Classify a binary relation on a finite domain as reflexive/symmetric/transitive."""
    reflexive = all((a, a) in pairs for a in domain)
    symmetric = all((b, a) in pairs for (a, b) in pairs)
    transitive = all(
        (a, d) in pairs
        for (a, b) in pairs
        for (c, d) in pairs
        if b == c
    )
    return {
        "reflexive": reflexive,
        "symmetric": symmetric,
        "transitive": transitive,
        "equivalence": reflexive and symmetric and transitive,
    }


def compose(
    f: Callable[[float], float], g: Callable[[float], float]
) -> Callable[[float], float]:
    """Return the composite function (f o g)(x) = f(g(x))."""
    return lambda x: f(g(x))


def special_function_values(x: float) -> dict[str, float]:
    """Evaluate common special functions: abs, signum, floor, ceil, and smooth step."""
    signum = 1.0 if x > 0 else (-1.0 if x < 0 else 0.0)
    return {
        "abs": abs(x),
        "signum": signum,
        "floor": float(math.floor(x)),
        "ceil": float(math.ceil(x)),
        "sigmoid": 1.0 / (1.0 + math.exp(-x)),
    }


def numerical_derivative(
    f: Callable[[float], float], x: float, h: float = 1e-6
) -> float:
    """Approximate f'(x) using the symmetric central difference quotient."""
    if h <= 0:
        raise ValueError("Step size h must be positive")
    return (f(x + h) - f(x - h)) / (2.0 * h)


def numerical_integral(
    f: Callable[[float], float], a: float, b: float, subintervals: int = 1000
) -> float:
    """Approximate definite integral int_a^b f(x) dx via composite Simpson's rule."""
    if subintervals <= 0:
        raise ValueError("subintervals must be positive")
    n = subintervals if subintervals % 2 == 0 else subintervals + 1
    h = (b - a) / n
    total = f(a) + f(b)
    for i in range(1, n):
        coeff = 4 if i % 2 == 1 else 2
        total += coeff * f(a + i * h)
    return total * (h / 3.0)


def de_moivre(r: float, theta_deg: float, power: int) -> tuple[complex, complex]:
    """Return (z^power by De Moivre, z^power via direct complex arithmetic)."""
    if r < 0:
        raise ValueError("Modulus r must be non-negative")
    theta = math.radians(theta_deg)
    z = cmath.rect(r, theta)
    dm = cmath.rect(r ** power, power * theta)
    return dm, z ** power


def mat_mul(a: Sequence[Sequence[float]], b: Sequence[Sequence[float]]) -> list[list[float]]:
    """Multiply two compatible matrices A (m x k) and B (k x n)."""
    if not a or not b or len(a[0]) != len(b):
        raise ValueError("Incompatible matrix dimensions for multiplication")
    cols_b = len(b[0])
    return [
        [sum(row[k] * b[k][j] for k in range(len(b))) for j in range(cols_b)]
        for row in a
    ]


def det2(m: Sequence[Sequence[float]]) -> float:
    """Compute the determinant of a 2x2 matrix."""
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


def det3(m: Sequence[Sequence[float]]) -> float:
    """Compute the determinant of a 3x3 matrix via cofactor expansion."""
    return (
        m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
        - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
        + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
    )


def inv2(m: Sequence[Sequence[float]]) -> list[list[float]] | None:
    """Return the inverse of a 2x2 matrix, or None if singular."""
    d = det2(m)
    if math.isclose(d, 0.0, abs_tol=1e-12):
        return None
    return [
        [m[1][1] / d, -m[0][1] / d],
        [-m[1][0] / d, m[0][0] / d],
    ]


def conic_properties(kind: str, a: float, b: float) -> dict[str, object]:
    """Return key properties of a standard ellipse or hyperbola centred at (0, 0)."""
    if a <= 0 or b <= 0:
        raise ValueError("Semi-axes a and b must be positive")
    kind_lower = kind.lower()
    if kind_lower == "ellipse":
        major, minor = max(a, b), min(a, b)
        c = math.sqrt(major * major - minor * minor)
        return {
            "kind": "ellipse",
            "eccentricity": c / major,
            "focal_distance": c,
            "area": math.pi * a * b,
        }
    if kind_lower == "hyperbola":
        c = math.hypot(a, b)
        return {
            "kind": "hyperbola",
            "eccentricity": c / a,
            "focal_distance": c,
            "asymptote_slopes": (b / a, -b / a),
        }
    raise ValueError(f"Unsupported conic kind: {kind}")


def vec_dot(u: Sequence[float], v: Sequence[float]) -> float:
    """Compute the dot product of two equal-length vectors."""
    if len(u) != len(v):
        raise ValueError("Vectors must have equal dimension")
    return sum(ui * vi for ui, vi in zip(u, v))


def vec_norm(u: Sequence[float]) -> float:
    """Compute the Euclidean norm ||u||."""
    return math.sqrt(vec_dot(u, u))


def vec_angle_deg(u: Sequence[float], v: Sequence[float]) -> float:
    """Return the angle between two nonzero vectors in degrees."""
    nu, nv = vec_norm(u), vec_norm(v)
    if nu == 0 or nv == 0:
        raise ValueError("Angle is undefined for a zero vector")
    cos_theta = max(-1.0, min(1.0, vec_dot(u, v) / (nu * nv)))
    return math.degrees(math.acos(cos_theta))


def vec_cross(
    u: tuple[float, float, float], v: tuple[float, float, float]
) -> tuple[float, float, float]:
    """Compute the 3D cross product u x v."""
    return (
        u[1] * v[2] - u[2] * v[1],
        u[2] * v[0] - u[0] * v[2],
        u[0] * v[1] - u[1] * v[0],
    )


def binomial_expansion(a: float, b: float, n: int) -> tuple[list[int], float]:
    """Return Pascal row C(n, 0..n) and sum_{k=0}^n C(n,k) a^(n-k) b^k."""
    if n < 0:
        raise ValueError("Exponent n must be non-negative")
    coeffs = [math.comb(n, k) for k in range(n + 1)]
    total = sum(coeffs[k] * (a ** (n - k)) * (b ** k) for k in range(n + 1))
    return coeffs, total


def bayes_posterior(prior_a: float, p_b_given_a: float, p_b_given_not_a: float) -> float:
    """Compute P(A | B) using Bayes' theorem."""
    if not (0.0 <= prior_a <= 1.0 and 0.0 <= p_b_given_a <= 1.0 and 0.0 <= p_b_given_not_a <= 1.0):
        raise ValueError("Probabilities must lie in [0, 1]")
    evidence = prior_a * p_b_given_a + (1.0 - prior_a) * p_b_given_not_a
    if evidence == 0:
        raise ValueError("Total probability P(B) cannot be zero")
    return (prior_a * p_b_given_a) / evidence


def binomial_pmf(n: int, k: int, p: float) -> float:
    """Compute P(X = k) for X ~ Binomial(n, p)."""
    if n < 0 or not (0 <= k <= n) or not (0.0 <= p <= 1.0):
        raise ValueError("Require n >= 0, 0 <= k <= n, and 0 <= p <= 1")
    return math.comb(n, k) * (p ** k) * ((1.0 - p) ** (n - k))


def infinite_geometric_sum(first: float, ratio: float) -> float | None:
    """Return a / (1 - r) when |r| < 1, or None if divergent."""
    if abs(ratio) >= 1.0:
        return None
    return first / (1.0 - ratio)


def render_ascii_plot(
    fn: Callable[[float], float],
    x_min: int = -4,
    x_max: int = 4,
    y_min: int = -2,
    y_max: int = 8,
) -> str:
    """Render a compact ASCII coordinate plot for integer x samples."""
    samples = {x: round(fn(x)) for x in range(x_min, x_max + 1)}
    rows = []
    for y in range(y_max, y_min - 1, -1):
        line = [f"{y:3d}|"]
        for x in range(x_min, x_max + 1):
            if samples[x] == y:
                line.append("*")
            elif x == 0 and y == 0:
                line.append("+")
            elif x == 0:
                line.append("|")
            elif y == 0:
                line.append("-")
            else:
                line.append(" ")
        rows.append("".join(line))
    axis = "    " + "".join("^" if x == 0 else ("+" if x % 2 == 0 else " ") for x in range(x_min, x_max + 1))
    rows.append(axis)
    rows.append(f"    x from {x_min} to {x_max} ('+' every 2 units, '^' at x=0)")
    return "\n".join(rows)


# ---------------------------------------------------------------------------
# INTERACTIVE & DEMO LESSONS
# ---------------------------------------------------------------------------


def lesson_sets_and_relations(demo: bool = False) -> None:
    heading("1. Sets, Subsets, Operations & Relations")
    a = {1, 2, 3, 4}
    b = {3, 4, 5, 6}
    print(f"A = {sorted(a)}, B = {sorted(b)}")
    print(f"A union B        = {sorted(a | b)}")
    print(f"A intersect B    = {sorted(a & b)}")
    print(f"A \\ B            = {sorted(a - b)}")
    print(f"A symm diff B    = {sorted(a ^ b)}")
    print(f"Power set |P(A)| = 2^{len(a)} = {2 ** len(a)}")

    mod = 3 if demo else get_int("\nCheck congruence mod m on {0..5}, m [3]: ", 3, minimum=1, maximum=6)
    dom = list(range(6))
    cong_pairs = {(x, y) for x in dom for y in dom if (x - y) % mod == 0}
    props = relation_properties(dom, cong_pairs)
    print(f"Relation 'x == y (mod {mod})' on {dom}: {props}")


def lesson_functions(demo: bool = False) -> None:
    heading("2. Inverse, Composite & Special Functions")
    f = lambda x: 2 * x + 3
    f_inv = lambda y: (y - 3) / 2
    g = lambda x: x ** 2

    x0 = 4.0 if demo else get_float("Test value x [4]: ", 4.0)
    fg = compose(f, g)
    gf = compose(g, f)
    print(f"Let f(x) = 2x + 3 and g(x) = x^2 at x = {x0:g}:")
    print(f"  (f o g)(x) = 2(x^2) + 3 = {fg(x0):g}")
    print(f"  (g o f)(x) = (2x + 3)^2 = {gf(x0):g}  (note: f o g != g o f!)")
    print(f"  Inverse check: f_inv(f({x0:g})) = {f_inv(f(x0)):g}")

    # Exponential growth / logarithm inverse pair
    t = 5.0
    growth = math.exp(0.2 * t)
    print(f"Exponential & log inverse: exp(0.2 * {t:g}) = {growth:.4f}, ln(growth)/0.2 = {math.log(growth)/0.2:.4f}")
    print("Special functions at -2.3:", {k: round(v, 4) for k, v in special_function_values(-2.3).items()})


def lesson_calculus_derivatives(demo: bool = False) -> None:
    heading("3. Limits, Continuity & Differentiation")
    print("Limit preview: sin(x) / x as x -> 0:")
    for h in [0.1, 0.01, 0.001, 0.0001]:
        print(f"  x = {h:7.4f} -> sin(x)/x = {math.sin(h) / h:.10f}")

    x0 = 3.0 if demo else get_float("\nEvaluate d/dx(x^2) and d/dx(x^3) at x [3]: ", 3.0)
    d_sq = numerical_derivative(lambda x: x ** 2, x0)
    d_cu = numerical_derivative(lambda x: x ** 3, x0)
    print(f"At x = {x0:g}:")
    print(f"  numerical d/dx(x^2) = {d_sq:.6f}  | exact 2x   = {2 * x0:.6f}")
    print(f"  numerical d/dx(x^3) = {d_cu:.6f}  | exact 3x^2 = {3 * x0 * x0:.6f}")


def lesson_calculus_integration(demo: bool = False) -> None:
    heading("4. Integration, Motion & Area Under a Curve")
    print("Fundamental Theorem of Calculus: int_a^b 2x dx = [x^2]_a^b = b^2 - a^2.")
    a = 1.0 if demo else get_float("Lower limit a [1]: ", 1.0)
    b = 4.0 if demo else get_float("Upper limit b [4]: ", 4.0)

    approx = numerical_integral(lambda x: 2 * x, a, b, subintervals=200)
    exact = b * b - a * a
    print(f"int_{a:g}^{b:g} (2x) dx: Simpson approx = {approx:.8f}, exact = {exact:.8f}")

    # Motion link: velocity v(t) = 9.8 * t (m/s) -> distance fallen in [0, 3] s
    t_end = 3.0
    dist = numerical_integral(lambda t: 9.8 * t, 0.0, t_end, subintervals=200)
    print(f"Free-fall distance (v = 9.8t over 0..{t_end:g} s): {dist:.3f} m (exact 0.5*g*t^2 = {0.5*9.8*t_end**2:.3f} m)")


def lesson_complex_numbers(demo: bool = False) -> None:
    heading("5. Complex Numbers & De Moivre's Theorem")
    z1 = complex(3, 4)
    z2 = complex(1, -2)
    print(f"z1 = {z1}, |z1| = {abs(z1):g}, arg(z1) = {math.degrees(cmath.phase(z1)):.2f} deg")
    print(f"z1 + z2 = {z1 + z2}, z1 * z2 = {z1 * z2}")

    r = 2.0 if demo else get_float("\nModulus r [2]: ", 2.0, minimum=0.0)
    deg = 30.0 if demo else get_float("Angle theta (degrees) [30]: ", 30.0)
    n = 4 if demo else get_int("Integer power n [4]: ", 4, minimum=0, maximum=12)
    dm, direct = de_moivre(r, deg, n)
    print(f"De Moivre ({r:g} cis {deg:g} deg)^{n}: {dm.real:.4f} + {dm.imag:.4f}j")
    print(f"Direct power check:                {direct.real:.4f} + {direct.imag:.4f}j")
    euler = cmath.exp(1j * math.pi) + 1
    print(f"Euler's identity |e^(i*pi) + 1| = {abs(euler):.2e}")


def lesson_matrices(demo: bool = False) -> None:
    heading("6. Matrices, Determinants & Linear Systems")
    m = [[3.0, 1.0], [1.0, 2.0]] if demo else [
        [get_float("A[0][0] [3]: ", 3.0), get_float("A[0][1] [1]: ", 1.0)],
        [get_float("A[1][0] [1]: ", 1.0), get_float("A[1][1] [2]: ", 2.0)],
    ]
    d = det2(m)
    print(f"Matrix A = {m}, det(A) = {d:g} (area scale factor = {abs(d):g})")
    inv = inv2(m)
    if inv is None:
        print("A is singular (det = 0); no inverse exists.")
        return
    print("A^-1 =", [[round(v, 4) for v in row] for row in inv])
    b = [[9.0], [8.0]]
    x_sol = mat_mul(inv, b)
    print(f"Solving A x = [9, 8]^T -> x = {[round(r[0], 4) for r in x_sol]}")


def lesson_trigonometry_advanced(demo: bool = False) -> None:
    heading("7. Trigonometric Identities, Equations & Inverses")
    a_deg = 35.0 if demo else get_float("Angle A (degrees) [35]: ", 35.0)
    b_deg = 25.0 if demo else get_float("Angle B (degrees) [25]: ", 25.0)
    a, b = math.radians(a_deg), math.radians(b_deg)

    lhs = math.sin(a + b)
    rhs = math.sin(a) * math.cos(b) + math.cos(a) * math.sin(b)
    print(f"sin({a_deg:g} + {b_deg:g}) = {lhs:.8f} | sinA cosB + cosA sinB = {rhs:.8f}")

    # Solve sin(x) = 0.5 on [0, 360)
    principal = math.degrees(math.asin(0.5))
    solutions = sorted({round(principal, 4), round(180.0 - principal, 4)})
    print(f"Solutions to 2*sin(x) - 1 = 0 in [0, 360) deg: {solutions}")


def lesson_conics(demo: bool = False) -> None:
    heading("8. Coordinate Geometry: Circles & Conic Sections")
    # Circle tangent check: x^2 + y^2 = 25 at point (3, 4)
    px, py = 3.0, 4.0
    print(f"Circle x^2 + y^2 = 25 at P({px:g}, {py:g}):")
    print(f"  Radius slope = {py/px:.4f}, Tangent slope = {-px/py:.4f} -> product = {(py/px)*(-px/py):.1f}")

    a = 5.0 if demo else get_float("\nEllipse semi-axis a [5]: ", 5.0, minimum=0.1)
    b = 3.0 if demo else get_float("Ellipse semi-axis b [3]: ", 3.0, minimum=0.1)
    print("Ellipse:", {k: (round(v, 4) if isinstance(v, float) else v) for k, v in conic_properties("ellipse", a, b).items()})
    hyp = conic_properties("hyperbola", a, b)
    print("Hyperbola:", {k: (round(v, 4) if isinstance(v, float) else v) for k, v in hyp.items()})


def lesson_vectors(demo: bool = False) -> None:
    heading("9. 2D & 3D Vectors")
    u = (2.0, 3.0, 1.0) if demo else (
        get_float("u_x [2]: ", 2.0), get_float("u_y [3]: ", 3.0), get_float("u_z [1]: ", 1.0)
    )
    v = (4.0, -1.0, 2.0) if demo else (
        get_float("v_x [4]: ", 4.0), get_float("v_y [-1]: ", -1.0), get_float("v_z [2]: ", 2.0)
    )
    print(f"u = {u}, |u| = {vec_norm(u):.4f}")
    print(f"v = {v}, |v| = {vec_norm(v):.4f}")
    print(f"Dot product u . v     = {vec_dot(u, v):.4f}")
    print(f"Angle between u and v = {vec_angle_deg(u, v):.2f} deg")
    cross = vec_cross(u, v)
    print(f"Cross product u x v   = {cross} (parallelogram area = {vec_norm(cross):.4f})")
    print(f"Orthogonality check: u . (u x v) = {vec_dot(u, cross):.6f}")


def lesson_combinatorics(demo: bool = False) -> None:
    heading("10. Combinatorics & The Binomial Theorem")
    n = 5 if demo else get_int("Binomial power n in (x + y)^n [5]: ", 5, minimum=0, maximum=15)
    coeffs, val = binomial_expansion(2, 3, n)
    print(f"Pascal row n={n}: {coeffs}")
    print(f"Expansion check (2 + 3)^{n}: sum = {val:g}, direct = {5 ** n:g}")

    # Inclusion-exclusion for multiples of 2 or 3 in 1..60
    limit = 60
    div2 = limit // 2
    div3 = limit // 3
    div6 = limit // 6
    print(f"Integers in 1..{limit} divisible by 2 or 3: {div2} + {div3} - {div6} = {div2 + div3 - div6}")


def lesson_probability_distributions(demo: bool = False) -> None:
    heading("11. Conditional Probability, Bayes & Binomial Distribution")
    # Classic Bayes medical test example
    prior = 0.01 if demo else get_float("Prior prevalence P(D) [0.01]: ", 0.01, minimum=0.0001, maximum=0.9999)
    sens = 0.99
    false_pos = 0.05
    post = bayes_posterior(prior, sens, false_pos)
    print(f"Bayes test (prevalence={prior:.3f}, sensitivity={sens}, false_pos={false_pos}):")
    print(f"  P(Condition | Positive Test) = {post:.4f} ({post*100:.2f}%)")

    n_trials, p_succ = 10, 0.3
    mean_b = n_trials * p_succ
    var_b = n_trials * p_succ * (1 - p_succ)
    print(f"\nX ~ Binomial(n={n_trials}, p={p_succ}): E[X] = {mean_b:g}, Var(X) = {var_b:.2f}")
    for k in range(0, 7):
        prob = binomial_pmf(n_trials, k, p_succ)
        print(f"  P(X={k:2d}) = {prob:.4f} | {'#' * int(round(prob * 40))}")


def lesson_series_and_challenge(demo: bool = False) -> None:
    heading("12. Infinite Series, Convergence & Challenge")
    r = 0.5 if demo else get_float("Common ratio r in sum (1 * r^k) [0.5]: ", 0.5)
    inf_sum = infinite_geometric_sum(1.0, r)
    if inf_sum is None:
        print(f"Geometric series with r = {r:g} diverges (|r| >= 1).")
    else:
        partial_10 = sum(r ** k for k in range(10))
        print(f"Infinite sum 1 / (1 - {r:g}) = {inf_sum:.6f} (10-term partial sum = {partial_10:.6f})")

    # Basel series preview: sum_{n=1}^N 1/n^2 -> pi^2 / 6
    basel_1000 = sum(1.0 / (n * n) for n in range(1, 1001))
    print(f"Basel partial sum (N=1000): {basel_1000:.6f} vs pi^2/6 = {math.pi**2 / 6:.6f}")

    questions = [
        ("Derivative d/dx(x^3) at x = 2?", "12", "3x^2 at x = 2 gives 3 * 4 = 12."),
        ("Value of det([[3, 1], [1, 2]])?", "5", "3*2 - 1*1 = 5."),
        ("Modulus |3 + 4j|?", "5", "sqrt(3^2 + 4^2) = 5."),
        ("Infinite geometric sum 1 + 1/2 + 1/4 + ...?", "2", "a / (1 - r) = 1 / (1 - 1/2) = 2."),
        ("Coefficient of x^2 y^3 in (x + y)^5?", "10", "C(5, 3) = 10."),
    ]
    print("\nChallenge Review:")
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
        ("Sets, subsets & relations", lesson_sets_and_relations),
        ("Inverse, composite & special functions", lesson_functions),
        ("Limits, continuity & differentiation", lesson_calculus_derivatives),
        ("Integration, motion & area", lesson_calculus_integration),
        ("Complex numbers & De Moivre", lesson_complex_numbers),
        ("Matrices, determinants & systems", lesson_matrices),
        ("Trigonometric equations & identities", lesson_trigonometry_advanced),
        ("Coordinate geometry: circles & conics", lesson_conics),
        ("2D & 3D vectors", lesson_vectors),
        ("Combinatorics & Binomial Theorem", lesson_combinatorics),
        ("Conditional probability, Bayes & Binomial dist", lesson_probability_distributions),
        ("Infinite series & advanced challenge", lesson_series_and_challenge),
    ]


def run_all_lessons() -> None:
    """Print demonstrations for all 12 lessons."""
    for _, func in lesson_catalog():
        func(True)


def run_self_tests() -> bool:
    """Verify core Level 7 mathematical functions."""
    dm, direct = de_moivre(2.0, 30.0, 4)
    inv = inv2([[3.0, 1.0], [1.0, 2.0]])
    checks = [
        (relation_properties([0, 1, 2], {(0, 0), (1, 1), (2, 2), (0, 2), (2, 0)})["equivalence"], "relation_properties"),
        (compose(lambda x: 2 * x + 1, lambda x: x * x)(3) == 19, "compose"),
        (special_function_values(-2.3)["floor"] == -3.0 and special_function_values(-2.3)["signum"] == -1.0, "special_function_values"),
        (math.isclose(numerical_derivative(lambda x: x ** 3, 2.0), 12.0, rel_tol=1e-6), "numerical_derivative"),
        (math.isclose(numerical_integral(lambda x: 2 * x, 1.0, 4.0, 100), 15.0, rel_tol=1e-9), "numerical_integral"),
        (cmath.isclose(dm, direct, rel_tol=1e-9), "de_moivre"),
        (det2([[3, 1], [1, 2]]) == 5 and det3([[1, 0, 0], [0, 2, 0], [0, 0, 3]]) == 6, "determinants"),
        (inv is not None and math.isclose(mat_mul([[3.0, 1.0], [1.0, 2.0]], inv)[0][0], 1.0, rel_tol=1e-9), "inv2_and_mat_mul"),
        (math.isclose(conic_properties("ellipse", 5.0, 3.0)["eccentricity"], 0.8, rel_tol=1e-9), "conic_properties"),
        (vec_cross((1, 0, 0), (0, 1, 0)) == (0, 0, 1) and math.isclose(vec_angle_deg((1, 0), (0, 1)), 90.0), "vectors"),
        (binomial_expansion(2, 3, 4) == ([1, 4, 6, 4, 1], 625.0), "binomial_expansion"),
        (math.isclose(bayes_posterior(0.01, 0.99, 0.05), 0.0099 / (0.0099 + 0.99 * 0.05), rel_tol=1e-9), "bayes_posterior"),
        (math.isclose(sum(binomial_pmf(4, k, 0.4) for k in range(5)), 1.0, rel_tol=1e-9), "binomial_pmf"),
        (infinite_geometric_sum(1.0, 0.5) == 2.0 and infinite_geometric_sum(1.0, 1.0) is None, "infinite_geometric_sum"),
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
        print("Explore advanced secondary mathematics (ages 16-18) with Python.\n")
        for idx, (name, _) in enumerate(catalog, 1):
            print(f"{idx:2}. {name}")
        print("13. Run all lesson demonstrations")
        print(" 0. Exit")

        choice = get_int("\nSelect a lesson: ", 0, minimum=0, maximum=13)
        if choice == 0:
            print("Ready for university mathematics and formal proof. Goodbye!")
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
        description="Advanced secondary mathematics lab for ages 16-18 (standard library only)."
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
