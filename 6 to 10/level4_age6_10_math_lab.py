#!/usr/bin/env python3
"""LEVEL 4 MATHEMATICS PLAY LAB (AGES 6–10: PRIMARY MATHEMATICS).

An interactive, standard-library-only Python laboratory bridging hands-on
primary mathematics—place value, divisibility, four operations, fractions,
decimals, percentages, ratios, angles, symmetry, measurement (including
temperature and money), patterns, data charts, early algebra, word problems,
and coordinate grids—to clear computational exploration.

Run:
    python level4_age6_10_math_lab.py            # interactive menu
    python level4_age6_10_math_lab.py --all      # print all lesson demos
    python level4_age6_10_math_lab.py --lesson 1 # print one lesson demo
    python level4_age6_10_math_lab.py --self-test
"""

from __future__ import annotations

import argparse
from fractions import Fraction
from math import gcd, isqrt
import sys
from typing import Callable, Sequence


TITLE = "LEVEL 4 | PRIMARY MATHEMATICS PLAY LAB | AGES 6–10"
DIVIDER = "=" * 68


def heading(text: str) -> None:
    """Print a section banner."""
    print(f"\n{DIVIDER}\n{text.upper()}\n{DIVIDER}")


def read_int(prompt: str, default: int) -> int:
    """Read an integer from standard input, falling back to default."""
    try:
        s = input(prompt).strip()
    except EOFError:
        return default
    if not s:
        return default
    try:
        return int(s)
    except ValueError:
        print("Invalid integer; using", default)
        return default


# ---------------------------------------------------------------------------
# PURE MATHEMATICAL HELPERS (IMPORTABLE BY THE WORKBOOK & TESTS)
# ---------------------------------------------------------------------------


def expanded_form(n: int) -> str:
    """Return expanded base-10 notation for a whole number (e.g., 3482 -> '3000 + 400 + 80 + 2')."""
    s = str(abs(n))
    terms = [str(int(d) * 10 ** (len(s) - i - 1)) for i, d in enumerate(s) if d != "0"]
    return " + ".join(terms) if terms else "0"


def is_prime(n: int) -> bool:
    """Return True if integer n is prime."""
    return n >= 2 and all(n % d != 0 for d in range(2, isqrt(n) + 1))


def divisibility_checks(n: int) -> dict[int, bool]:
    """Check standard primary divisibility rules for 2, 3, 5, 9, and 10."""
    digit_sum = sum(int(d) for d in str(abs(n)))
    return {
        2: n % 2 == 0,
        3: digit_sum % 3 == 0,
        5: n % 5 == 0,
        9: digit_sum % 9 == 0,
        10: n % 10 == 0,
    }


def simplify_ratio(a: int, b: int) -> tuple[int, int]:
    """Simplify integer ratio a : b to lowest terms."""
    if a == 0 and b == 0:
        raise ValueError("Ratio 0:0 is undefined")
    g = gcd(abs(a), abs(b))
    return a // g, b // g


def classify_angle(deg: float) -> str:
    """Classify an angle in degrees (acute, right, obtuse, straight)."""
    if 0 < deg < 90:
        return "acute"
    if deg == 90:
        return "right"
    if 90 < deg < 180:
        return "obtuse"
    if deg == 180:
        return "straight"
    return "reflex or full turn"


def celsius_to_fahrenheit(c: float) -> float:
    """Convert Celsius temperature to Fahrenheit."""
    return c * 9.0 / 5.0 + 32.0


def render_grid_with_points(
    points: dict[str, tuple[int, int]], width: int = 6, height: int = 5
) -> str:
    """Render an ASCII first-quadrant coordinate grid showing labelled points."""
    lookup = {pos: name[0].upper() for name, pos in points.items()}
    rows = []
    for y in range(height, -1, -1):
        cells = []
        for x in range(width + 1):
            cells.append(lookup.get((x, y), "."))
        rows.append(f"y={y} | " + "  ".join(cells))
    rows.append("    +-" + "---" * (width + 1))
    rows.append("      " + "  ".join(str(x) for x in range(width + 1)) + "  (x)")
    return "\n".join(rows)


# ---------------------------------------------------------------------------
# 11 DETAILED INTERACTIVE & DEMO LESSONS
# ---------------------------------------------------------------------------


def number_system(demo: bool = False) -> None:
    heading("1. Number System, Place Value, Primes & Divisibility")
    n = 3482 if demo else read_int("Enter a whole number [3482]: ", 3482)
    print(f"Number: {n:,}")
    print("Expanded form:", expanded_form(n))
    for label, val in zip(("Thousands", "Hundreds", "Tens", "Ones"), f"{abs(n)%10000:04d}"):
        print(f"  {label:10s}: {val}")

    x = 29 if demo else read_int("\nCheck prime & factors for [29]: ", 29)
    print(f"{x} is {'prime' if is_prime(x) else 'composite/other'}")
    if x > 0:
        print("Factors:", [d for d in range(1, x + 1) if x % d == 0])
    print("Primes up to 30:", [k for k in range(2, 31) if is_prime(k)])
    print("Divisibility rules for 126:", divisibility_checks(126))


def arithmetic(demo: bool = False) -> None:
    heading("2. Four Operations & Mental Strategies")
    a = 24 if demo else read_int("First number [24]: ", 24)
    b = 6 if demo else read_int("Second number [6]: ", 6)
    print(f"Addition:       {a} + {b} = {a + b}")
    print(f"Subtraction:    {a} - {b} = {a - b}")
    print(f"Multiplication: {a} x {b} = {a * b}  (check: {b} equal groups of {a})")
    if b != 0:
        print(f"Division:       {a} / {b} = {a // b} remainder {a % b}  (exact: {a / b:.3f})")
    else:
        print("Division by zero is undefined.")

    print("\nExample B — Area-model break-apart for 24 x 16:")
    print("  (20 + 4) x (10 + 6) = 20*10 + 20*6 + 4*10 + 4*6 = 200 + 120 + 40 + 24 = 384")
    print("Example C — Sharing 17 sweets among 4 friends: 17 = 4 * 4 + 1 (4 each, 1 left over)")


def fractions(demo: bool = False) -> None:
    heading("3. Fractions, Decimals, Percentages & Ratios")
    a = 3 if demo else read_int("Numerator [3]: ", 3)
    b = 4 if demo else read_int("Denominator [4]: ", 4)
    if b == 0:
        print("Denominator cannot be zero.")
        return
    f = Fraction(a, b)
    print(f"Fraction {a}/{b}: simplified = {f}, decimal = {float(f)}, percentage = {float(f) * 100:.1f}%")

    # Visual fraction strip
    parts = max(1, min(b, 12))
    filled = max(0, min(a, parts))
    print("Visual bar: [" + "#" * filled + "-" * (parts - filled) + f"] ({filled}/{parts})")

    # Sum & ratio example
    print("Addition example: 1/4 + 2/4 =", Fraction(1, 4) + Fraction(2, 4))
    ra, rb = simplify_ratio(12, 18)
    print(f"Ratio & Proportion: 12 : 18 simplifies to {ra} : {rb}; scaled x3 -> {ra * 3} : {rb * 3}")


def geometry(demo: bool = False) -> None:
    heading("4. Geometry: Points, Rays, Angles, Shapes & Symmetry")
    shapes = {
        "Triangle": "3 sides, 3 vertices",
        "Square": "4 equal sides, 4 right angles, 4 lines of symmetry",
        "Rectangle": "opposite sides equal, 4 right angles, 2 lines of symmetry",
        "Pentagon": "5 sides, 5 angles",
        "Hexagon": "6 sides, 6 angles",
        "Circle": "curved boundary, infinitely many symmetry lines",
    }
    for name, desc in shapes.items():
        print(f"  {name:10s}: {desc}")

    print("\nPoints, Lines, Rays & Angles:")
    print("  Point (.) -> Line segment (A---B) -> Ray (A--->) -> Angle between two rays")
    for deg in (40, 90, 125, 180):
        print(f"  {deg:3d} deg -> {classify_angle(deg)} angle")

    l = 8 if demo else read_int("\nRectangle length [8]: ", 8)
    w = 3 if demo else read_int("Rectangle width [3]: ", 3)
    print(f"Rectangle {l} x {w}: Perimeter = {2 * (l + w)} units, Area = {l * w} sq units")
    print("3D solids: cube (dice), cuboid (cereal box), sphere (ball), cylinder (can), cone (hat).")


def measurement(demo: bool = False) -> None:
    heading("5. Measurement: Length, Mass, Volume, Time, Temperature & Money")
    cm = 250 if demo else read_int("Centimetres [250]: ", 250)
    g = 1500 if demo else read_int("Grams [1500]: ", 1500)
    ml = 750 if demo else read_int("Millilitres [750]: ", 750)
    mins = 135 if demo else read_int("Minutes [135]: ", 135)
    c_temp = 25 if demo else read_int("Temperature in Celsius [25]: ", 25)
    cents = 345 if demo else read_int("Item price in cents [345]: ", 345)

    print(f"  Length:      {cm} cm = {cm / 100:.2f} m")
    print(f"  Mass:        {g} g = {g / 1000:.2f} kg")
    print(f"  Volume:      {ml} mL = {ml / 1000:.2f} L")
    print(f"  Time:        {mins} min = {mins // 60} h {mins % 60} min")
    print(f"  Temperature: {c_temp} C = {celsius_to_fahrenheit(c_temp):.1f} F")
    print(f"  Money:       ${cents / 100:.2f}; paying $5.00 gives change ${(500 - cents) / 100:.2f}")


def patterns(demo: bool = False) -> None:
    heading("6. Patterns and Sequences")
    start = 2 if demo else read_int("Arithmetic start [2]: ", 2)
    step = 3 if demo else read_int("Step [3]: ", 3)
    count = 8 if demo else read_int("Terms [8]: ", 8)
    count = max(0, min(count, 30))

    print("Additive pattern:      ", [start + i * step for i in range(count)])
    print("Subtracting pattern:   ", [30 - 5 * i for i in range(6)])
    print("Doubling (x2) pattern: ", [2 * (2 ** i) for i in range(6)])
    colours = ["red", "blue", "yellow"]
    print("Repeating 3-colour:    ", [colours[i % 3] for i in range(9)])


def data_graphs(demo: bool = False) -> None:
    heading("7. Data, Tally Tables & Bar Charts")
    names = ["Apple", "Banana", "Mango", "Orange"]
    defaults = [4, 6, 3, 5]
    counts = defaults if demo else [max(0, read_int(f"{name} votes [{d}]: ", d)) for name, d in zip(names, defaults)]

    print("\nFavourite Fruit Bar Chart:")
    for name, n in zip(names, counts):
        print(f"  {name:8s} | {'#' * min(n, 40)} ({n})")
    if sum(counts):
        most = names[counts.index(max(counts))]
        fewest = names[counts.index(min(counts))]
        print(f"Total votes: {sum(counts)} | Average: {sum(counts) / len(counts):.1f}")
        print(f"Most popular: {most} | Fewest: {fewest} | Difference: {max(counts) - min(counts)}")


def algebra(demo: bool = False) -> None:
    heading("8. Early Algebra & Balance Equations")
    total = 17 if demo else read_int("Total in x + known = total [17]: ", 17)
    known = 9 if demo else read_int("Known number [9]: ", 9)
    x = total - known
    print(f"Balance equation: x + {known} = {total}")
    print(f"  Subtract {known} from both sides -> x = {total} - {known} = {x}")
    print(f"  Verify: {x} + {known} = {x + known}")
    print("Equal-bags example: 4 equal bags hold 20 marbles -> 20 / 4 = 5 marbles per bag.")


def word_problems(demo: bool = False) -> None:
    heading("9. Word-Problem Strategy (Understand -> Plan -> Solve -> Check)")
    groups = 5 if demo else read_int("Number of boxes [5]: ", 5)
    each = 6 if demo else read_int("Pencils per box [6]: ", 6)
    print(f"Example 1 (Equal groups): {groups} boxes x {each} pencils = {groups * each} pencils.")
    print("Example 2 (Equal sharing): 24 sweets shared among 6 children -> 24 // 6 = 4 sweets each.")
    print("Example 3 (Multi-step bus): 32 passengers, 9 get off, 4 get on -> 32 - 9 + 4 =", 32 - 9 + 4)


def coordinates(demo: bool = False) -> None:
    heading("10. Coordinates and Spatial Grids")
    x = 3 if demo else read_int("Treasure x coordinate (0..6) [3]: ", 3)
    y = 2 if demo else read_int("Treasure y coordinate (0..5) [2]: ", 2)
    x = max(0, min(x, 6))
    y = max(0, min(y, 5))
    points = {"Star": (2, 3), "Circle": (4, 1), "Treasure": (x, y)}
    print(render_grid_with_points(points))
    print(f"Route from origin (0, 0) to Treasure ({x}, {y}): move {x} right and {y} up (grid steps = {x + y}).")


def quiz(demo: bool = False) -> None:
    heading("11. Mixed Primary Review Challenge")
    questions = [
        ("8 x 7?", "56", "8 groups of 7 equals 56."),
        ("Half of 34?", "17", "34 / 2 = 17."),
        ("Sides in a pentagon?", "5", "Penta means five."),
        ("Next: 5, 10, 15, ...?", "20", "Add 5 each step."),
        ("1000 metres in km?", "1", "1000 m = 1 km."),
        ("Solve x + 5 = 12 -> x?", "7", "12 - 5 = 7."),
    ]
    if demo:
        for i, (q, a, why) in enumerate(questions, 1):
            print(f"Q{i}. {q} -> {a} ({why})")
        return

    score = 0
    for i, (q, a, why) in enumerate(questions, 1):
        try:
            resp = input(f"\nQ{i}. {q} ").strip()
        except EOFError:
            resp = ""
        if resp == a:
            print("Correct!", why)
            score += 1
        else:
            print(f"Answer: {a}. {why}")
    print(f"Score: {score} / {len(questions)}")


LESSONS: list[tuple[str, Callable[[bool], None]]] = [
    ("Number system, primes & divisibility", number_system),
    ("Four operations & mental strategies", arithmetic),
    ("Fractions, decimals, % & ratios", fractions),
    ("Geometry: angles, shapes & symmetry", geometry),
    ("Measurement: length, mass, temp & money", measurement),
    ("Patterns and sequences", patterns),
    ("Data, tallies and bar charts", data_graphs),
    ("Early algebra & balance equations", algebra),
    ("Word problems & bar models", word_problems),
    ("Coordinates and spatial grids", coordinates),
    ("Mixed primary review challenge", quiz),
]


def run_all_lessons() -> None:
    """Print demonstrations for all 11 lessons."""
    for _, fn in LESSONS:
        fn(True)


def run_self_tests() -> bool:
    """Verify core Level 4 mathematical functions."""
    checks = [
        (expanded_form(3482) == "3000 + 400 + 80 + 2", "expanded_form"),
        (is_prime(29) and not is_prime(1) and not is_prime(21), "is_prime"),
        (divisibility_checks(90) == {2: True, 3: True, 5: True, 9: True, 10: True}, "divisibility_checks"),
        (simplify_ratio(12, 18) == (2, 3), "simplify_ratio"),
        (classify_angle(45) == "acute" and classify_angle(90) == "right" and classify_angle(120) == "obtuse", "classify_angle"),
        (celsius_to_fahrenheit(25) == 77.0, "celsius_to_fahrenheit"),
        ("T" in render_grid_with_points({"Treasure": (3, 2)}), "render_grid_with_points"),
    ]
    heading("SELF-TESTS")
    passed_all = True
    for ok, label in checks:
        print(f"{'PASS' if ok else 'FAIL'}  {label}")
        passed_all = passed_all and ok
    print("\nAll checks passed." if passed_all else "Some checks failed.")
    return passed_all


def main(argv: Sequence[str] | None = None) -> int:
    """Entry point supporting CLI flags and interactive exploration."""
    parser = argparse.ArgumentParser(
        description="Primary mathematics play lab for ages 6–10 (standard library only)."
    )
    parser.add_argument("--all", action="store_true", help="run all lesson demonstrations")
    parser.add_argument("--lesson", type=int, choices=range(1, 12), help="run one lesson demo (1-11)")
    parser.add_argument("--self-test", action="store_true", help="verify mathematical helpers")
    args = parser.parse_args(argv)

    if args.self_test:
        return 0 if run_self_tests() else 1
    if args.all:
        run_all_lessons()
        return 0
    if args.lesson is not None:
        LESSONS[args.lesson - 1][1](True)
        return 0

    while True:
        heading(TITLE)
        for i, (name, _) in enumerate(LESSONS, 1):
            print(f"{i:2}. {name}")
        print("12. Run all lesson demonstrations")
        print(" 0. Exit")
        choice = read_int("Choose a lesson: ", 0)
        if choice == 0:
            print("Keep exploring mathematics!")
            break
        if choice == 12:
            run_all_lessons()
        elif 1 <= choice <= len(LESSONS):
            LESSONS[choice - 1][1](False)
        else:
            print("Choose 0 to 12.")
            continue
        try:
            input("\nPress Enter to continue...")
        except (EOFError, KeyboardInterrupt):
            print()
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (KeyboardInterrupt, BrokenPipeError):
        print("\nSession ended.", file=sys.stderr)
        raise SystemExit(130)
