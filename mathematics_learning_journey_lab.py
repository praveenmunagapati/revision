#!/usr/bin/env python3
"""THE COMPLETE MATHEMATICS LEARNING JOURNEY (BIRTH TO PhD).

A unified, standard-library-only Python laboratory amalgamating all 9 age
stages (105 lessons + 9 stage self-test suites + SVG illustration builders)
in exact chronological order:

  Stage 1 (Level 1):    Birth – 3 Years   | Sense the World
  Stage 2 (Level 2):    Ages 3 – 6        | Discover Patterns
  Stage 3 (Level 3–4):  Ages 6 – 10       | Learn the Basics
  Stage 4 (Level 5):    Ages 10 – 13      | Build Logic & Unknowns
  Stage 5 (Level 6):    Ages 13 – 16      | Secondary: Think Abstractly
  Stage 6 (Level 7):    Ages 16 – 18      | Advanced Secondary: Go Deeper
  Stage 7 (Level 8):    Ages 18 – 22      | Bachelor's Degree: Prove Ideas
  Stage 8 (Level 9):    Ages 22 – 24      | Master's Degree: Advanced Theory
  Stage 9 (Level 10):   Ages 24 – 30+     | PhD: Original Research

Usage:
    python mathematics_learning_journey_lab.py                # interactive explorer
    python mathematics_learning_journey_lab.py --all          # grand tour (all 105 lessons)
    python mathematics_learning_journey_lab.py --stage 5      # run all lessons of Stage 5
    python mathematics_learning_journey_lab.py --stage 5 --lesson 2
    python mathematics_learning_journey_lab.py --self-test    # verify all 9 stages
    python mathematics_learning_journey_lab.py --map          # complete knowledge map
"""

from __future__ import annotations

import argparse
import cmath
from collections import Counter, deque
from dataclasses import dataclass
from fractions import Fraction
import itertools
import math
import random
import statistics
import sys
from typing import Any, Callable, Iterable, Sequence, TypeVar


T = TypeVar("T")
WIDTH = 78
_NON_INTERACTIVE = False


# ===========================================================================
# SHARED VISUAL FORMATTING, SAFE INPUT & CORE HELPERS
# ===========================================================================


@dataclass(frozen=True)
class StageSpec:
    """Metadata and lesson registry for one developmental stage."""

    stage_num: int
    level_label: str
    age_band: str
    title: str
    core_question: str
    folder: str
    lessons: list[tuple[str, Callable[[bool], None]]]
    self_tests: Callable[[], list[tuple[bool, str]]]


def hero_banner(title: str, subtitle: str = "") -> None:
    """Print a bold Unicode box banner."""
    border = "=" * WIDTH
    print(f"\n+{border}+")
    print(f"| {title.center(WIDTH - 2)} |")
    if subtitle:
        print(f"| {subtitle.center(WIDTH - 2)} |")
    print(f"+{border}+")


def stage_banner(stage_num: int, level_label: str, age_band: str, title: str, core_q: str) -> None:
    """Print a stage header with chronological progress bar."""
    bar = "".join("#" if i < stage_num else "." for i in range(1, 10))
    hero_banner(
        f"STAGE {stage_num}/9 ({level_label}) — {title.upper()} [{age_band}]",
        f"Progress [{bar}]  |  Core Question: {core_q}",
    )


def section_heading(text: str) -> None:
    """Print a lesson banner."""
    line = "-" * WIDTH
    print(f"\n{line}\n  {text.upper()}\n{line}")


def prompt_number(
    prompt: str,
    default: int | float,
    parser: Callable[[str], int | float],
    minimum: float | None = None,
    maximum: float | None = None,
) -> int | float:
    """Read a numeric value cleanly, honoring non-interactive mode and bounds."""
    if _NON_INTERACTIVE:
        return default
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
    """Read an integer from stdin or return default."""
    return int(prompt_number(prompt, default, int, minimum, maximum))


def get_float(
    prompt: str,
    default: float,
    minimum: float | None = None,
    maximum: float | None = None,
) -> float:
    """Read a float from stdin or return default."""
    return float(prompt_number(prompt, default, float, minimum, maximum))


def get_text(prompt: str, default: str = "") -> str:
    """Read a string from stdin or return default in non-interactive mode."""
    if _NON_INTERACTIVE:
        return default
    try:
        raw = input(prompt).strip()
        return raw if raw else default
    except EOFError:
        return default


def pause() -> None:
    """Wait for Enter only in interactive terminal mode."""
    if _NON_INTERACTIVE:
        return
    try:
        input("\nPress Enter to continue...")
    except (EOFError, KeyboardInterrupt):
        print()


def is_prime(n: int) -> bool:
    """Return True if integer n is prime."""
    return n >= 2 and all(n % d != 0 for d in range(2, math.isqrt(n) + 1))


def sieve_primes(limit: int) -> list[int]:
    """Return all primes <= limit using the Sieve of Eratosthenes."""
    if limit < 2:
        return []
    flags = [True] * (limit + 1)
    flags[0] = flags[1] = False
    for p in range(2, math.isqrt(limit) + 1):
        if flags[p]:
            for m in range(p * p, limit + 1, p):
                flags[m] = False
    return [i for i, ok in enumerate(flags) if ok]


def render_ascii_plot(
    fn: Callable[[float], float],
    x_min: int = -4,
    x_max: int = 5,
    y_min: int = -3,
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


def render_grid_with_points(
    points: dict[str, tuple[int, int]], width: int = 6, height: int = 5
) -> str:
    """Render a first-quadrant ASCII grid showing labelled points."""
    lookup = {pos: name[0].upper() for name, pos in points.items()}
    rows = []
    for y in range(height, -1, -1):
        cells = [lookup.get((x, y), ".") for x in range(width + 1)]
        rows.append(f"y={y} | " + "  ".join(cells))
    rows.append("    +-" + "---" * (width + 1))
    rows.append("      " + "  ".join(str(x) for x in range(width + 1)) + "  (x)")
    return "\n".join(rows)


# ===========================================================================
# STAGE 1 (LEVEL 1): BIRTH – 3 YEARS — DEVELOPING MATHEMATICAL INTUITION
# ===========================================================================


def s1_compare_lengths(lengths_cm: dict[str, int]) -> tuple[str, str, int]:
    longest = max(lengths_cm, key=lambda k: lengths_cm[k])
    shortest = min(lengths_cm, key=lambda k: lengths_cm[k])
    return longest, shortest, lengths_cm[longest] - lengths_cm[shortest]


def s1_sort_by_key(items: Sequence[dict[str, str]], key: str) -> dict[str, list[str]]:
    groups: dict[str, list[str]] = {}
    for item in items:
        groups.setdefault(item[key], []).append(item["name"])
    return groups


def s1_extend_pattern(unit: Sequence[str], length: int) -> list[str]:
    return [unit[i % len(unit)] for i in range(length)]


def s1_fits_inside(object_width: float, opening_width: float) -> bool:
    return object_width <= opening_width


def s1_lesson_quantity(demo: bool = False) -> None:
    section_heading("1.1 Quantity and Counting (One, Two, Many)")
    print("REAL-LIFE PLAY: Touch one soft toy per counting word ('one, two, three').")
    toys = ["soft ball", "stacking cup", "foam block"]
    for i, toy in enumerate(toys, 1):
        print(f"  {i}: {toy}")
    print("Order irrelevance (rearranged):", list(reversed(toys)), "-> still", len(toys))
    for label, dots in [("One", "*"), ("Two", "* *"), ("Three", "* * *"), ("Many", "* * * * * *")]:
        print(f"  {label:5s} -> {dots}")


def s1_lesson_comparison(demo: bool = False) -> None:
    section_heading("1.2 Comparison: Big/Small, Tall/Short, More/Less")
    towers = {"tall blue tower": 14, "medium green tower": 9, "short yellow tower": 5}
    for name, h in towers.items():
        print(f"  {name:18s} | {'#' * h} ({h} cm)")
    longest, shortest, diff = s1_compare_lengths(towers)
    print(f"  Tallest: {longest} | Shortest: {shortest} | Diff: {diff} cm")
    print("  More vs fewer: 4 apples > 2 apples ->", 4 > 2)


def s1_lesson_shapes(demo: bool = False) -> None:
    section_heading("1.3 Shapes and Familiar Objects")
    for shape, desc in [
        ("Circle", "0 corners, curved edge (ball, clock)"),
        ("Square", "4 equal sides, 4 corners (cushion, cube face)"),
        ("Triangle", "3 sides, 3 corners (roof block, napkin)"),
        ("Rectangle", "2 long + 2 short sides (picture book, door)"),
    ]:
        print(f"  {shape:10s}: {desc}")


def s1_lesson_sorting(demo: bool = False) -> None:
    section_heading("1.4 Sorting and Classification")
    toys = [
        {"name": "red ball", "colour": "red", "kind": "ball"},
        {"name": "blue cup", "colour": "blue", "kind": "cup"},
        {"name": "red car", "colour": "red", "kind": "car"},
        {"name": "blue ball", "colour": "blue", "kind": "ball"},
    ]
    for rule in ("colour", "kind"):
        print(f"  Sort by {rule}:", s1_sort_by_key(toys, rule))


def s1_lesson_patterns(demo: bool = False) -> None:
    section_heading("1.5 Patterns in Sounds, Colours, and Movements")
    print("  AB blocks: ", " - ".join(s1_extend_pattern(["red", "blue"], 8)))
    print("  Sound beat:", " - ".join(s1_extend_pattern(["clap", "tap"], 6)))
    print("  AAB train: ", " - ".join(s1_extend_pattern(["big", "big", "small"], 9)))


def s1_lesson_space(demo: bool = False) -> None:
    section_heading("1.6 Space and Position (In, Out, Above, Below, Near, Far)")
    print(
        "  [Teddy ABOVE]   o\n"
        "                +-----+\n"
        "  [INSIDE box]  |  o  |   o  [BESIDE box]\n"
        "                +-----+"
    )


def s1_lesson_measurement(demo: bool = False) -> None:
    section_heading("1.7 Early Measurement (Length & Capacity)")
    ribbons = {"short ribbon": 10, "medium ribbon": 15, "long ribbon": 22}
    for name, cm in ribbons.items():
        print(f"  {name:14s}: {'=' * cm} ({cm} cm)")
    print("  3 small bath cups (100 mL) fill 1 large jug (300 mL).")


def s1_lesson_logic(demo: bool = False) -> None:
    section_heading("1.8 Early Logic and Physical Fit")
    for item, w in [("small peg", 3), ("giant block", 11)]:
        print(f"  {item} (w={w}) fits cup (w=5)? {s1_fits_inside(w, 5)} | toy bin (w=15)? {s1_fits_inside(w, 15)}")


def s1_lesson_cause_effect(demo: bool = False) -> None:
    section_heading("1.9 Cause and Effect")
    for push, desc in [(0, "stays still"), (2, "rolls short distance"), (6, "rolls far")]:
        print(f"  Ball push {push}: {desc}")
    print("  Adding 1 cracker to 2 crackers -> 3; eating 1 -> 2.")


def s1_lesson_age_path(demo: bool = False) -> None:
    section_heading("1.10 Approximate Developmental Guide (0–3)")
    print("  0–1 yr: peekaboo, rhythms | 1–2 yr: in/out, big/small | 2–3 yr: 1–3 counting, AB patterns.")


def s1_self_tests() -> list[tuple[bool, str]]:
    return [
        (s1_compare_lengths({"a": 2, "b": 5}) == ("b", "a", 3), "s1_compare_lengths"),
        (s1_sort_by_key([{"name": "ball", "colour": "red"}], "colour") == {"red": ["ball"]}, "s1_sort_by_key"),
        (s1_extend_pattern(["red", "blue"], 5) == ["red", "blue", "red", "blue", "red"], "s1_extend_pattern"),
        (s1_fits_inside(4, 5) and not s1_fits_inside(6, 5), "s1_fits_inside"),
    ]


# ===========================================================================
# STAGE 2 (LEVEL 2): AGES 3 – 6 YEARS — EARLY MATHEMATICAL THINKING
# ===========================================================================


def s2_compare_groups(a: Sequence[Any], b: Sequence[Any]) -> str:
    if len(a) > len(b):
        return "Group A has more."
    if len(a) < len(b):
        return "Group B has more."
    return "Both groups have the same number."


def s2_join_groups(first: Sequence[Any], second: Sequence[Any]) -> list[Any]:
    return list(first) + list(second)


def s2_take_away(group: Sequence[Any], amount: int) -> tuple[list[Any], list[Any]]:
    amount = max(0, min(amount, len(group)))
    return list(group[: len(group) - amount]), list(group[len(group) - amount :])


def s2_lesson_counting(demo: bool = False) -> None:
    section_heading("2.1 Number Sense & Counting 1–100")
    toys = ["ball", "cup", "block", "car", "teddy"]
    print("  One-to-one list:", list(enumerate(toys, 1)))
    print("  Skip-count by 10s:", list(range(10, 101, 10)))
    print("  1–30 grid:")
    for start in range(1, 31, 10):
        print("   ", " ".join(f"{n:3d}" for n in range(start, start + 10)))


def s2_lesson_comparison(demo: bool = False) -> None:
    section_heading("2.2 Comparing Quantities & Attributes")
    print(" ", s2_compare_groups(["apple"] * 4, ["apple"] * 2))
    print("  5 > 3:", 5 > 3, "| 4 == 4:", 4 == 4)


def s2_lesson_sorting(demo: bool = False) -> None:
    section_heading("2.3 Sorting & Classification")
    objs = [{"name": "red ball", "color": "red"}, {"name": "blue block", "color": "blue"}, {"name": "red car", "color": "red"}]
    print("  By color:", s1_sort_by_key(objs, "color"))


def s2_lesson_shapes(demo: bool = False) -> None:
    section_heading("2.4 2D & 3D Shapes")
    print("  2D: Circle (0 corners), Triangle (3), Square (4 equal), Rectangle (4).")
    print("  3D: Sphere (rolls), Cube (6 square faces), Cylinder (rolls & stacks), Cone (1 point).")


def s2_lesson_patterns(demo: bool = False) -> None:
    section_heading("2.5 Repeating & Growing Patterns")
    print("  AB repeating:", " ".join(s1_extend_pattern(["red", "blue"], 6)))
    print("  Growing steps:", ["*" * i for i in range(1, 6)])


def s2_lesson_add_sub(demo: bool = False) -> None:
    section_heading("2.6 Early Addition & Subtraction Within 10")
    joined = s2_join_groups(["apple"] * 3, ["apple"] * 2)
    rem, taken = s2_take_away(joined, 2)
    print(f"  3 + 2 = {len(joined)} | 5 - 2 = {len(rem)} (took away {len(taken)})")


def s2_lesson_measurement(demo: bool = False) -> None:
    section_heading("2.7 Informal Measurement (Blocks, Weight, Capacity)")
    print("  Toy car = 4 blocks long | Book = 7 blocks long -> Book is 3 blocks longer.")


def s2_lesson_position(demo: bool = False) -> None:
    section_heading("2.8 Position & Spatial Words")
    print("  Coordinate step (2 right, 1 up): above/right of origin.")


def s2_lesson_time(demo: bool = False) -> None:
    section_heading("2.9 Sequencing Events & Early Clock Time")
    routine = ["Wake up", "Eat breakfast", "Go to school", "Read a story"]
    print("  Sequence:", " -> ".join(routine))
    print("  Clock times: 3:00 (3 o'clock), 3:30 (half past 3).")


def s2_lesson_data(demo: bool = False) -> None:
    section_heading("2.10 Simple Data Collection & Tally Charts")
    votes = Counter(["apple", "banana", "apple", "grapes", "apple", "banana"])
    for fruit, n in sorted(votes.items()):
        print(f"  {fruit:8s} | {'#' * n} ({n})")


def s2_lesson_review(demo: bool = False) -> None:
    section_heading("2.11 Early Years Review & Toy Shop Preview")
    print("  Q: 2 blocks + 1 more = 3 | Triangle has 3 sides | Next in red, blue, red, blue -> red.")


def s2_self_tests() -> list[tuple[bool, str]]:
    return [
        (s2_compare_groups([1, 2], [3]) == "Group A has more.", "s2_compare_groups"),
        (len(s2_join_groups([1, 2], [3])) == 3, "s2_join_groups"),
        (s2_take_away([1, 2, 3, 4], 2) == ([1, 2], [3, 4]), "s2_take_away"),
    ]


# ===========================================================================
# STAGE 3 (LEVEL 3–4): AGES 6 – 10 YEARS — PRIMARY MATHEMATICS
# ===========================================================================


def expanded_form(n: int) -> str:
    """Return expanded base-10 notation for a whole number."""
    s = str(abs(n))
    terms = [str(int(d) * 10 ** (len(s) - i - 1)) for i, d in enumerate(s) if d != "0"]
    return " + ".join(terms) if terms else "0"


def divisibility_checks(n: int) -> dict[int, bool]:
    """Check primary divisibility rules for 2, 3, 5, 9, and 10."""
    dsum = sum(int(d) for d in str(abs(n)))
    return {2: n % 2 == 0, 3: dsum % 3 == 0, 5: n % 5 == 0, 9: dsum % 9 == 0, 10: n % 10 == 0}


def simplify_ratio(a: int, b: int) -> tuple[int, int]:
    """Simplify integer ratio a : b to lowest terms."""
    if a == 0 and b == 0:
        raise ValueError("Ratio 0:0 is undefined")
    g = math.gcd(abs(a), abs(b))
    return a // g, b // g


def classify_angle(deg: float) -> str:
    """Classify an angle in degrees."""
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
    """Convert Celsius to Fahrenheit."""
    return c * 9.0 / 5.0 + 32.0


def s3_lesson_numbers(demo: bool = False) -> None:
    section_heading("3.1 Number System, Place Value, Primes & Divisibility")
    n = 3482 if demo else get_int("Whole number [3482]: ", 3482)
    print(f"  {n:,} = {expanded_form(n)}")
    print("  Primes <= 30:", sieve_primes(30))
    print("  Divisibility of 126:", divisibility_checks(126))


def s3_lesson_arithmetic(demo: bool = False) -> None:
    section_heading("3.2 Four Operations & Area-Model Multiplication")
    a = 24 if demo else get_int("First integer [24]: ", 24)
    b = 6 if demo else get_int("Second integer [6]: ", 6)
    print(f"  {a} + {b} = {a + b} | {a} - {b} = {a - b} | {a} * {b} = {a * b}")
    if b:
        print(f"  {a} // {b} = {a // b} remainder {a % b}")
    print("  Area model 24 x 16 = (20+4)(10+6) = 200 + 120 + 40 + 24 = 384")


def s3_lesson_fractions(demo: bool = False) -> None:
    section_heading("3.3 Fractions, Decimals, Percentages & Ratios")
    f = Fraction(3, 4)
    print(f"  {f} = {float(f)} = {float(f) * 100:.1f}% | Bar: [###-]")
    print("  1/4 + 2/4 =", Fraction(1, 4) + Fraction(2, 4))
    print("  Ratio 12 : 18 simplifies to", simplify_ratio(12, 18))


def s3_lesson_geometry(demo: bool = False) -> None:
    section_heading("3.4 Points, Rays, Angles, Shapes & Symmetry")
    print("  Angles: 45 ->", classify_angle(45), "| 90 ->", classify_angle(90), "| 130 ->", classify_angle(130))
    print("  Symmetry lines: Square=4, Rectangle=2, Equilateral triangle=3.")
    print("  8 x 3 rectangle -> Perimeter = 22, Area = 24.")


def s3_lesson_measurement(demo: bool = False) -> None:
    section_heading("3.5 Length, Mass, Volume, Time, Temperature & Money")
    print(f"  250 cm = {250/100} m | 1500 g = {1500/1000} kg | 135 min = 2h 15m")
    print(f"  25 C = {celsius_to_fahrenheit(25):.1f} F | $5.00 - $3.45 = $1.55 change")


def s3_lesson_patterns(demo: bool = False) -> None:
    section_heading("3.6 Arithmetic & Multiplying Patterns")
    print("  +3 rule:", [2 + 3 * i for i in range(7)])
    print("  x2 rule:", [2 * (2 ** i) for i in range(6)])


def s3_lesson_data(demo: bool = False) -> None:
    section_heading("3.7 Tally Tables, Bar Graphs & Averages")
    votes = {"Apple": 4, "Banana": 6, "Mango": 3, "Orange": 5}
    for k, v in votes.items():
        print(f"  {k:8s} | {'#' * v} ({v})")
    print(f"  Total = {sum(votes.values())}, Average = {sum(votes.values())/len(votes):.1f}")


def s3_lesson_algebra(demo: bool = False) -> None:
    section_heading("3.8 Early Algebra & Balanced Equations")
    print("  x + 9 = 17  ->  x = 17 - 9 = 8  (Check: 8 + 9 = 17)")


def s3_lesson_word_problems(demo: bool = False) -> None:
    section_heading("3.9 Word-Problem Strategy (Understand -> Plan -> Solve -> Check)")
    print("  5 boxes x 6 pencils = 30 | 24 sweets / 6 kids = 4 | Bus 32 - 9 + 4 = 27")


def s3_lesson_coordinates(demo: bool = False) -> None:
    section_heading("3.10 Coordinates & Spatial Grids")
    print(render_grid_with_points({"Star": (2, 3), "Circle": (4, 1), "Treasure": (3, 2)}))


def s3_lesson_quiz(demo: bool = False) -> None:
    section_heading("3.11 Primary Review Quiz")
    print("  8x7=56 | Half of 34=17 | Pentagon sides=5 | 1000 m=1 km | x+5=12 -> x=7")


def s3_self_tests() -> list[tuple[bool, str]]:
    return [
        (expanded_form(3482) == "3000 + 400 + 80 + 2", "expanded_form"),
        (divisibility_checks(90) == {2: True, 3: True, 5: True, 9: True, 10: True}, "divisibility_checks"),
        (simplify_ratio(12, 18) == (2, 3), "simplify_ratio"),
        (classify_angle(90) == "right", "classify_angle"),
        (celsius_to_fahrenheit(25) == 77.0, "celsius_to_fahrenheit"),
    ]


# ===========================================================================
# STAGE 4 (LEVEL 5): AGES 10 – 13 YEARS — BUILDING MATHEMATICAL FOUNDATIONS
# ===========================================================================


def solve_linear_equation(a: float, b: float, c: float) -> float | None:
    """Solve a*x + b = c for nonzero a."""
    return None if a == 0 else (c - b) / a


def equilateral_construction_apex(base_len: float) -> tuple[float, float]:
    """Return apex coordinates (x, y) from intersecting circles of radius base_len."""
    if base_len <= 0:
        raise ValueError("base_len must be positive")
    return (0.5 * base_len, math.sqrt(base_len ** 2 - (0.5 * base_len) ** 2))


def s4_lesson_numbers(demo: bool = False) -> None:
    section_heading("4.1 Number Systems & Integers")
    vals = [Fraction(-3, 2), Fraction(-1), Fraction(0), Fraction(3, 4), Fraction(5, 2)]
    print("  Ordered rationals:", [str(v) for v in sorted(vals)])
    n = -7 if demo else get_int("Integer [-7]: ", -7)
    print(f"  |{n}| = {abs(n)}, opposite = {-n}")


def s4_lesson_arithmetic(demo: bool = False) -> None:
    section_heading("4.2 Arithmetic & Order of Operations")
    print("  6 + 3 * (8 - 5)^2 =", 6 + 3 * (8 - 5) ** 2)
    print("  Estimation: 198 * 51 ~ 200 * 50 =", 200 * 50, "| exact =", 198 * 51)


def s4_lesson_fractions(demo: bool = False) -> None:
    section_heading("4.3 Fractions, Decimals & Percentage Change")
    v = Fraction(3, 8)
    print(f"  {v} = {float(v)} = {float(v)*100:.1f}%")
    print("  Price 60 -> +20% (72) -> -20% (57.60): sequential % changes multiply!")


def s4_lesson_ratio(demo: bool = False) -> None:
    section_heading("4.4 Ratio, Rate & Unit Speed")
    print("  2:3 scaled x4 -> 8:12 | Speed = 180 km / 3 h = 60.0 km/h")


def s4_lesson_powers(demo: bool = False) -> None:
    section_heading("4.5 Powers, Roots & Scientific Notation")
    print(f"  3^4 = {3**4} | sqrt(144) = {math.sqrt(144):g} | 4,500,000 = {4_500_000:.2e}")


def s4_lesson_algebra(demo: bool = False) -> None:
    section_heading("4.6 Transition to Algebra: ax + b = c")
    a, b, c = (3, 5, 20) if demo else (get_int("a [3]: ", 3), get_int("b [5]: ", 5), get_int("c [20]: ", 20))
    sol = solve_linear_equation(a, b, c)
    print(f"  {a}x + {b} = {c}  ->  x = {sol}")


def s4_lesson_sequences(demo: bool = False) -> None:
    section_heading("4.7 Sequences & Linear Functions")
    print("  AP (4, +3):", [4 + 3 * i for i in range(8)])
    print("  Powers (n, n^2, n^3):", [(i, i * i, i ** 3) for i in range(1, 5)])


def s4_lesson_geometry(demo: bool = False) -> None:
    section_heading("4.8 Polygons, Congruence, Similarity & Constructions")
    print("  Hexagon interior sum = (6 - 2) * 180 = 720 deg (120 deg regular).")
    print("  Similar triangles (3,4,5) and (6,8,10): constant scale factor 2.0.")
    cx, cy = equilateral_construction_apex(4.0)
    print(f"  Compass construction on AB [(0,0)-(4,0)]: apex C = ({cx:g}, {cy:.4f}), bisector x = 2.")


def s4_lesson_measurement(demo: bool = False) -> None:
    section_heading("4.9 Perimeter, Area, Surface Area & Volume")
    l, w, h = 5, 3, 2
    print(f"  Cuboid {l}x{w}x{h}: V = {l*w*h}, SA = {2*(l*w + l*h + w*h)}")
    print(f"  Circle r=4: C = {2*math.pi*4:.3f}, A = {math.pi*16:.3f}")


def s4_lesson_coordinates(demo: bool = False) -> None:
    section_heading("4.10 Cartesian Coordinates & Transformations")
    a = (1.0, 2.0)
    print(f"  A={a}, B=(4, 6) -> dist = {math.hypot(3, 4):g}")
    print(f"  Reflect x-axis: {(a[0], -a[1])} | Rotate 90 CCW: {(-a[1], a[0])}")


def s4_lesson_statistics(demo: bool = False) -> None:
    section_heading("4.11 Statistics: Mean, Median, Mode & Range")
    data = [4, 5, 5, 7, 9]
    print(f"  Data {data}: mean={statistics.mean(data)}, median={statistics.median(data)}, mode={statistics.multimode(data)}, range={max(data)-min(data)}")


def s4_lesson_probability(demo: bool = False) -> None:
    section_heading("4.12 Probability & Die Simulation")
    rng = random.Random(42)
    trials = 10_000
    sixes = sum(1 for _ in range(trials) if rng.randint(1, 6) == 6)
    print(f"  {trials} die rolls -> experimental P(6) = {sixes/trials:.4f} vs theory {1/6:.4f}")


def s4_lesson_triangles(demo: bool = False) -> None:
    section_heading("4.13 Pythagoras & Introductory Trigonometry")
    print(f"  3-4-5 triangle: hypot(3, 4) = {math.hypot(3, 4):g} | sin(30 deg) = {math.sin(math.pi/6):.4f}")


def s4_lesson_logic(demo: bool = False) -> None:
    section_heading("4.14 Logic, Truth Tables & Simple Proofs")
    print("  123 digit sum = 6 (divisible by 3: True)")
    print("  Direct proof: (2m+1) + (2n+1) = 2(m+n+1) is always even.")


def s4_lesson_challenge(demo: bool = False) -> None:
    section_heading("4.15 Middle School Mixed Challenge")
    print("  4x+3=19 -> 4 | 25% of 80 -> 20 | Triangle (40,65,?) -> 75 | 7,11,15,19,? -> 23")


def s4_self_tests() -> list[tuple[bool, str]]:
    apex = equilateral_construction_apex(4.0)
    return [
        (is_prime(29) and not is_prime(49), "is_prime"),
        (solve_linear_equation(3, 5, 20) == 5.0, "solve_linear_equation"),
        (abs(apex[0] - 2.0) < 1e-9 and abs(apex[1] - math.sqrt(12.0)) < 1e-9, "equilateral_construction_apex"),
    ]


# ===========================================================================
# STAGE 5 (LEVEL 6): AGES 13 – 16 YEARS — SECONDARY MATHEMATICS
# ===========================================================================


def solve_linear_system(
    a1: float, b1: float, c1: float, a2: float, b2: float, c2: float
) -> tuple[str, tuple[Fraction, Fraction] | None]:
    """Solve 2x2 simultaneous linear equations using exact Fractions."""
    fa1, fb1, fc1 = Fraction(a1).limit_denominator(), Fraction(b1).limit_denominator(), Fraction(c1).limit_denominator()
    fa2, fb2, fc2 = Fraction(a2).limit_denominator(), Fraction(b2).limit_denominator(), Fraction(c2).limit_denominator()
    det = fa1 * fb2 - fa2 * fb1
    if det == 0:
        return ("infinitely_many", None) if fa1 * fc2 == fa2 * fc1 and fb1 * fc2 == fb2 * fc1 else ("none", None)
    return ("unique", ((fc1 * fb2 - fc2 * fb1) / det, (fa1 * fc2 - fa2 * fc1) / det))


def solve_quadratic(a: float, b: float, c: float) -> dict[str, object]:
    """Solve a*x^2 + b*x + c = 0, returning discriminant, vertex, and roots."""
    if a == 0:
        return {"kind": "degenerate" if b == 0 else "linear", "roots": () if b == 0 else (-c / b,)}
    disc = b * b - 4 * a * c
    h = -b / (2 * a)
    k = a * h * h + b * h + c
    if disc > 0:
        rd = math.sqrt(disc)
        return {"kind": "two_real", "discriminant": disc, "vertex": (h, k), "roots": tuple(sorted(((-b - rd) / (2 * a), (-b + rd) / (2 * a))))}
    if disc == 0:
        return {"kind": "repeated_real", "discriminant": 0.0, "vertex": (h, k), "roots": (h,)}
    im = math.sqrt(-disc) / (2 * abs(a))
    return {"kind": "complex", "discriminant": disc, "vertex": (h, k), "roots": (complex(h, -im), complex(h, im))}


def evaluate_polynomial(coeffs: Sequence[float], x: float) -> float:
    """Evaluate polynomial via Horner's method (highest power first)."""
    res = 0.0
    for c in coeffs:
        res = res * x + c
    return res


def factor_monic_quadratic(b: int, c: int) -> tuple[int, int] | None:
    """Find integer (p, q) with x^2 + bx + c = (x + p)(x + q)."""
    if c == 0:
        return tuple(sorted((0, b)))
    for d in range(1, math.isqrt(abs(c)) + 1):
        if c % d == 0:
            for sign in (1, -1):
                p = sign * d
                q = c // p
                if p + q == b:
                    return tuple(sorted((p, q)))
    return None


def solve_linear_inequality(a: float, b: float, c: float, op: str = "<") -> str:
    """Solve a*x + b <op> c."""
    flip = {"<": ">", "<=": ">=", ">": "<", ">=": "<="}
    rhs = c - b
    if a == 0:
        return "All real numbers" if {"<": b < c, "<=": b <= c, ">": b > c, ">=": b >= c}[op] else "No solution"
    return f"x {op if a > 0 else flip[op]} {rhs / a:.4g}"


def arithmetic_progression(first: float, diff: float, n: int) -> tuple[list[float], float]:
    terms = [first + i * diff for i in range(n)]
    return terms, n * (2 * first + (n - 1) * diff) / 2


def geometric_progression(first: float, ratio: float, n: int) -> tuple[list[float], float]:
    terms = [first * (ratio ** i) for i in range(n)]
    total = first * n if ratio == 1 else first * (1 - ratio ** n) / (1 - ratio)
    return terms, total


def classify_triangle_by_sides(a: float, b: float, c: float) -> str:
    s = sorted((a, b, c))
    if s[0] <= 0 or s[0] + s[1] <= s[2]:
        return "invalid"
    sq_sum, sq_long = s[0] ** 2 + s[1] ** 2, s[2] ** 2
    if math.isclose(sq_sum, sq_long, rel_tol=1e-9):
        return "right-angled"
    return "acute-angled" if sq_sum > sq_long else "obtuse-angled"


def line_from_points(p1: tuple[float, float], p2: tuple[float, float]) -> dict[str, object]:
    x1, y1 = p1
    x2, y2 = p2
    dx, dy = x2 - x1, y2 - y1
    dist = math.hypot(dx, dy)
    mid = ((x1 + x2) / 2, (y1 + y2) / 2)
    if dx == 0:
        return {"distance": dist, "midpoint": mid, "slope": None, "equation": f"x = {x1:g}"}
    slope = dy / dx
    intercept = y1 - slope * x1
    eq = f"y = {slope:.4g}x" if math.isclose(intercept, 0.0, abs_tol=1e-12) else f"y = {slope:.4g}x {'+' if intercept > 0 else '-'} {abs(intercept):.4g}"
    return {"distance": dist, "midpoint": mid, "slope": slope, "intercept": intercept, "equation": eq}


def cosine_rule_side(a: float, b: float, angle_c_deg: float) -> float:
    c_sq = a * a + b * b - 2 * a * b * math.cos(math.radians(angle_c_deg))
    return math.sqrt(max(0.0, c_sq))


def quartiles_and_iqr(values: Sequence[float]) -> dict[str, float]:
    ordered = sorted(values)
    qs = statistics.quantiles(ordered, n=4, method="inclusive")
    return {"min": ordered[0], "q1": qs[0], "median": qs[1], "q3": qs[2], "max": ordered[-1], "iqr": qs[2] - qs[0], "mean": statistics.mean(ordered), "pstdev": statistics.pstdev(ordered)}


def verify_odd_sum_induction(max_n: int) -> bool:
    return all(sum(2 * k - 1 for k in range(1, n + 1)) == n * n for n in range(1, max_n + 1))


def euclid_prime_factor_step(primes: Sequence[int]) -> tuple[int, list[int]]:
    prod = 1
    for p in primes:
        prod *= p
    cand = prod + 1
    rem, factors, d = cand, [], 2
    while d * d <= rem:
        while rem % d == 0:
            factors.append(d)
            rem //= d
        d += 1
    if rem > 1:
        factors.append(rem)
    return cand, factors


def s5_lesson_systems(demo: bool = False) -> None:
    section_heading("5.1 Linear & Simultaneous Equations")
    print("  2x + y = 7 and x - y = 2 ->", solve_linear_system(2, 1, 7, 1, -1, 2))


def s5_lesson_quadratics(demo: bool = False) -> None:
    section_heading("5.2 Quadratic Equations, Discriminant & Vertex")
    a, b, c = (1.0, -5.0, 6.0) if demo else (get_float("a [1]: ", 1.0), get_float("b [-5]: ", -5.0), get_float("c [6]: ", 6.0))
    print(f"  {a:g}x^2 + ({b:g})x + ({c:g}) = 0 ->", solve_quadratic(a, b, c))


def s5_lesson_polynomials(demo: bool = False) -> None:
    section_heading("5.3 Polynomials, Factorisation & Identities")
    print("  53^2 - 47^2 = (53-47)(53+47) =", (53 - 47) * (53 + 47))
    print("  x^2 - 5x + 6 factors ->", factor_monic_quadratic(-5, 6))
    print("  Horner P(2) for x^3 - 4x^2 + x + 6 =", evaluate_polynomial([1, -4, 1, 6], 2))


def s5_lesson_inequalities_series(demo: bool = False) -> None:
    section_heading("5.4 Inequalities, AP & GP Series")
    print("  -2x + 3 < 11 ->", solve_linear_inequality(-2, 3, 11, "<"))
    print("  AP (3, +4, n=6):", arithmetic_progression(3, 4, 6))
    print("  GP (2, x3, n=6):", geometric_progression(2, 3, 6))


def s5_lesson_theorems(demo: bool = False) -> None:
    section_heading("5.5 Euclidean & Circle Theorems")
    print("  (5, 12, 13) ->", classify_triangle_by_sides(5, 12, 13))
    print("  Thales' Theorem: angle in semicircle = 90 deg; central = 2 * inscribed.")


def s5_lesson_coord_geom(demo: bool = False) -> None:
    section_heading("5.6 Coordinate Geometry")
    info = line_from_points((1.0, 2.0), (5.0, 10.0))
    print("  Line (1,2)-(5,10):", info, "| perp slope =", -1 / float(info["slope"]))


def s5_lesson_trig(demo: bool = False) -> None:
    section_heading("5.7 Trigonometry, Identities & Heights")
    rad = math.radians(35.0)
    print(f"  sin^2(35)+cos^2(35) = {math.sin(rad)**2 + math.cos(rad)**2:.12f}")
    print(f"  Cosine rule (7, 10, 60 deg): c = {cosine_rule_side(7, 10, 60):.4f}")


def s5_lesson_functions(demo: bool = False) -> None:
    section_heading("5.8 Functions & Graph Transformations")
    print(render_ascii_plot(lambda x: (x - 1) ** 2 - 2, x_min=-3, x_max=5, y_min=-3, y_max=7))


def s5_lesson_stats(demo: bool = False) -> None:
    section_heading("5.9 Quartiles, IQR & Standard Deviation")
    print(" ", {k: round(v, 3) for k, v in quartiles_and_iqr([12, 15, 17, 18, 19, 21, 22, 24, 27, 31]).items()})


def s5_lesson_counting(demo: bool = False) -> None:
    section_heading("5.10 Probability Rules & Counting Principles")
    print(f"  P(10,3) = {math.perm(10, 3)}, C(10,3) = {math.comb(10, 3)}")


def s5_lesson_proof(demo: bool = False) -> None:
    section_heading("5.11 Direct Proof, Contradiction & Induction")
    cand, facs = euclid_prime_factor_step([2, 3, 5, 7])
    print(f"  Euclid step: prod([2,3,5,7])+1 = {cand}, prime factors = {facs}")
    print("  Odd-sum induction verified 1..25:", verify_odd_sum_induction(25))


def s5_lesson_challenge(demo: bool = False) -> None:
    section_heading("5.12 Secondary Challenge")
    print("  D(x^2-6x+9)=0 | perp to y=2x+5 -> -1/2 | sin^2+cos^2=1 | C(5,2)=10 | -3x>=12 -> x<=-4")


def s5_self_tests() -> list[tuple[bool, str]]:
    return [
        (solve_linear_system(2, 1, 7, 1, -1, 2) == ("unique", (Fraction(3), Fraction(1))), "solve_linear_system"),
        (solve_quadratic(1, -5, 6)["roots"] == (2.0, 3.0), "solve_quadratic"),
        (factor_monic_quadratic(-5, 6) == (-3, -2), "factor_monic_quadratic"),
        (solve_linear_inequality(-2, 3, 11, "<") == "x > -4", "solve_linear_inequality"),
        (classify_triangle_by_sides(5, 12, 13) == "right-angled", "classify_triangle_by_sides"),
        (math.isclose(cosine_rule_side(7, 10, 60), math.sqrt(79)), "cosine_rule_side"),
        (verify_odd_sum_induction(30), "verify_odd_sum_induction"),
        (euclid_prime_factor_step([2, 3, 5])[0] == 31, "euclid_prime_factor_step"),
    ]


# ===========================================================================
# STAGE 6 (LEVEL 7): AGES 16 – 18 YEARS — ADVANCED SECONDARY MATHEMATICS
# ===========================================================================


def relation_properties(domain: Sequence[object], pairs: set[tuple[object, object]]) -> dict[str, bool]:
    refl = all((a, a) in pairs for a in domain)
    symm = all((b, a) in pairs for (a, b) in pairs)
    trans = all((a, d) in pairs for (a, b) in pairs for (c, d) in pairs if b == c)
    return {"reflexive": refl, "symmetric": symm, "transitive": trans, "equivalence": refl and symm and trans}


def compose(f: Callable[[float], float], g: Callable[[float], float]) -> Callable[[float], float]:
    return lambda x: f(g(x))


def special_function_values(x: float) -> dict[str, float]:
    return {"abs": abs(x), "signum": 1.0 if x > 0 else (-1.0 if x < 0 else 0.0), "floor": float(math.floor(x)), "ceil": float(math.ceil(x)), "sigmoid": 1.0 / (1.0 + math.exp(-x))}


def numerical_derivative(f: Callable[[float], float], x: float, h: float = 1e-6) -> float:
    return (f(x + h) - f(x - h)) / (2.0 * h)


def numerical_integral(f: Callable[[float], float], a: float, b: float, subintervals: int = 1000) -> float:
    n = subintervals if subintervals % 2 == 0 else subintervals + 1
    h = (b - a) / n
    total = f(a) + f(b) + sum((4 if i % 2 == 1 else 2) * f(a + i * h) for i in range(1, n))
    return total * (h / 3.0)


def de_moivre(r: float, theta_deg: float, power: int) -> tuple[complex, complex]:
    th = math.radians(theta_deg)
    return cmath.rect(r ** power, power * th), cmath.rect(r, th) ** power


def mat_mul(a: Sequence[Sequence[float]], b: Sequence[Sequence[float]]) -> list[list[float]]:
    return [[sum(row[k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for row in a]


def det2(m: Sequence[Sequence[float]]) -> float:
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


def det3(m: Sequence[Sequence[float]]) -> float:
    return (
        m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
        - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
        + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
    )


def inv2(m: Sequence[Sequence[float]]) -> list[list[float]] | None:
    d = det2(m)
    return None if math.isclose(d, 0.0, abs_tol=1e-12) else [[m[1][1] / d, -m[0][1] / d], [-m[1][0] / d, m[0][0] / d]]


def conic_properties(kind: str, a: float, b: float) -> dict[str, object]:
    if kind.lower() == "ellipse":
        major, minor = max(a, b), min(a, b)
        c = math.sqrt(major * major - minor * minor)
        return {"kind": "ellipse", "eccentricity": c / major, "focal_distance": c, "area": math.pi * a * b}
    c = math.hypot(a, b)
    return {"kind": "hyperbola", "eccentricity": c / a, "focal_distance": c, "asymptote_slopes": (b / a, -b / a)}


def vec_dot(u: Sequence[float], v: Sequence[float]) -> float:
    return sum(ui * vi for ui, vi in zip(u, v))


def vec_norm(u: Sequence[float]) -> float:
    return math.sqrt(vec_dot(u, u))


def vec_angle_deg(u: Sequence[float], v: Sequence[float]) -> float:
    cos_t = max(-1.0, min(1.0, vec_dot(u, v) / (vec_norm(u) * vec_norm(v))))
    return math.degrees(math.acos(cos_t))


def vec_cross(u: tuple[float, float, float], v: tuple[float, float, float]) -> tuple[float, float, float]:
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])


def binomial_expansion(a: float, b: float, n: int) -> tuple[list[int], float]:
    coeffs = [math.comb(n, k) for k in range(n + 1)]
    return coeffs, sum(coeffs[k] * (a ** (n - k)) * (b ** k) for k in range(n + 1))


def bayes_posterior(prior_a: float, p_b_given_a: float, p_b_given_not_a: float) -> float:
    ev = prior_a * p_b_given_a + (1.0 - prior_a) * p_b_given_not_a
    return (prior_a * p_b_given_a) / ev


def binomial_pmf(n: int, k: int, p: float) -> float:
    return math.comb(n, k) * (p ** k) * ((1.0 - p) ** (n - k))


def infinite_geometric_sum(first: float, ratio: float) -> float | None:
    return None if abs(ratio) >= 1.0 else first / (1.0 - ratio)


def s6_lesson_sets(demo: bool = False) -> None:
    section_heading("6.1 Sets, Subsets & Equivalence Relations")
    dom = list(range(6))
    cong3 = {(x, y) for x in dom for y in dom if (x - y) % 3 == 0}
    print("  x == y (mod 3) on {0..5}:", relation_properties(dom, cong3))


def s6_lesson_functions(demo: bool = False) -> None:
    section_heading("6.2 Inverse, Composite & Special Functions")
    f = lambda x: 2 * x + 3
    g = lambda x: x ** 2
    print(f"  f(g(4)) = {compose(f, g)(4)} != g(f(4)) = {compose(g, f)(4)}")
    print("  Special functions(-2.3):", {k: round(v, 3) for k, v in special_function_values(-2.3).items()})


def s6_lesson_diff(demo: bool = False) -> None:
    section_heading("6.3 Limits & Numerical Differentiation")
    x0 = 3.0 if demo else get_float("Evaluate d/dx(x^2) at x [3]: ", 3.0)
    print(f"  lim sin(0.0001)/0.0001 = {math.sin(1e-4)/1e-4:.10f}")
    print(f"  numerical d/dx(x^2) at {x0:g} = {numerical_derivative(lambda x: x*x, x0):.6f} (exact {2*x0:g})")


def s6_lesson_integ(demo: bool = False) -> None:
    section_heading("6.4 Integration & Free-Fall Motion")
    print(f"  int_1^4 (2x) dx = {numerical_integral(lambda x: 2*x, 1, 4, 100):.8f} (exact 15)")
    print(f"  Free-fall distance v=9.8t (0..3s) = {numerical_integral(lambda t: 9.8*t, 0, 3, 100):.3f} m")


def s6_lesson_complex(demo: bool = False) -> None:
    section_heading("6.5 Complex Numbers & De Moivre's Theorem")
    dm, direct = de_moivre(2.0, 30.0, 4)
    print(f"  (2 cis 30 deg)^4 = {dm:.4f} | Euler |e^(i*pi)+1| = {abs(cmath.exp(1j*math.pi)+1):.2e}")


def s6_lesson_matrices(demo: bool = False) -> None:
    section_heading("6.6 Matrices, Determinants & Linear Systems")
    a_mat = [[3.0, 1.0], [1.0, 2.0]]
    inv = inv2(a_mat)
    print(f"  det(A) = {det2(a_mat):g} | x = {[round(r[0], 3) for r in mat_mul(inv, [[9.0], [8.0]])]}")


def s6_lesson_trig(demo: bool = False) -> None:
    section_heading("6.7 Compound Trig Identities & Equations")
    a, b = math.radians(35), math.radians(25)
    print(f"  sin(35+25) = {math.sin(a+b):.8f} | sinAcosB+cosAsinB = {math.sin(a)*math.cos(b)+math.cos(a)*math.sin(b):.8f}")


def s6_lesson_conics(demo: bool = False) -> None:
    section_heading("6.8 Circles & Conic Sections")
    print("  Ellipse (5,3):", {k: round(v, 4) if isinstance(v, float) else v for k, v in conic_properties("ellipse", 5, 3).items()})
    print("  Hyperbola (5,3):", {k: round(v, 4) if isinstance(v, float) else v for k, v in conic_properties("hyperbola", 5, 3).items()})


def s6_lesson_vectors(demo: bool = False) -> None:
    section_heading("6.9 2D & 3D Vectors")
    u, v = (2.0, 3.0, 1.0), (4.0, -1.0, 2.0)
    c = vec_cross(u, v)
    print(f"  u.v = {vec_dot(u, v)} | angle = {vec_angle_deg(u, v):.2f} deg | u x v = {c} (area = {vec_norm(c):.3f})")


def s6_lesson_binomial(demo: bool = False) -> None:
    section_heading("6.10 Combinatorics & Binomial Theorem")
    print("  (2 + 3)^5 coeffs & sum:", binomial_expansion(2, 3, 5))


def s6_lesson_bayes(demo: bool = False) -> None:
    section_heading("6.11 Bayes' Theorem & Binomial Distribution")
    print(f"  P(Condition | +Test) = {bayes_posterior(0.01, 0.99, 0.05)*100:.2f}% | P(B(10,0.3)=3) = {binomial_pmf(10, 3, 0.3):.4f}")


def s6_lesson_series(demo: bool = False) -> None:
    section_heading("6.12 Infinite Series & Advanced Secondary Challenge")
    print("  1 + 1/2 + 1/4 + ... =", infinite_geometric_sum(1.0, 0.5))


def s6_self_tests() -> list[tuple[bool, str]]:
    dm, direct = de_moivre(2.0, 30.0, 4)
    inv = inv2([[3.0, 1.0], [1.0, 2.0]])
    return [
        (relation_properties([0, 1], {(0, 0), (1, 1)})["equivalence"], "relation_properties"),
        (special_function_values(-2.3)["floor"] == -3.0, "special_function_values"),
        (math.isclose(numerical_derivative(lambda x: x ** 3, 2.0), 12.0, rel_tol=1e-6), "numerical_derivative"),
        (math.isclose(numerical_integral(lambda x: 2 * x, 1.0, 4.0, 100), 15.0, rel_tol=1e-9), "numerical_integral"),
        (cmath.isclose(dm, direct, rel_tol=1e-9), "de_moivre"),
        (inv is not None and math.isclose(mat_mul([[3.0, 1.0], [1.0, 2.0]], inv)[0][0], 1.0), "inv2_and_mat_mul"),
        (vec_cross((1, 0, 0), (0, 1, 0)) == (0, 0, 1), "vec_cross"),
        (binomial_expansion(2, 3, 4) == ([1, 4, 6, 4, 1], 625.0), "binomial_expansion"),
        (infinite_geometric_sum(1.0, 0.5) == 2.0, "infinite_geometric_sum"),
    ]


# ===========================================================================
# STAGE 7 (LEVEL 8): AGES 18 – 22 YEARS — BACHELOR'S DEGREE IN MATHEMATICS
# ===========================================================================


def is_tautology(expr: Callable[..., bool], n_vars: int) -> bool:
    return all(expr(*vals) for vals in itertools.product((False, True), repeat=n_vars))


def classify_mapping(domain: Sequence[object], codomain: Sequence[object], mapping: dict[object, object]) -> dict[str, bool]:
    images = [mapping[x] for x in domain]
    inj = len(set(images)) == len(domain)
    surj = set(images) == set(codomain)
    return {"injective": inj, "surjective": surj, "bijective": inj and surj}


def epsilon_n_tail_index(seq_fn: Callable[[int], float], limit: float, epsilon: float, max_n: int = 2000) -> int | None:
    ok = [abs(seq_fn(n) - limit) < epsilon for n in range(1, max_n + 1)]
    if not ok or not ok[-1]:
        return None
    i = len(ok)
    while i > 0 and ok[i - 1]:
        i -= 1
    return i + 1


def riemann_darboux_sums(f: Callable[[float], float], a: float, b: float, n: int, grid: int = 20) -> tuple[float, float]:
    w = (b - a) / n
    lo = hi = 0.0
    for i in range(n):
        left = a + i * w
        vals = [f(left + (k / grid) * w) for k in range(grid + 1)]
        lo += min(vals) * w
        hi += max(vals) * w
    return lo, hi


def is_finite_group(elements: Sequence[T], op: Callable[[T, T], T]) -> tuple[bool, T | None]:
    eset = set(elements)
    if any(op(a, b) not in eset for a in elements for b in elements):
        return False, None
    if any(op(op(a, b), c) != op(a, op(b, c)) for a in elements for b in elements for c in elements):
        return False, None
    ident = next((e for e in elements if all(op(e, a) == a and op(a, e) == a for a in elements)), None)
    if ident is None or not all(any(op(a, b) == ident for b in elements) for a in elements):
        return False, None
    return True, ident


def element_order(g: T, identity: T, op: Callable[[T, T], T], max_steps: int = 1000) -> int:
    cur = g
    for k in range(1, max_steps + 1):
        if cur == identity:
            return k
        cur = op(cur, g)
    raise ValueError("Order exceeded max_steps")


def zn_inverse(a: int, n: int) -> int | None:
    t, nt, r, nr = 0, 1, n, a % n
    while nr != 0:
        q = r // nr
        t, nt, r, nr = nt, t - q * nt, nr, r - q * nr
    return None if r != 1 else t % n


def ring_zero_divisors(n: int) -> list[tuple[int, int]]:
    return [(a, b) for a in range(1, n) for b in range(a, n) if (a * b) % n == 0]


def rref(matrix: Sequence[Sequence[float]], tol: float = 1e-10) -> tuple[list[list[float]], list[int]]:
    m = [[float(v) for v in row] for row in matrix]
    rows, cols = len(m), len(m[0])
    pivots, r = [], 0
    for c in range(cols):
        if r >= rows:
            break
        pr = max(range(r, rows), key=lambda idx: abs(m[idx][c]))
        if abs(m[pr][c]) <= tol:
            continue
        m[r], m[pr] = m[pr], m[r]
        sc = m[r][c]
        m[r] = [v / sc for v in m[r]]
        for i in range(rows):
            if i != r and abs(m[i][c]) > tol:
                fac = m[i][c]
                m[i] = [m[i][j] - fac * m[r][j] for j in range(cols)]
        pivots.append(c)
        r += 1
    return [[0.0 if abs(v) <= tol else v for v in row] for row in m], pivots


def gram_schmidt(vectors: Sequence[Sequence[float]], tol: float = 1e-10) -> list[list[float]]:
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
    tr = m[0][0] + m[1][1]
    det = det2(m)
    disc = tr * tr - 4.0 * det
    if disc >= 0:
        s = math.sqrt(disc)
        return ((tr - s) / 2.0, (tr + s) / 2.0)
    s = math.sqrt(-disc)
    return (complex(tr / 2.0, -s / 2.0), complex(tr / 2.0, s / 2.0))


def bfs_distances(adj: dict[T, Sequence[T]], start: T) -> dict[T, int]:
    dist = {start: 0}
    q: deque[T] = deque([start])
    while q:
        u = q.popleft()
        for v in adj.get(u, ()):
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist


def is_bipartite(adj: dict[T, Sequence[T]]) -> bool:
    color: dict[T, int] = {}
    for start in adj:
        if start in color:
            continue
        color[start] = 0
        q: deque[T] = deque([start])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if v not in color:
                    color[v] = 1 - color[u]
                    q.append(v)
                elif color[v] == color[u]:
                    return False
    return True


def kruskal_mst(n_vertices: int, weighted_edges: Sequence[tuple[float, int, int]]) -> tuple[float, list[tuple[float, int, int]]]:
    parent = list(range(n_vertices))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    total, mst = 0.0, []
    for w, u, v in sorted(weighted_edges):
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[rv] = ru
            mst.append((w, u, v))
            total += w
    return total, mst


def rk4_step(deriv: Callable[[float, Sequence[float]], Sequence[float]], t: float, y: Sequence[float], h: float) -> list[float]:
    k1 = deriv(t, y)
    k2 = deriv(t + 0.5 * h, [yi + 0.5 * h * ki for yi, ki in zip(y, k1)])
    k3 = deriv(t + 0.5 * h, [yi + 0.5 * h * ki for yi, ki in zip(y, k2)])
    k4 = deriv(t + h, [yi + h * ki for yi, ki in zip(y, k3)])
    return [yi + (h / 6.0) * (a + 2.0 * b + 2.0 * c + d) for yi, a, b, c, d in zip(y, k1, k2, k3, k4)]


def simulate_ode(deriv: Callable[[float, Sequence[float]], Sequence[float]], t0: float, y0: Sequence[float], h: float, steps: int) -> list[tuple[float, list[float]]]:
    t, y = t0, [float(v) for v in y0]
    hist = [(t, list(y))]
    for _ in range(steps):
        y = rk4_step(deriv, t, y, h)
        t += h
        hist.append((t, list(y)))
    return hist


def euler_totient(n: int) -> int:
    res, rem, p = n, n, 2
    while p * p <= rem:
        if rem % p == 0:
            while rem % p == 0:
                rem //= p
            res -= res // p
        p += 1
    return res - res // rem if rem > 1 else res


def one_sample_z_test(sample: Sequence[float], mu0: float) -> dict[str, float]:
    mean = statistics.mean(sample)
    se = statistics.stdev(sample) / math.sqrt(len(sample))
    z = (mean - mu0) / se if se > 0 else 0.0
    return {"mean": mean, "ci_low": mean - 1.96 * se, "ci_high": mean + 1.96 * se, "z": z, "p_value": math.erfc(abs(z) / math.sqrt(2.0))}


def bisection_root(f: Callable[[float], float], a: float, b: float, tol: float = 1e-10) -> float:
    lo, hi, fa = a, b, f(a)
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        fm = f(mid)
        if abs(fm) <= tol or 0.5 * (hi - lo) <= tol:
            return mid
        if fa * fm < 0:
            hi = mid
        else:
            lo, fa = mid, fm
    return 0.5 * (lo + hi)


def newton_raphson(f: Callable[[float], float], df: Callable[[float], float], x0: float, tol: float = 1e-12) -> float:
    x = float(x0)
    for _ in range(50):
        fx = f(x)
        if abs(fx) <= tol:
            return x
        x -= fx / df(x)
    return x


def curve_curvature_2d(x_fn: Callable[[float], float], y_fn: Callable[[float], float], t: float, h: float = 1e-4) -> float:
    xp = (x_fn(t + h) - x_fn(t - h)) / (2.0 * h)
    yp = (y_fn(t + h) - y_fn(t - h)) / (2.0 * h)
    xpp = (x_fn(t + h) - 2.0 * x_fn(t) + x_fn(t - h)) / (h * h)
    ypp = (y_fn(t + h) - 2.0 * y_fn(t) + y_fn(t - h)) / (h * h)
    return abs(xp * ypp - yp * xpp) / ((xp * xp + yp * yp) ** 1.5)


def s7_lesson_logic(demo: bool = False) -> None:
    section_heading("7.1 Logic, Tautologies & Bijective Mappings")
    print("  De Morgan tautology:", is_tautology(lambda p, q: (not (p and q)) == ((not p) or (not q)), 2))
    print("  2x+1 mod 5:", classify_mapping(list(range(5)), list(range(5)), {x: (2 * x + 1) % 5 for x in range(5)}))


def s7_lesson_real_analysis(demo: bool = False) -> None:
    section_heading("7.2 Real Analysis: Epsilon-N & Darboux Squeeze")
    print("  1/n < 0.01 at N =", epsilon_n_tail_index(lambda n: 1.0 / n, 0.0, 0.01, 500))
    print("  Darboux bounds on x^2 [0,1] (n=50):", [round(v, 5) for v in riemann_darboux_sums(lambda x: x * x, 0, 1, 50)])


def s7_lesson_algebra(demo: bool = False) -> None:
    section_heading("7.3 Abstract Algebra: Groups S_3, Rings Z_6 & Fields Z_7")
    s3 = list(itertools.permutations((0, 1, 2)))
    comp = lambda p, q: tuple(p[q[i]] for i in range(3))
    ok, ident = is_finite_group(s3, comp)
    print(f"  S_3 group={ok}, order(1,2,0)={element_order((1, 2, 0), ident, comp)}")
    print("  Z_6 zero divisors:", ring_zero_divisors(6), "| Z_7 inv(3) =", zn_inverse(3, 7))


def s7_lesson_linear_algebra(demo: bool = False) -> None:
    section_heading("7.4 Linear Algebra: RREF, Gram-Schmidt & Eigenvalues")
    red, piv = rref([[1, 2, -1, 3], [2, 4, 1, 9], [-1, -2, 2, -1]])
    print("  Pivots:", piv, "| Orthonormal basis:", [[round(x, 3) for x in q] for q in gram_schmidt([[1, 1, 0], [1, 0, 1]])])
    print("  Eigenvalues [[4,1],[1,3]]:", [round(x, 4) for x in eigenvalues_2x2([[4, 1], [1, 3]])])


def s7_lesson_discrete(demo: bool = False) -> None:
    section_heading("7.5 Discrete Math: BFS, Bipartite Graphs & Kruskal MST")
    adj = {"A": ["B", "C"], "B": ["A", "D"], "C": ["A", "D"], "D": ["B", "C"]}
    print("  BFS from A:", bfs_distances(adj, "A"), "| Bipartite?", is_bipartite(adj))
    print("  Kruskal MST weight:", kruskal_mst(4, [(1, 0, 1), (4, 0, 2), (2, 1, 2), (3, 2, 3)])[0])


def s7_lesson_ode(demo: bool = False) -> None:
    section_heading("7.6 Differential Equations: RK4 Harmonic Oscillator")
    traj = simulate_ode(lambda t, y: [y[1], -y[0]], 0.0, [1.0, 0.0], (2 * math.pi) / 100, 100)
    print(f"  y(2*pi) = {traj[-1][1][0]:.8f} (exact 1.0)")


def s7_lesson_complex(demo: bool = False) -> None:
    section_heading("7.7 Complex Analysis: Cauchy-Riemann Check")
    print("  f(z) = z^2 satisfies u_x = v_y = 2x and u_y = -v_x = -2y.")


def s7_lesson_number_theory(demo: bool = False) -> None:
    section_heading("7.8 Number Theory: Euler Totient & Theorem")
    print(f"  phi(15) = {euler_totient(15)} | 2^8 mod 15 = {pow(2, euler_totient(15), 15)}")


def s7_lesson_inference(demo: bool = False) -> None:
    section_heading("7.9 Central Limit Theorem & Statistical Inference")
    rng = random.Random(2026)
    means = [sum(rng.random() for _ in range(30)) / 30 for _ in range(100)]
    print("  95% CI & z-test vs mu0=0.5:", {k: round(v, 4) for k, v in one_sample_z_test(means, 0.5).items()})


def s7_lesson_numerical(demo: bool = False) -> None:
    section_heading("7.10 Bisection vs Newton-Raphson")
    print("  cbrt(2): bisection =", round(bisection_root(lambda x: x ** 3 - 2, 1, 2), 8), "| Newton =", round(newton_raphson(lambda x: x ** 3 - 2, lambda x: 3 * x * x, 1.5), 10))


def s7_lesson_modelling(demo: bool = False) -> None:
    section_heading("7.11 SIR Epidemic ODE Modelling")
    sir = simulate_ode(lambda t, y: [-0.45 * y[0] * y[1], 0.45 * y[0] * y[1] - 0.15 * y[1], 0.15 * y[1]], 0.0, [0.99, 0.01, 0.0], 0.5, 80)
    print("  Peak infected:", round(max(r[1][1] for r in sir), 3), "| Final recovered:", round(sir[-1][1][2], 3))


def s7_lesson_curvature(demo: bool = False) -> None:
    section_heading("7.12 Differential Geometry Curvature & Capstone")
    print(f"  Unit circle curvature = {curve_curvature_2d(math.cos, math.sin, 0.5):.6f} (exact 1.0)")


def s7_self_tests() -> list[tuple[bool, str]]:
    s3 = list(itertools.permutations((0, 1, 2)))
    comp = lambda p, q: tuple(p[q[i]] for i in range(3))
    ok_g, ident = is_finite_group(s3, comp)
    return [
        (is_tautology(lambda p, q: (not (p and q)) == ((not p) or (not q)), 2), "is_tautology"),
        (epsilon_n_tail_index(lambda n: 1.0 / n, 0.0, 0.1, 200) == 11, "epsilon_n_tail_index"),
        (ok_g and element_order((1, 2, 0), ident, comp) == 3, "is_finite_group"),
        (ring_zero_divisors(6) == [(2, 3), (3, 4)], "ring_zero_divisors"),
        (kruskal_mst(4, [(1, 0, 1), (4, 0, 2), (2, 1, 2), (3, 2, 3)])[0] == 6.0, "kruskal_mst"),
        (euler_totient(15) == 8, "euler_totient"),
        (one_sample_z_test([9.8, 10.1, 10.0, 10.2, 9.9], 10.0)["p_value"] > 0.05, "one_sample_z_test"),
        (math.isclose(curve_curvature_2d(math.cos, math.sin, 0.5), 1.0, rel_tol=1e-4), "curve_curvature_2d"),
    ]


# ===========================================================================
# STAGE 8 (LEVEL 9): AGES 22 – 24 YEARS — MASTER'S DEGREE IN MATHEMATICS
# ===========================================================================


def cantor_remaining_measure(steps: int) -> float:
    return (2.0 / 3.0) ** steps


def lebesgue_simple_integral(values: Sequence[float], measures: Sequence[float]) -> float:
    return sum(a * m for a, m in zip(values, measures))


def lp_norm(vec: Sequence[float], p: float | str) -> float:
    if p == "inf":
        return max((abs(x) for x in vec), default=0.0)
    return sum(abs(x) ** float(p) for x in vec) ** (1.0 / float(p))


def banach_fixed_point(contraction: Callable[[float], float], x0: float, tol: float = 1e-10) -> tuple[float, int]:
    x = float(x0)
    for k in range(1, 301):
        nx = contraction(x)
        if abs(nx - x) <= tol:
            return nx, k
        x = nx
    return x, 300


def sylow_counts(order: int, prime: int) -> list[int]:
    m = order
    while m % prime == 0:
        m //= prime
    return [np for np in range(1, m + 1) if m % np == 0 and np % prime == 1]


def is_ring_ideal_zn(subset: set[int], n: int) -> bool:
    if n <= 0 or 0 not in subset:
        return False
    return all((a - b) % n in subset for a in subset for b in subset) and all((r * a) % n in subset for r in range(n) for a in subset)


def classify_topology(universe: set[T], open_sets: Sequence[frozenset[T]]) -> dict[str, bool]:
    topo, u = set(open_sets), frozenset(universe)
    valid = frozenset() in topo and u in topo and all((a | b) in topo and (a & b) in topo for a in topo for b in topo)
    if not valid:
        return {"valid_topology": False, "hausdorff": False, "connected": False}
    elems = list(universe)
    t2 = all(any(a in u_s and b in v_s and not (u_s & v_s) for u_s in topo for v_s in topo) for i, a in enumerate(elems) for b in elems[i + 1 :])
    clopen = [s for s in topo if s and s != u and (u - s) in topo]
    return {"valid_topology": True, "hausdorff": t2, "connected": len(clopen) == 0}


def contour_residue(fn: Callable[[complex], complex], center: complex, radius: float, steps: int = 512) -> complex:
    dt = (2.0 * math.pi) / steps
    return sum(fn(center + cmath.rect(radius, (k + 0.5) * dt)) * cmath.rect(radius, (k + 0.5) * dt) * dt for k in range(steps)) / (2.0 * math.pi)


def conformal_angle_preservation(fn: Callable[[complex], complex], z0: complex, v1: complex, v2: complex, h: float = 1e-6) -> tuple[float, float]:
    w1 = (fn(z0 + h * v1) - fn(z0 - h * v1)) / (2.0 * h)
    w2 = (fn(z0 + h * v2) - fn(z0 - h * v2)) / (2.0 * h)
    return math.degrees(abs(cmath.phase(v2 / v1))), math.degrees(abs(cmath.phase(w2 / w1)))


def crt_solve(remainders: Sequence[int], moduli: Sequence[int]) -> tuple[int, int]:
    total_mod = 1
    for m in moduli:
        total_mod *= m
    x = sum(r * (total_mod // m) * pow(total_mod // m, -1, m) for r, m in zip(remainders, moduli))
    return x % total_mod, total_mod


def pell_fundamental_solution(d: int) -> tuple[int, int]:
    a0 = math.isqrt(d)
    m, denom, a, p_prev, p, q_prev, q = 0, 1, a0, 1, a0, 0, 1
    while p * p - d * q * q != 1:
        m = denom * a - m
        denom = (d - m * m) // denom
        a = (a0 + m) // denom
        p_prev, p = p, a * p + p_prev
        q_prev, q = q, a * q + q_prev
    return p, q


def markov_stationary_power(transition: Sequence[Sequence[float]], steps: int = 200) -> list[float]:
    n = len(transition)
    pi = [1.0 / n] * n
    for _ in range(steps):
        pi = [sum(pi[i] * transition[i][j] for i in range(n)) for j in range(n)]
    return pi


def heat_equation_1d_ftcs(u0: Sequence[float], alpha: float, dx: float, dt: float, steps: int) -> list[float]:
    r = alpha * dt / (dx * dx)
    if r > 0.5:
        raise ValueError("Unstable FTCS ratio")
    u = [float(v) for v in u0]
    u[0] = u[-1] = 0.0
    for _ in range(steps):
        nxt = [0.0] * len(u)
        for i in range(1, len(u) - 1):
            nxt[i] = u[i] + r * (u[i + 1] - 2.0 * u[i] + u[i - 1])
        u = nxt
    return u


def stereographic_to_plane(pt: tuple[float, float, float]) -> tuple[float, float]:
    return (pt[0] / (1.0 - pt[2]), pt[1] / (1.0 - pt[2]))


def plane_to_sphere(u: float, v: float) -> tuple[float, float, float]:
    s = u * u + v * v + 1.0
    return (2.0 * u / s, 2.0 * v / s, (u * u + v * v - 1.0) / s)


def project_box(vec: Sequence[float], low: float, high: float) -> list[float]:
    return [min(high, max(low, x)) for x in vec]


def projected_gradient_descent(grad_fn: Callable[[Sequence[float]], Sequence[float]], proj_fn: Callable[[Sequence[float]], list[float]], x0: Sequence[float], lr: float = 0.1, steps: int = 100) -> list[float]:
    x = proj_fn(list(x0))
    for _ in range(steps):
        x = proj_fn([xi - lr * gi for xi, gi in zip(x, grad_fn(x))])
    return x


def s8_lesson_measure(demo: bool = False) -> None:
    section_heading("8.1 Measure Theory & Lebesgue Integration")
    print(f"  Cantor measure step 10 = {cantor_remaining_measure(10):.6f} | Lebesgue simple = {lebesgue_simple_integral([3, 5, 999], [2, 0.5, 0]):g}")


def s8_lesson_functional(demo: bool = False) -> None:
    section_heading("8.2 Functional Analysis: Norms & Banach Fixed Points")
    fp, iters = banach_fixed_point(lambda x: 0.5 * math.cos(x), 0.0)
    print(f"  l^2([3,-4,12]) = {lp_norm([3, -4, 12], 2):g} | Fixed point = {fp:.8f} ({iters} iters)")


def s8_lesson_sylow(demo: bool = False) -> None:
    section_heading("8.3 Sylow Subgroups & Ring Ideals")
    print("  |G|=12 Sylow counts: n_2=", sylow_counts(12, 2), "n_3=", sylow_counts(12, 3), "| 3Z_6 ideal?", is_ring_ideal_zn({0, 3}, 6))


def s8_lesson_topology(demo: bool = False) -> None:
    section_heading("8.4 Topology: Hausdorff & Connectedness")
    print("  Sierpinski {1,2}:", classify_topology({1, 2}, [frozenset(), frozenset({1}), frozenset({1, 2})]))


def s8_lesson_residues(demo: bool = False) -> None:
    section_heading("8.5 Complex Residues & Conformal Maps")
    res = contour_residue(lambda z: 1.0 / (z * z + 1.0), 1j, 0.5)
    b_a, a_a = conformal_angle_preservation(lambda z: z * z, 1 + 1j, 1, 1 + 1j)
    print(f"  Res(1/(z^2+1), +i) = {res:.5f} | Conformal z^2: {b_a:.2f} -> {a_a:.2f} deg")


def s8_lesson_pell(demo: bool = False) -> None:
    section_heading("8.6 CRT & Pell's Equation")
    print("  CRT([2,3,2], [3,5,7]) =", crt_solve([2, 3, 2], [3, 5, 7]), "| Pell(13) =", pell_fundamental_solution(13))


def s8_lesson_stochastic(demo: bool = False) -> None:
    section_heading("8.7 Markov Chains & Random Walks")
    print("  Stationary pi:", [round(v, 4) for v in markov_stationary_power([[0.7, 0.2, 0.1], [0.3, 0.5, 0.2], [0.2, 0.3, 0.5]])])


def s8_lesson_pde(demo: bool = False) -> None:
    section_heading("8.8 1D Heat Equation (FTCS)")
    u = heat_equation_1d_ftcs([math.sin(math.pi * i / 20) for i in range(21)], 0.05, 0.05, 0.01, 50)
    print(f"  u(0.5, 0.5) = {u[10]:.6f} (exact {math.exp(-0.05 * math.pi**2 * 0.5):.6f})")


def s8_lesson_manifolds(demo: bool = False) -> None:
    section_heading("8.9 Manifolds: Stereographic Atlas on S^2")
    pt = (0.6, 0.0, 0.8)
    print("  (0.6,0,0.8) -> R^2:", stereographic_to_plane(pt), "-> back:", [round(c, 6) for c in plane_to_sphere(*stereographic_to_plane(pt))])


def s8_lesson_optimisation(demo: bool = False) -> None:
    section_heading("8.10 Convex Constrained Optimisation")
    print("  Min (x-3)^2+(y-2)^2 on [-1,1]^2:", [round(v, 5) for v in projected_gradient_descent(lambda v: [2 * (v[0] - 3), 2 * (v[1] - 2)], lambda v: project_box(v, -1, 1), [0, 0], 0.2, 40)])


def s8_lesson_research(demo: bool = False) -> None:
    section_heading("8.11 Master's Research Methods & Dissertation")
    print("  Read papers -> probe hypotheses -> test counterexamples -> write & defend thesis.")


def s8_lesson_challenge(demo: bool = False) -> None:
    section_heading("8.12 Master's Challenge")
    print("  Cantor measure=0 | Incomplete metric space fails Cauchy | x^2-2y^2=1 -> x=3 | Res(1/(z-5))=1")


def s8_self_tests() -> list[tuple[bool, str]]:
    fp, _ = banach_fixed_point(lambda x: 0.5 * math.cos(x), 0.0)
    return [
        (math.isclose(cantor_remaining_measure(3), 8.0 / 27.0), "cantor_remaining_measure"),
        (math.isclose(fp, 0.5 * math.cos(fp), rel_tol=1e-9), "banach_fixed_point"),
        (sylow_counts(12, 3) == [1, 4] and is_ring_ideal_zn({0, 3}, 6), "sylow_and_ideals"),
        (cmath.isclose(contour_residue(lambda z: 1.0 / (z * z + 1.0), 1j, 0.5), -0.5j, rel_tol=1e-6), "contour_residue"),
        (math.isclose(*conformal_angle_preservation(lambda z: z * z, 1 + 1j, 1, 1j), rel_tol=1e-6), "conformal_angle_preservation"),
        (crt_solve([2, 3, 2], [3, 5, 7]) == (23, 105) and pell_fundamental_solution(13) == (649, 180), "crt_and_pell"),
        (all(math.isclose(v, 1.0, rel_tol=1e-6) for v in projected_gradient_descent(lambda v: [2 * (v[0] - 3), 2 * (v[1] - 2)], lambda v: project_box(v, -1, 1), [0, 0], 0.2, 40)), "projected_gradient_descent"),
    ]


# ===========================================================================
# STAGE 9 (LEVEL 10): AGES 24 – 30+ YEARS — PhD IN MATHEMATICS
# ===========================================================================


def zeta_euler_comparison(s: float, n_terms: int = 1500, prime_limit: int = 1500) -> tuple[float, float]:
    d_sum = sum(n ** (-s) for n in range(1, n_terms + 1))
    e_prod = 1.0
    for p in sieve_primes(prime_limit):
        e_prod /= 1.0 - (p ** (-s))
    return d_sum, e_prod


def ec_add(p1: tuple[int, int] | None, p2: tuple[int, int] | None, a: int, mod: int) -> tuple[int, int] | None:
    if p1 is None:
        return p2
    if p2 is None:
        return p1
    x1, y1 = p1
    x2, y2 = p2
    if x1 == x2 and (y1 + y2) % mod == 0:
        return None
    slope = ((3 * x1 * x1 + a) * pow(2 * y1, -1, mod)) % mod if p1 == p2 else ((y2 - y1) * pow((x2 - x1) % mod, -1, mod)) % mod
    x3 = (slope * slope - x1 - x2) % mod
    return (x3, (slope * (x1 - x3) - y1) % mod)


def goldbach_pair(even_n: int) -> tuple[int, int]:
    primes = sieve_primes(even_n)
    pset = set(primes)
    for p in primes:
        if (even_n - p) in pset:
            return (p, even_n - p)
    raise RuntimeError(f"Counterexample at {even_n}")


def betti_numbers_1d(n_vertices: int, edges: Sequence[tuple[int, int]]) -> tuple[int, int]:
    parent = list(range(n_vertices))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    rank_d1 = 0
    for u, v in edges:
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[rv] = ru
            rank_d1 += 1
    return n_vertices - rank_d1, len(edges) - rank_d1


def dft(signal: Sequence[complex]) -> list[complex]:
    n = len(signal)
    return [sum(signal[m] * cmath.exp(-2j * math.pi * k * m / n) for m in range(n)) for k in range(n)]


def idft(spectrum: Sequence[complex]) -> list[complex]:
    n = len(spectrum)
    return [sum(spectrum[k] * cmath.exp(2j * math.pi * k * m / n) for k in range(n)) / n for m in range(n)]


def power_iteration_spectral_radius(matrix: Sequence[Sequence[float]], iters: int = 80) -> tuple[float, list[float]]:
    n = len(matrix)
    v = [1.0 / math.sqrt(n)] * n
    lam = 0.0
    for _ in range(iters):
        w = [sum(matrix[i][j] * v[j] for j in range(n)) for i in range(n)]
        norm = math.sqrt(sum(x * x for x in w))
        v = [x / norm for x in w]
        lam = sum(v[i] * sum(matrix[i][j] * v[j] for j in range(n)) for i in range(n))
    return lam, v


def euler_maruyama_gbm(s0: float, mu: float, sigma: float, t_end: float, steps: int, rng: random.Random) -> float:
    dt, s = t_end / steps, float(s0)
    sd = math.sqrt(dt)
    for _ in range(steps):
        s += mu * s * dt + sigma * s * rng.gauss(0.0, 1.0) * sd
    return s


def hoeffding_bound(n: int, eps: float) -> float:
    return min(1.0, 2.0 * math.exp(-2.0 * n * eps * eps))


def mle_gaussian(sample: Sequence[float]) -> tuple[float, float]:
    mu = sum(sample) / len(sample)
    return mu, sum((x - mu) ** 2 for x in sample) / len(sample)


def chi_square_gof(observed: Sequence[float], expected: Sequence[float]) -> float:
    return sum(((o - e) ** 2) / e for o, e in zip(observed, expected))


def discrete_gauss_bonnet_defect(angle_sums: Sequence[float]) -> tuple[float, float]:
    defect = sum(2.0 * math.pi - s for s in angle_sums)
    return defect, defect / (2.0 * math.pi)


def spherical_geodesic_length(t1: float, p1: float, t2: float, p2: float, r: float = 1.0) -> float:
    c = max(-1.0, min(1.0, math.sin(t1) * math.sin(t2) * math.cos(p1 - p2) + math.cos(t1) * math.cos(t2)))
    return r * math.acos(c)


def affine_variety_points_mod_p(poly_mod: Callable[[int, int, int], int], p: int) -> list[tuple[int, int]]:
    return [(x, y) for x in range(p) for y in range(p) if poly_mod(x, y, p) % p == 0]


def advection_1d_upwind(u0: Sequence[float], speed: float, dx: float, dt: float, steps: int) -> list[float]:
    cfl = speed * dt / dx
    u, n = list(u0), len(u0)
    for _ in range(steps):
        u = [u[i] - cfl * (u[i] - u[(i - 1) % n]) for i in range(n)]
    return u


def burgers_1d_viscous(u0: Sequence[float], nu: float, dx: float, dt: float, steps: int) -> list[float]:
    u, n = list(u0), len(u0)
    for _ in range(steps):
        nxt = [0.0] * n
        for i in range(n):
            ul, ur = u[(i - 1) % n], u[(i + 1) % n]
            adv = u[i] * (u[i] - ul) / dx if u[i] >= 0 else u[i] * (ur - u[i]) / dx
            nxt[i] = u[i] - dt * adv + dt * nu * (ur - 2.0 * u[i] + ul) / (dx * dx)
        u = nxt
    return u


def arc_length_functional(ys: Sequence[float], dx: float) -> float:
    return sum(math.hypot(dx, ys[i + 1] - ys[i]) for i in range(len(ys) - 1))


def fermat_number(n: int) -> int:
    return (1 << (1 << n)) + 1


def s9_lesson_number_theory(demo: bool = False) -> None:
    section_heading("9.1 PhD Number Theory: Zeta, Elliptic Curves & Goldbach")
    print("  zeta(2) Dirichlet vs Euler:", [round(v, 5) for v in zeta_euler_comparison(2.0)])
    print("  Elliptic curve G=(5,1) -> 2G:", ec_add((5, 1), (5, 1), 2, 17), "| Goldbach(100):", goldbach_pair(100))


def s9_lesson_topology(demo: bool = False) -> None:
    section_heading("9.2 PhD Algebra & Simplicial Homology")
    print("  Betti numbers -> Tree:", betti_numbers_1d(4, [(0, 1), (1, 2), (2, 3)]), "| Circle S^1:", betti_numbers_1d(4, [(0, 1), (1, 2), (2, 3), (3, 0)]))


def s9_lesson_analysis(demo: bool = False) -> None:
    section_heading("9.3 PhD Harmonic Analysis: DFT & Spectral Radius")
    sig = [1.0, 2.0, -1.0, 0.5]
    spec = dft(sig)
    print(f"  Parseval: time={sum(x*x for x in sig):.4f}, freq/N={sum(abs(z)**2 for z in spec)/4:.4f}")
    print("  Spectral radius:", round(power_iteration_spectral_radius([[4, 1, 0], [1, 3, 1], [0, 1, 2]])[0], 5))


def s9_lesson_stochastic(demo: bool = False) -> None:
    section_heading("9.4 PhD Stochastic Calculus, Concentration & MLE")
    rng = random.Random(2026)
    finals = [euler_maruyama_gbm(100.0, 0.08, 0.25, 1.0, 50, rng) for _ in range(300)]
    mu_h, var_h = mle_gaussian(finals)
    print(f"  GBM E[S_T] MLE={mu_h:.2f} (exact {100*math.exp(0.08):.2f}) | Hoeffding(200,0.1)<={hoeffding_bound(200,0.1):.4f}")
    print(f"  Chi-square GOF [48,52,49,51] = {chi_square_gof([48, 52, 49, 51], [50, 50, 50, 50]):.3f}")


def s9_lesson_geometry(demo: bool = False) -> None:
    section_heading("9.5 PhD Riemannian & Algebraic Geometry")
    _, chi = discrete_gauss_bonnet_defect([3 * math.pi / 2] * 8)
    pts = affine_variety_points_mod_p(lambda x, y, p: (x * x + y * y - 1) % p, 7)
    print(f"  Cube Gauss-Bonnet chi = {chi:.1f} | Sphere geodesic = {spherical_geodesic_length(math.pi/2, 0, 0, 0):.4f}")
    print(f"  Algebraic variety V(x^2+y^2-1) over F_7: {len(pts)} points")


def s9_lesson_applied(demo: bool = False) -> None:
    section_heading("9.6 PhD Applied Math: Advection, Burgers Fluid & Variational Action")
    u_b = burgers_1d_viscous([0.5 + 0.4 * math.sin(2 * math.pi * i / 20) for i in range(20)], 0.05, 0.05, 0.005, 25)
    print(f"  Burgers peak = {max(u_b):.4f} | Geodesic action straight={arc_length_functional([0.0, 0.5, 1.0], 0.5):.4f} < bent={arc_length_functional([0.0, 0.8, 1.0], 0.5):.4f}")


def s9_lesson_workflow(demo: bool = False) -> None:
    section_heading("9.7 The 8-Step PhD Research Workflow")
    print("  1.Read papers -> 2.Open question -> 3.Tools -> 4.Conjectures -> 5.Proofs -> 6.Refine -> 7.Original result -> 8.Thesis defense.")


def s9_lesson_conjecture(demo: bool = False) -> None:
    section_heading("9.8 Conjecture vs. Proof: Euler's F_5 = 641 * 6700417")
    f5 = fermat_number(5)
    print(f"  F_0..F_4 are prime, yet F_5 = {f5} = 641 * {f5 // 641}!")


def s9_lesson_map(demo: bool = False) -> None:
    section_heading("9.9 Complete Mathematical Knowledge Map")
    print("  Foundations | Algebra | Analysis | Geometry | Discrete | Prob & Stats | Applied | Computational")


def s9_lesson_defense(demo: bool = False) -> None:
    section_heading("9.10 Doctoral Qualifying & Defense Challenge")
    print("  beta_1(S^1)=1 | Gauss-Bonnet(S^2)=4*pi | F_5 factor=641 | DFT Parseval=True")


def s9_self_tests() -> list[tuple[bool, str]]:
    sig = [1.0, -2.0, 3.0, 0.5]
    rec = [z.real for z in idft(dft(sig))]
    return [
        (ec_add((5, 1), (5, 1), 2, 17) == (6, 3), "ec_add"),
        (betti_numbers_1d(4, [(0, 1), (1, 2), (2, 3), (3, 0)]) == (1, 1), "betti_numbers_1d"),
        (max(abs(a - b) for a, b in zip(sig, rec)) < 1e-10, "dft_idft"),
        (math.isclose(discrete_gauss_bonnet_defect([math.pi] * 4)[1], 2.0), "discrete_gauss_bonnet"),
        (len(affine_variety_points_mod_p(lambda x, y, p: (x * x + y * y - 1) % p, 7)) == 8, "affine_variety_points_mod_p"),
        (mle_gaussian([2.0, 4.0]) == (3.0, 1.0) and chi_square_gof([50, 50], [50, 50]) == 0.0, "statistical_inference"),
        (fermat_number(5) % 641 == 0, "fermat_number_counterexample"),
    ]


# ===========================================================================
# MASTER STAGE REGISTRY & VECTOR SVG GALLERY FOR JUPYTER WORKBOOKS
# ===========================================================================


STAGES: list[StageSpec] = [
    StageSpec(1, "Level 1", "Birth – 3 Years", "Mathematical Intuition", "How many objects are there?", "0 to 3", [
        ("Quantity & counting", s1_lesson_quantity), ("Comparison (big/small, more/less)", s1_lesson_comparison),
        ("Shapes & familiar objects", s1_lesson_shapes), ("Sorting & classification", s1_lesson_sorting),
        ("Patterns in sounds & blocks", s1_lesson_patterns), ("Space & position", s1_lesson_space),
        ("Early measurement", s1_lesson_measurement), ("Early logic & physical fit", s1_lesson_logic),
        ("Cause & effect", s1_lesson_cause_effect), ("Approximate 0–3 age path", s1_lesson_age_path),
    ], s1_self_tests),
    StageSpec(2, "Level 2", "Ages 3 – 6 Years", "Early Mathematical Thinking", "What patterns and shapes appear here?", "3 to 6", [
        ("Number sense & counting 1–100", s2_lesson_counting), ("Comparing quantities", s2_lesson_comparison),
        ("Sorting by attributes", s2_lesson_sorting), ("2D & 3D shapes", s2_lesson_shapes),
        ("Repeating & growing patterns", s2_lesson_patterns), ("Early addition & subtraction", s2_lesson_add_sub),
        ("Informal measurement", s2_lesson_measurement), ("Position & spatial words", s2_lesson_position),
        ("Sequencing & early clock time", s2_lesson_time), ("Simple data & tallies", s2_lesson_data),
        ("Early years review", s2_lesson_review),
    ], s2_self_tests),
    StageSpec(3, "Level 3–4", "Ages 6 – 10 Years", "Primary Mathematics", "What is 5 + 3, and how do operations work?", "6 to 10", [
        ("Number system, primes & divisibility", s3_lesson_numbers), ("Four operations & area model", s3_lesson_arithmetic),
        ("Fractions, %, decimals & ratios", s3_lesson_fractions), ("Angles, shapes & symmetry", s3_lesson_geometry),
        ("Measurement, temp & money", s3_lesson_measurement), ("Patterns & sequences", s3_lesson_patterns),
        ("Data, tallies & bar charts", s3_lesson_data), ("Early algebra & balances", s3_lesson_algebra),
        ("Word problems & bar models", s3_lesson_word_problems), ("Coordinate spatial grids", s3_lesson_coordinates),
        ("Primary review quiz", s3_lesson_quiz),
    ], s3_self_tests),
    StageSpec(4, "Level 5", "Ages 10 – 13 Years", "Building Foundations", "How do we solve x + 3 = 8?", "10 to 13", [
        ("Number systems & integers", s4_lesson_numbers), ("Arithmetic & order of operations", s4_lesson_arithmetic),
        ("Fractions & % change", s4_lesson_fractions), ("Ratio & unit rates", s4_lesson_ratio),
        ("Powers, roots & scientific notation", s4_lesson_powers), ("Algebra: ax + b = c", s4_lesson_algebra),
        ("Sequences & functions", s4_lesson_sequences), ("Polygons & compass constructions", s4_lesson_geometry),
        ("Area, surface area & volume", s4_lesson_measurement), ("Coordinates & transformations", s4_lesson_coordinates),
        ("Statistics (mean/median/mode)", s4_lesson_statistics), ("Probability simulation", s4_lesson_probability),
        ("Pythagoras & intro trig", s4_lesson_triangles), ("Logic & simple proofs", s4_lesson_logic),
        ("Middle school challenge", s4_lesson_challenge),
    ], s4_self_tests),
    StageSpec(5, "Level 6", "Ages 13 – 16 Years", "Secondary Mathematics", "Why is this formula always true?", "13 to 16", [
        ("Linear & simultaneous systems", s5_lesson_systems), ("Quadratic equations & vertex", s5_lesson_quadratics),
        ("Polynomials, factorisation & identities", s5_lesson_polynomials), ("Inequalities, AP & GP series", s5_lesson_inequalities_series),
        ("Euclidean & circle theorems", s5_lesson_theorems), ("Coordinate geometry", s5_lesson_coord_geom),
        ("Trigonometry & cosine rule", s5_lesson_trig), ("Functions & transformations", s5_lesson_functions),
        ("Quartiles, IQR & spread", s5_lesson_stats), ("Probability & counting", s5_lesson_counting),
        ("Reasoning, contradiction & induction", s5_lesson_proof), ("Secondary challenge", s5_lesson_challenge),
    ], s5_self_tests),
    StageSpec(6, "Level 7", "Ages 16 – 18 Years", "Advanced Secondary", "How do calculus and vectors model change?", "16 to 18", [
        ("Sets, subsets & equivalence relations", s6_lesson_sets), ("Inverse, composite & special functions", s6_lesson_functions),
        ("Limits & numerical differentiation", s6_lesson_diff), ("Integration, motion & area", s6_lesson_integ),
        ("Complex numbers & De Moivre", s6_lesson_complex), ("Matrices & determinants", s6_lesson_matrices),
        ("Compound trig identities", s6_lesson_trig), ("Circles & conic sections", s6_lesson_conics),
        ("2D & 3D vectors", s6_lesson_vectors), ("Combinatorics & Binomial Theorem", s6_lesson_binomial),
        ("Bayes' theorem & Binomial dist", s6_lesson_bayes), ("Infinite series & challenge", s6_lesson_series),
    ], s6_self_tests),
    StageSpec(7, "Level 8", "Ages 18 – 22 Years", "Bachelor's Degree in Mathematics", "Can I prove this statement rigorously?", "18 to 22", [
        ("Logic, tautologies & mappings", s7_lesson_logic), ("Real analysis: epsilon-N & Darboux", s7_lesson_real_analysis),
        ("Abstract algebra: groups, rings, fields", s7_lesson_algebra), ("Linear algebra: RREF & eigenvalues", s7_lesson_linear_algebra),
        ("Discrete math: BFS & Kruskal MST", s7_lesson_discrete), ("ODEs via RK4", s7_lesson_ode),
        ("Complex analysis: Cauchy-Riemann", s7_lesson_complex), ("Number theory: Euler totient", s7_lesson_number_theory),
        ("CLT & statistical inference", s7_lesson_inference), ("Numerical root finding", s7_lesson_numerical),
        ("SIR dynamical modelling", s7_lesson_modelling), ("Curvature & capstone", s7_lesson_curvature),
    ], s7_self_tests),
    StageSpec(8, "Level 9", "Ages 22 – 24 Years", "Master's Degree in Mathematics", "How does it connect to advanced structures?", "22 to 24", [
        ("Measure theory & Lebesgue", s8_lesson_measure), ("Functional analysis & Banach", s8_lesson_functional),
        ("Sylow theory & ring ideals", s8_lesson_sylow), ("Topology: Hausdorff & connected", s8_lesson_topology),
        ("Residues & conformal mappings", s8_lesson_residues), ("CRT & Pell's equation", s8_lesson_pell),
        ("Markov chains & random walks", s8_lesson_stochastic), ("1D Heat equation (FTCS)", s8_lesson_pde),
        ("Manifolds: stereographic charts", s8_lesson_manifolds), ("Convex constrained optimisation", s8_lesson_optimisation),
        ("Research methods & thesis", s8_lesson_research), ("Master's challenge", s8_lesson_challenge),
    ], s8_self_tests),
    StageSpec(9, "Level 10", "Ages 24 – 30+ Years", "PhD in Mathematics", "Can I discover and prove something new?", "24 to 30", [
        ("PhD Number Theory (Zeta, EC, Goldbach)", s9_lesson_number_theory), ("PhD Algebra & Simplicial Topology", s9_lesson_topology),
        ("PhD Harmonic Analysis (DFT & Parseval)", s9_lesson_analysis), ("PhD SDEs, Concentration & MLE", s9_lesson_stochastic),
        ("PhD Riemannian & Algebraic Geometry", s9_lesson_geometry), ("PhD Fluid Burgers & Variational Action", s9_lesson_applied),
        ("8-Step PhD Research Workflow", s9_lesson_workflow), ("Conjecture vs. Proof (F_5)", s9_lesson_conjecture),
        ("Complete Mathematical Knowledge Map", s9_lesson_map), ("Doctoral defense challenge", s9_lesson_defense),
    ], s9_self_tests),
]


def svg_master_roadmap() -> str:
    """Return a rich SVG panoramic timeline of all 9 Birth-to-PhD stages."""
    colors = ["#22c55e", "#10b981", "#06b6d4", "#3b82f6", "#6366f1", "#8b5cf6", "#a855f7", "#ec4899", "#f59e0b"]
    nodes = []
    for idx, st in enumerate(STAGES):
        x = 24 + idx * 78
        y = 148 - idx * 12
        col = colors[idx]
        nodes.append(
            f'<rect x="{x}" y="{y}" width="68" height="44" rx="8" fill="{col}" stroke="#ffffff" stroke-width="2"/>'
            f'<text x="{x+34}" y="{y+18}" text-anchor="middle" font-family="sans-serif" font-size="10" font-weight="bold" fill="#ffffff">{st.level_label}</text>'
            f'<text x="{x+34}" y="{y+33}" text-anchor="middle" font-family="sans-serif" font-size="9" fill="#f8fafc">{st.age_band.replace(" Years", "")}</text>'
        )
    return (
        '<svg width="740" height="215" viewBox="0 0 740 215" xmlns="http://www.w3.org/2000/svg">'
        '<rect width="740" height="215" rx="14" fill="#0f172a"/>'
        '<text x="370" y="26" text-anchor="middle" font-family="sans-serif" font-size="15" font-weight="bold" fill="#f8fafc">'
        'The Complete Mathematics Learning Journey: Birth to PhD (105 Modules)</text>'
        '<path d="M 58 170 L 682 74" stroke="#38bdf8" stroke-width="4" stroke-dasharray="6"/>'
        + "".join(nodes)
        + '<text x="370" y="202" text-anchor="middle" font-family="sans-serif" font-size="11" fill="#94a3b8">'
        'Explore -> Learn -> Reason -> Prove -> Connect -> Discover Original Mathematics</text></svg>'
    )


def print_knowledge_map() -> None:
    """Display the complete 8-branch Mathematical Knowledge Map and progression."""
    hero_banner("THE COMPLETE MATHEMATICAL KNOWLEDGE MAP", "Birth to PhD (8 Core Branches & Cognitive Progression)")
    branches = [
        ("1. Foundations", "Logic, sets, proof, number systems", "Stages 1–9"),
        ("2. Algebra", "Equations, groups, rings, fields, linear algebra", "Stages 3–9"),
        ("3. Analysis", "Calculus, real, complex, measure & harmonic analysis", "Stages 6–9"),
        ("4. Geometry & Topology", "Euclidean, conics, manifolds, Gauss-Bonnet, varieties", "Stages 1–9"),
        ("5. Discrete Math", "Graphs, trees, combinatorics, CRT, Pell, zeta", "Stages 3–9"),
        ("6. Probability & Stats", "Tallies, Bayes, CLT, inference, SDEs, MLE", "Stages 2–9"),
        ("7. Applied Math", "ODEs, SIR, Heat/Advection/Burgers PDEs, optimisation", "Stages 6–9"),
        ("8. Computational Math", "Algorithms, Newton-Raphson, RK4, DFT, Monte Carlo", "Stages 3–9"),
    ]
    for name, topics, span in branches:
        print(f"  {name:<23s} | {topics:<50s} | {span}")
    print("\nTotal amalgamated curriculum: 9 stages |", sum(len(s.lessons) for s in STAGES), "lessons | pure Python stdlib.")


def run_all_self_tests() -> bool:
    """Execute self-tests across every stage 1..9."""
    hero_banner("MASTER SELF-TEST SUITE (ALL 9 STAGES)")
    all_ok = True
    total_checks = 0
    for st in STAGES:
        results = st.self_tests()
        stage_ok = all(ok for ok, _ in results)
        all_ok = all_ok and stage_ok
        total_checks += len(results)
        print(f"[{'PASS' if stage_ok else 'FAIL'}] Stage {st.stage_num} ({st.level_label}, {st.age_band}): {sum(ok for ok, _ in results)}/{len(results)} checks")
        for ok, label in results:
            if not ok:
                print(f"       FAIL: {label}")
    print(f"\nOverall: {total_checks} checks across 9 stages -> {'ALL PASSED' if all_ok else 'FAILURES DETECTED'}.")
    return all_ok


def run_stage(stage: StageSpec, lesson_num: int | None = None) -> None:
    """Run all lessons in a stage (or one lesson when lesson_num is given) non-interactively."""
    global _NON_INTERACTIVE
    prev = _NON_INTERACTIVE
    _NON_INTERACTIVE = True
    try:
        stage_banner(stage.stage_num, stage.level_label, stage.age_band, stage.title, stage.core_question)
        if lesson_num is not None:
            if not (1 <= lesson_num <= len(stage.lessons)):
                raise ValueError(f"Stage {stage.stage_num} has lessons 1..{len(stage.lessons)}")
            stage.lessons[lesson_num - 1][1](True)
        else:
            for _, fn in stage.lessons:
                fn(True)
    finally:
        _NON_INTERACTIVE = prev


def run_grand_tour() -> None:
    """Run all 9 stages and all 105 lessons in chronological Birth-to-PhD order."""
    hero_banner("GRAND TOUR: BIRTH TO PhD IN MATHEMATICS", f"9 Stages | {sum(len(s.lessons) for s in STAGES)} Lessons")
    for st in STAGES:
        run_stage(st)
    print_knowledge_map()


def stage_submenu(stage: StageSpec) -> None:
    """Interactive submenu for a single developmental stage."""
    while True:
        stage_banner(stage.stage_num, stage.level_label, stage.age_band, stage.title, stage.core_question)
        for idx, (name, _) in enumerate(stage.lessons, 1):
            print(f"  {idx:2d}. {name}")
        print(f"  {len(stage.lessons) + 1:2d}. Run all lessons in Stage {stage.stage_num}")
        print("   0. Back to Master Menu")

        choice = get_int("\nSelect lesson: ", 0, 0, len(stage.lessons) + 1)
        if choice == 0:
            break
        if choice == len(stage.lessons) + 1:
            run_stage(stage)
        else:
            stage.lessons[choice - 1][1](False)
        pause()


def interactive_master_menu() -> None:
    """Interactive top-level Birth-to-PhD explorer."""
    while True:
        hero_banner("THE MATHEMATICS LEARNING JOURNEY (BIRTH TO PhD)", "Unified Interactive Explorer — Python Standard Library Only")
        for st in STAGES:
            print(f"  {st.stage_num}. {st.level_label:<9s} | {st.age_band:<16s} | {st.title:<32s} ({len(st.lessons)} lessons)")
        print("\n  A. Grand Tour (run all 9 stages, 105 lessons)")
        print("  M. Complete Mathematical Knowledge Map")
        print("  T. Run All Self-Tests across 9 stages")
        print("  Q. Quit")

        raw = get_text("\nChoose 1–9, A, M, T, or Q: ", "Q").upper()
        if raw == "Q":
            print("Keep exploring, questioning, proving, and discovering!")
            break
        if raw == "A":
            run_grand_tour()
            pause()
        elif raw == "M":
            print_knowledge_map()
            pause()
        elif raw == "T":
            run_all_self_tests()
            pause()
        elif raw.isdigit() and 1 <= int(raw) <= 9:
            stage_submenu(STAGES[int(raw) - 1])
        else:
            print("Please enter 1–9, A, M, T, or Q.")


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for the complete Birth-to-PhD Mathematics Lab."""
    parser = argparse.ArgumentParser(
        description="Unified Birth-to-PhD Mathematics Learning Journey (all 9 stages, 105 lessons)."
    )
    parser.add_argument("--all", action="store_true", help="run all 9 stages chronologically")
    parser.add_argument("--stage", type=int, choices=range(1, 10), help="run stage 1..9")
    parser.add_argument("--lesson", type=int, help="run specific 1-based lesson within --stage")
    parser.add_argument("--self-test", action="store_true", help="run self-tests across all 9 stages")
    parser.add_argument("--map", action="store_true", help="display the complete mathematical knowledge map")
    args = parser.parse_args(argv)

    if args.self_test:
        return 0 if run_all_self_tests() else 1
    if args.map:
        print_knowledge_map()
        return 0
    if args.all:
        run_grand_tour()
        return 0
    if args.stage is not None:
        try:
            run_stage(STAGES[args.stage - 1], args.lesson)
        except ValueError as err:
            print(f"Error: {err}", file=sys.stderr)
            return 2
        return 0
    interactive_master_menu()
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (KeyboardInterrupt, BrokenPipeError):
        print("\nSession ended.", file=sys.stderr)
        raise SystemExit(130)
