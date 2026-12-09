#!/usr/bin/env python3
"""LEVEL 6 MATHEMATICS PLAY LAB (AGES 13–16: SECONDARY MATHEMATICS).

An interactive, standard-library-only Python laboratory bridging secondary
school mathematics and computational reasoning ("Why is this formula always
true?").

Run:
    python level6_age13_16_math_lab.py            # interactive menu
    python level6_age13_16_math_lab.py --all      # print all lesson demos
    python level6_age13_16_math_lab.py --lesson 2 # print one lesson demo
    python level6_age13_16_math_lab.py --self-test
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import math
import random
import statistics
import sys
from typing import Callable, Sequence


TITLE = "LEVEL 6 | SECONDARY MATHEMATICS LAB | AGES 13-16"
DIVIDER = "=" * 70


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
    """Read a numeric value with a default fallback and optional bounds."""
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


def solve_linear_system(
    a1: float, b1: float, c1: float, a2: float, b2: float, c2: float
) -> tuple[str, tuple[Fraction, Fraction] | None]:
    """Solve a1*x + b1*y = c1 and a2*x + b2*y = c2 using exact Fractions."""
    fa1, fb1, fc1 = Fraction(a1).limit_denominator(), Fraction(b1).limit_denominator(), Fraction(c1).limit_denominator()
    fa2, fb2, fc2 = Fraction(a2).limit_denominator(), Fraction(b2).limit_denominator(), Fraction(c2).limit_denominator()
    det = fa1 * fb2 - fa2 * fb1
    if det == 0:
        if fa1 * fc2 == fa2 * fc1 and fb1 * fc2 == fb2 * fc1:
            return ("infinitely_many", None)
        return ("none", None)
    x = (fc1 * fb2 - fc2 * fb1) / det
    y = (fa1 * fc2 - fa2 * fc1) / det
    return ("unique", (x, y))


def solve_quadratic(a: float, b: float, c: float) -> dict[str, object]:
    """Solve a*x^2 + b*x + c = 0, returning discriminant, vertex, and roots."""
    if a == 0:
        if b == 0:
            return {"kind": "degenerate", "roots": ()}
        return {"kind": "linear", "roots": (-c / b,)}
    discriminant = b * b - 4 * a * c
    h = -b / (2 * a)
    k = a * h * h + b * h + c
    if discriminant > 0:
        root_d = math.sqrt(discriminant)
        r1 = (-b - root_d) / (2 * a)
        r2 = (-b + root_d) / (2 * a)
        return {
            "kind": "two_real",
            "discriminant": discriminant,
            "vertex": (h, k),
            "roots": tuple(sorted((r1, r2))),
        }
    if discriminant == 0:
        return {
            "kind": "repeated_real",
            "discriminant": 0.0,
            "vertex": (h, k),
            "roots": (h,),
        }
    imag = math.sqrt(-discriminant) / (2 * abs(a))
    return {
        "kind": "complex",
        "discriminant": discriminant,
        "vertex": (h, k),
        "roots": (complex(h, -imag), complex(h, imag)),
    }


def format_linear_factor(offset: int) -> str:
    """Format (x + offset) cleanly with readable signs."""
    if offset == 0:
        return "x"
    sign = "+" if offset > 0 else "-"
    return f"(x {sign} {abs(offset)})"


def format_quadratic(b: int, c: int) -> str:
    """Format x^2 + bx + c cleanly with readable signs."""
    parts = ["x^2"]
    if b != 0:
        parts.append(f"{'+' if b > 0 else '-'} {abs(b)}x")
    if c != 0:
        parts.append(f"{'+' if c > 0 else '-'} {abs(c)}")
    return " ".join(parts)
def evaluate_polynomial(coeffs: Sequence[float], x: float) -> float:
    """Evaluate a polynomial using Horner's method; coeffs highest power first."""
    result = 0.0
    for coeff in coeffs:
        result = result * x + coeff
    return result


def factor_monic_quadratic(b: int, c: int) -> tuple[int, int] | None:
    """Find integer (p, q) such that x^2 + b*x + c = (x + p)(x + q), if any."""
    if c == 0:
        return tuple(sorted((0, b)))
    limit = math.isqrt(abs(c))
    for d in range(1, limit + 1):
        if c % d == 0:
            for sign in (1, -1):
                p = sign * d
                q = c // p
                if p + q == b:
                    return tuple(sorted((p, q)))
    return None


def solve_linear_inequality(a: float, b: float, c: float, op: str = "<") -> str:
    """Solve a*x + b <op> c where op is '<', '<=', '>', or '>='."""
    flip = {"<": ">", "<=": ">=", ">": "<", ">=": "<="}
    if op not in flip:
        raise ValueError(f"Unsupported inequality operator: {op}")
    rhs = c - b
    if a == 0:
        holds = {
            "<": b < c,
            "<=": b <= c,
            ">": b > c,
            ">=": b >= c,
        }[op]
        return "All real numbers" if holds else "No solution"
    if a > 0:
        return f"x {op} {rhs / a:.4g}"
    return f"x {flip[op]} {rhs / a:.4g}"


def arithmetic_progression(first: float, diff: float, n: int) -> tuple[list[float], float]:
    """Return first n terms and sum S_n of an arithmetic progression."""
    if n < 0:
        raise ValueError("n must be non-negative")
    terms = [first + i * diff for i in range(n)]
    total = n * (2 * first + (n - 1) * diff) / 2
    return terms, total


def geometric_progression(first: float, ratio: float, n: int) -> tuple[list[float], float]:
    """Return first n terms and sum S_n of a geometric progression."""
    if n < 0:
        raise ValueError("n must be non-negative")
    terms = [first * (ratio ** i) for i in range(n)]
    if ratio == 1:
        total = first * n
    else:
        total = first * (1 - ratio ** n) / (1 - ratio)
    return terms, total


def classify_triangle_by_sides(a: float, b: float, c: float) -> str:
    """Classify a triangle using triangle inequality and Pythagoras converse."""
    sides = sorted((a, b, c))
    if sides[0] <= 0 or sides[0] + sides[1] <= sides[2]:
        return "invalid"
    sq_sum = sides[0] ** 2 + sides[1] ** 2
    sq_long = sides[2] ** 2
    if math.isclose(sq_sum, sq_long, rel_tol=1e-9, abs_tol=1e-9):
        return "right-angled"
    if sq_sum > sq_long:
        return "acute-angled"
    return "obtuse-angled"


def line_from_points(p1: tuple[float, float], p2: tuple[float, float]) -> dict[str, object]:
    """Compute distance, midpoint, gradient, and equation between two points."""
    x1, y1 = p1
    x2, y2 = p2
    dx, dy = x2 - x1, y2 - y1
    dist = math.hypot(dx, dy)
    mid = ((x1 + x2) / 2, (y1 + y2) / 2)
    if dx == 0:
        return {
            "distance": dist,
            "midpoint": mid,
            "slope": None,
            "intercept": None,
            "equation": f"x = {x1:g}",
        }
    slope = dy / dx
    intercept = y1 - slope * x1
    if math.isclose(intercept, 0.0, abs_tol=1e-12):
        eq = f"y = {slope:.4g}x"
    else:
        sign = "+" if intercept > 0 else "-"
        eq = f"y = {slope:.4g}x {sign} {abs(intercept):.4g}"
    return {
        "distance": dist,
        "midpoint": mid,
        "slope": slope,
        "intercept": intercept,
        "equation": eq,
    }


def cosine_rule_side(a: float, b: float, angle_c_deg: float) -> float:
    """Return side c given sides a, b and included angle C in degrees."""
    if a <= 0 or b <= 0 or not (0 < angle_c_deg < 180):
        raise ValueError("Sides must be positive and 0 < angle < 180")
    c_sq = a * a + b * b - 2 * a * b * math.cos(math.radians(angle_c_deg))
    return math.sqrt(max(0.0, c_sq))


def render_ascii_plot(
    fn: Callable[[float], float],
    x_min: int = -5,
    x_max: int = 5,
    y_min: int = -4,
    y_max: int = 8,
) -> str:
    """Render a compact ASCII coordinate plot for integer x values."""
    rows = []
    samples = {x: round(fn(x)) for x in range(x_min, x_max + 1)}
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
    rows.append(f"    x from {x_min} to {x_max} (tick '+' every 2 units, '^' at x=0)")
    return "\n".join(rows)


def quartiles_and_iqr(values: Sequence[float]) -> dict[str, float]:
    """Compute min, Q1, median, Q3, max, IQR, and population std dev."""
    ordered = sorted(values)
    if len(ordered) < 2:
        raise ValueError("Need at least two observations")
    qs = statistics.quantiles(ordered, n=4, method="inclusive")
    return {
        "min": ordered[0],
        "q1": qs[0],
        "median": qs[1],
        "q3": qs[2],
        "max": ordered[-1],
        "iqr": qs[2] - qs[0],
        "mean": statistics.mean(ordered),
        "pstdev": statistics.pstdev(ordered),
    }


def verify_odd_sum_induction(max_n: int) -> bool:
    """Verify 1 + 3 + 5 + ... + (2n - 1) == n^2 for all 1 <= n <= max_n."""
    running_sum = 0
    for n in range(1, max_n + 1):
        running_sum += 2 * n - 1
        if running_sum != n * n:
            return False
    return True


def euclid_prime_factor_step(primes: Sequence[int]) -> tuple[int, list[int]]:
    """Compute N = prod(primes) + 1 and return N with its prime factors."""
    product = 1
    for p in primes:
        product *= p
    candidate = product + 1
    factors: list[int] = []
    remaining = candidate
    d = 2
    while d * d <= remaining:
        while remaining % d == 0:
            factors.append(d)
            remaining //= d
        d += 1
    if remaining > 1:
        factors.append(remaining)
    return candidate, factors


# ---------------------------------------------------------------------------
# INTERACTIVE & DEMO LESSONS
# ---------------------------------------------------------------------------


def lesson_linear_systems(demo: bool = False) -> None:
    heading("1. Linear & Simultaneous Equations")
    print("A linear equation ax + b = c has one straight-line rule; two equations")
    print("in x and y represent two lines that meet at their simultaneous solution.")
    if demo:
        a1, b1, c1, a2, b2, c2 = 2, 1, 7, 1, -1, 2
    else:
        print("\nSolve: a1*x + b1*y = c1  and  a2*x + b2*y = c2")
        a1 = get_float("a1 [2]: ", 2)
        b1 = get_float("b1 [1]: ", 1)
        c1 = get_float("c1 [7]: ", 7)
        a2 = get_float("a2 [1]: ", 1)
        b2 = get_float("b2 [-1]: ", -1)
        c2 = get_float("c2 [2]: ", 2)

    kind, sol = solve_linear_system(a1, b1, c1, a2, b2, c2)
    print(f"\nSystem: {a1:g}x + ({b1:g})y = {c1:g}  and  {a2:g}x + ({b2:g})y = {c2:g}")
    if kind == "unique" and sol is not None:
        x, y = sol
        print(f"Unique intersection: x = {x}, y = {y}")
    elif kind == "infinitely_many":
        print("Coincident lines: infinitely many solutions.")
    else:
        print("Parallel lines: no simultaneous solution.")


def lesson_quadratics(demo: bool = False) -> None:
    heading("2. Quadratic Equations & Discriminant")
    print("For ax^2 + bx + c = 0, the discriminant D = b^2 - 4ac reveals how")
    print("many real roots exist, and completing the square locates the vertex (h, k).")
    if demo:
        a, b, c = 1.0, -5.0, 6.0
    else:
        a = get_float("Coefficient a [1]: ", 1.0)
        b = get_float("Coefficient b [-5]: ", -5.0)
        c = get_float("Coefficient c [6]: ", 6.0)

    info = solve_quadratic(a, b, c)
    print(f"\nEquation: {a:g}x^2 + ({b:g})x + ({c:g}) = 0")
    print("Classification:", info["kind"])
    if "discriminant" in info:
        print(f"Discriminant D = {info['discriminant']:.4g}")
        print(f"Vertex (h, k)  = {info['vertex']}")
    print("Roots:", info["roots"])


def lesson_polynomials_and_identities(demo: bool = False) -> None:
    heading("3. Polynomials, Factorisation & Identities")
    print("Key algebraic identities hold for EVERY real number a and b:")
    print("  (a + b)^2 = a^2 + 2ab + b^2")
    print("  (a - b)^2 = a^2 - 2ab + b^2")
    print("  a^2 - b^2 = (a - b)(a + b)")

    a, b = (7, 3) if demo else (get_int("\nTest identity with a [7]: ", 7), get_int("Test with b [3]: ", 3))
    print(f"Difference of squares check: {a}^2 - {b}^2 = {a*a - b*b}, (a-b)(a+b) = {(a-b)*(a+b)}")

    coef_b, coef_c = (-5, 6) if demo else (
        get_int("Factor x^2 + bx + c -> b [-5]: ", -5),
        get_int("Factor x^2 + bx + c -> c [6]: ", 6),
    )
    factored = factor_monic_quadratic(coef_b, coef_c)
    expr_str = format_quadratic(coef_b, coef_c)
    if factored is None:
        print(f"{expr_str} has no integer factorisation.")
    else:
        p, q = factored
        print(f"{expr_str} = {format_linear_factor(p)}{format_linear_factor(q)}")

    # Remainder theorem check on P(x) = x^3 - 4x^2 + x + 6 at x = 2
    coeffs = [1, -4, 1, 6]
    print("P(x) = x^3 - 4x^2 + x + 6; P(2) =", evaluate_polynomial(coeffs, 2), "(so x - 2 is a factor)")


def lesson_inequalities_and_series(demo: bool = False) -> None:
    heading("4. Inequalities, Sequences & Series")
    print("Rule to remember: multiplying or dividing an inequality by a NEGATIVE")
    print("number reverses the inequality direction.")
    print("Example: -2x + 3 < 11  ->  -2x < 8  -> ", solve_linear_inequality(-2, 3, 11, "<"))

    n = 6 if demo else get_int("\nNumber of series terms n [6]: ", 6, minimum=1, maximum=25)
    ap_terms, ap_sum = arithmetic_progression(3, 4, n)
    gp_terms, gp_sum = geometric_progression(2, 3, n)
    print(f"AP (a=3, d=4, n={n}): terms = {ap_terms}, S_n = {ap_sum:g}")
    print(f"GP (a=2, r=3, n={n}): terms = {gp_terms}, S_n = {gp_sum:g}")


def lesson_euclidean_geometry(demo: bool = False) -> None:
    heading("5. Euclidean & Circle Theorems")
    print("Triangle Inequality: two sides must sum to strictly more than the third.")
    print("Pythagoras Converse: compare a^2 + b^2 with c^2 (longest side c).")
    if demo:
        sides = (5.0, 12.0, 13.0)
    else:
        sides = (
            get_float("Side a [5]: ", 5.0),
            get_float("Side b [12]: ", 12.0),
            get_float("Side c [13]: ", 13.0),
        )
    print(f"Triangle {sides} -> {classify_triangle_by_sides(*sides)}")
    print("\nCircle Theorems:")
    print("- Angle at the centre is twice the angle at the circumference (same arc).")
    print("- Thales' Theorem: any angle inscribed in a semicircle is 90 degrees.")
    print("- Opposite angles of a cyclic quadrilateral sum to 180 degrees.")


def lesson_coordinate_geometry(demo: bool = False) -> None:
    heading("6. Coordinate Geometry")
    if demo:
        p1, p2 = (1.0, 2.0), (5.0, 10.0)
    else:
        p1 = (get_float("Point A x [1]: ", 1.0), get_float("Point A y [2]: ", 2.0))
        p2 = (get_float("Point B x [5]: ", 5.0), get_float("Point B y [10]: ", 10.0))

    info = line_from_points(p1, p2)
    print(f"Segment from {p1} to {p2}:")
    print(f"  Length     = {info['distance']:.4f}")
    print(f"  Midpoint   = {info['midpoint']}")
    print(f"  Equation   = {info['equation']}")
    if info["slope"] is not None and info["slope"] != 0:
        perp_slope = -1.0 / float(info["slope"])
        print(f"  Perpendicular gradient (m1 * m2 = -1): {perp_slope:.4g}")


def lesson_trigonometry(demo: bool = False) -> None:
    heading("7. Trigonometry, Identities & Heights")
    theta = 35.0 if demo else get_float("Angle in degrees [35]: ", 35.0, minimum=1.0, maximum=89.0)
    rad = math.radians(theta)
    s, c = math.sin(rad), math.cos(rad)
    print(f"sin({theta}°) = {s:.4f}, cos({theta}°) = {c:.4f}, tan({theta}°) = {math.tan(rad):.4f}")
    print(f"Pythagorean identity check: sin^2 + cos^2 = {s*s + c*c:.12f}")

    # Height & distance problem
    dist_m = 40.0 if demo else get_float("Observer distance from tower base (m) [40]: ", 40.0, minimum=0.1)
    tower_height = dist_m * math.tan(rad)
    print(f"Angle of elevation {theta}° at {dist_m:g} m -> tower height = {tower_height:.2f} m")

    # Cosine rule example: sides 7, 10 with included angle 60 degrees
    side_c = cosine_rule_side(7, 10, 60)
    print(f"Cosine rule (a=7, b=10, C=60°): c = sqrt(7^2 + 10^2 - 2*7*10*cos(60°)) = {side_c:.4f}")


def lesson_functions_and_graphs(demo: bool = False) -> None:
    heading("8. Functions, Domain/Range & Transformations")
    print("Domain restriction examples:")
    print("  1) f(x) = 1 / (x - 2)  -> domain excludes x = 2")
    print("  2) g(x) = sqrt(x - 3)  -> domain requires x >= 3, range y >= 0")

    shift_h = 1.0 if demo else get_float("\nHorizontal shift h in f(x) = (x - h)^2 + k [1]: ", 1.0)
    shift_k = -2.0 if demo else get_float("Vertical shift k [-2]: ", -2.0)

    print(f"\nGraph of f(x) = (x - ({shift_h:g}))^2 + ({shift_k:g}):")
    print(render_ascii_plot(lambda x: (x - shift_h) ** 2 + shift_k, x_min=-4, x_max=6, y_min=-3, y_max=9))


def lesson_statistics_spread(demo: bool = False) -> None:
    heading("9. Statistics: Quartiles, IQR & Standard Deviation")
    scores = [12, 15, 17, 18, 19, 21, 22, 24, 27, 31] if demo else None
    if scores is None:
        try:
            raw = input("Enter numbers separated by spaces [12 15 17 18 19 21 22 24 27 31]: ").strip()
        except EOFError:
            raw = ""
        if not raw:
            scores = [12, 15, 17, 18, 19, 21, 22, 24, 27, 31]
        else:
            try:
                scores = [float(tok) for tok in raw.split()]
            except ValueError:
                print("Invalid numbers; using sample dataset.")
                scores = [12, 15, 17, 18, 19, 21, 22, 24, 27, 31]
    if len(scores) < 2:
        print("Need at least 2 values.")
        return

    summary = quartiles_and_iqr(scores)
    print("Summary:", {k: round(v, 3) for k, v in summary.items()})


def lesson_probability_and_counting(demo: bool = False) -> None:
    heading("10. Probability Rules & Counting Principles")
    n, k = (10, 3) if demo else (
        get_int("Total items n [10]: ", 10, minimum=0, maximum=20),
        get_int("Chosen items k [3]: ", 3, minimum=0, maximum=20),
    )
    if k <= n:
        print(f"Permutations P({n}, {k}) = {math.perm(n, k)}")
        print(f"Combinations C({n}, {k}) = {math.comb(n, k)}")
    else:
        print("k cannot exceed n.")

    # Addition rule & conditional simulation (drawing 2 aces without replacement)
    p_two_aces = (4 / 52) * (3 / 51)
    rng = random.Random(2026)
    trials = 20_000
    deck = [1] * 4 + [0] * 48
    hits = 0
    for _ in range(trials):
        hand = rng.sample(deck, 2)
        if sum(hand) == 2:
            hits += 1
    print(f"P(2 aces without replacement): theory = {p_two_aces:.5f}, sim = {hits / trials:.5f}")


def lesson_reasoning_and_proof(demo: bool = False) -> None:
    heading("11. Mathematical Reasoning, Contradiction & Induction")
    print("A. Direct Proof: Sum of two odd integers is always even.")
    print("   (2m + 1) + (2n + 1) = 2(m + n + 1), clearly divisible by 2.")

    print("\nB. Proof by Contradiction (Euclid's Infinitude of Primes):")
    sample_primes = [2, 3, 5, 7]
    candidate, factors = euclid_prime_factor_step(sample_primes)
    print(f"   N = ({' * '.join(map(str, sample_primes))}) + 1 = {candidate}")
    print(f"   Prime factors of N = {factors} (none are in {sample_primes}!)")

    n_limit = 15 if demo else get_int("\nVerify induction 1+3+...+(2n-1) = n^2 up to n [15]: ", 15, minimum=1, maximum=100)
    ok = verify_odd_sum_induction(n_limit)
    print(f"C. Induction Base Case (n=1): 1 = 1^2. Checked up to n={n_limit}: {ok}")
    print("   Inductive step: n^2 + (2n + 1) = (n + 1)^2, so P(n) => P(n + 1).")


def lesson_challenge(demo: bool = False) -> None:
    heading("12. Secondary Mathematics Challenge")
    questions = [
        ("Discriminant of x^2 - 6x + 9 = 0?", "0", "D = (-6)^2 - 4(1)(9) = 0 (repeated root x = 3)."),
        ("Gradient perpendicular to y = 2x + 5?", "-1/2", "Perpendicular slopes multiply to -1: 2 * (-1/2) = -1."),
        ("Value of sin^2(37°) + cos^2(37°)?", "1", "Pythagorean identity: sin^2(theta) + cos^2(theta) = 1."),
        ("Number of ways to choose 2 from 5 items C(5,2)?", "10", "5 * 4 / 2 = 10."),
        ("Solution of -3x >= 12 (write e.g. x<=-4)?", "x<=-4", "Dividing by -3 reverses >= to <=."),
    ]
    if demo:
        for idx, (q, ans, why) in enumerate(questions, 1):
            print(f"Q{idx}. {q}  ->  {ans}  ({why})")
        return

    score = 0
    for idx, (q, ans, why) in enumerate(questions, 1):
        try:
            resp = input(f"\nQ{idx}. {q} ").strip().lower().replace(" ", "")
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
        ("Linear & simultaneous equations", lesson_linear_systems),
        ("Quadratic equations & discriminant", lesson_quadratics),
        ("Polynomials, factorisation & identities", lesson_polynomials_and_identities),
        ("Inequalities, sequences & series", lesson_inequalities_and_series),
        ("Euclidean & circle theorems", lesson_euclidean_geometry),
        ("Coordinate geometry", lesson_coordinate_geometry),
        ("Trigonometry & heights/distances", lesson_trigonometry),
        ("Functions & graph transformations", lesson_functions_and_graphs),
        ("Statistics: quartiles, IQR & spread", lesson_statistics_spread),
        ("Probability & counting principles", lesson_probability_and_counting),
        ("Reasoning, contradiction & induction", lesson_reasoning_and_proof),
        ("Mixed secondary challenge", lesson_challenge),
    ]


def run_all_lessons() -> None:
    """Print demonstrations for all 12 lessons."""
    for _, func in lesson_catalog():
        func(True)


def run_self_tests() -> bool:
    """Verify core mathematical helper functions."""
    checks = [
        (solve_linear_system(2, 1, 7, 1, -1, 2) == ("unique", (Fraction(3), Fraction(1))), "solve_linear_system"),
        (solve_quadratic(1, -5, 6)["roots"] == (2.0, 3.0), "solve_quadratic"),
        (evaluate_polynomial([1, -4, 1, 6], 2) == 0.0, "evaluate_polynomial"),
        (factor_monic_quadratic(-5, 6) == (-3, -2), "factor_monic_quadratic"),
        (solve_linear_inequality(-2, 3, 11, "<") == "x > -4", "solve_linear_inequality"),
        (arithmetic_progression(3, 4, 4) == ([3, 7, 11, 15], 36.0), "arithmetic_progression"),
        (geometric_progression(2, 3, 4) == ([2, 6, 18, 54], 80.0), "geometric_progression"),
        (classify_triangle_by_sides(5, 12, 13) == "right-angled", "classify_triangle_by_sides"),
        (line_from_points((0, 1), (2, 5))["slope"] == 2.0, "line_from_points"),
        (math.isclose(cosine_rule_side(7, 10, 60), math.sqrt(79), rel_tol=1e-9), "cosine_rule_side"),
        (quartiles_and_iqr([1, 2, 3, 4, 5])["median"] == 3.0, "quartiles_and_iqr"),
        (verify_odd_sum_induction(30), "verify_odd_sum_induction"),
        (euclid_prime_factor_step([2, 3, 5])[0] == 31, "euclid_prime_factor_step"),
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
        print("Explore secondary mathematics (ages 13-16) with Python.\n")
        for idx, (name, _) in enumerate(catalog, 1):
            print(f"{idx:2}. {name}")
        print("13. Run all lesson demonstrations")
        print(" 0. Exit")

        choice = get_int("\nSelect a lesson: ", 0, minimum=0, maximum=13)
        if choice == 0:
            print("Keep asking 'Why is this formula always true?' Goodbye!")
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
        description="Secondary mathematics lab for ages 13-16 (standard library only)."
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
