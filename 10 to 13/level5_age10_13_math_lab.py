
"""
LEVEL 5 MATHEMATICS PLAY LAB
Age group: 10–13 years

Run:
    python level5_age10_13_math_lab.py

Topics:
1. Number systems and integers
2. Arithmetic and order of operations
3. Fractions, decimals and percentages
4. Ratio and proportion
5. Powers, roots and scientific notation
6. Algebra and equations
7. Sequences and functions
8. Angles and polygons
9. Area, perimeter and volume
10. Coordinates and transformations
11. Statistics
12. Probability
13. Pythagoras and introductory trigonometry
14. Logic and algorithms
15. Mixed mathematics challenge
"""

import argparse
from fractions import Fraction
from math import gcd, sqrt, isqrt, pi
import random
import sys


# --------------------------------------------------
# GENERAL HELPER FUNCTIONS
# --------------------------------------------------

def title(text):
    print("\n" + "=" * 65)
    print(text.upper())
    print("=" * 65)


_NON_INTERACTIVE = False


def get_int(prompt, default):
    if _NON_INTERACTIVE:
        return default
    try:
        value = input(prompt).strip()
        return int(value) if value else default
    except (ValueError, EOFError):
        return default


def get_float(prompt, default):
    if _NON_INTERACTIVE:
        return default
    try:
        value = input(prompt).strip()
        return float(value) if value else default
    except (ValueError, EOFError):
        return default


def pause():
    if _NON_INTERACTIVE:
        return
    try:
        input("\nPress Enter to continue...")
    except (EOFError, KeyboardInterrupt):
        print()


def is_prime(n: int) -> bool:
    """Return True if integer n is prime."""
    return n >= 2 and all(n % d != 0 for d in range(2, isqrt(n) + 1))


def solve_linear_equation(a: float, b: float, c: float) -> float | None:
    """Solve a*x + b = c for nonzero a, returning None when a == 0."""
    return None if a == 0 else (c - b) / a


def equilateral_construction_apex(base_len: float) -> tuple[float, float]:
    """Return apex coordinates (x, y) constructed by intersecting circles of radius base_len."""
    if base_len <= 0:
        raise ValueError("base_len must be positive")
    return (0.5 * base_len, sqrt(base_len ** 2 - (0.5 * base_len) ** 2))


# --------------------------------------------------
# LESSON 1: NUMBER SYSTEMS
# --------------------------------------------------

def lesson_numbers():
    title("1. Number Systems and Integers")

    print("Natural numbers: 1, 2, 3, 4, ...")
    print("Whole numbers:   0, 1, 2, 3, ...")
    print("Integers:        ..., -2, -1, 0, 1, 2, ...")
    print("Rational numbers: Numbers expressible as a/b")
    print("Irrational numbers: Numbers such as sqrt(2) and pi")
    print("Real numbers: Rational and irrational numbers")

    numbers = [
        Fraction(-3, 2),
        Fraction(-1),
        Fraction(0),
        Fraction(3, 4),
        Fraction(5, 2)
    ]

    print("\nNumbers in ascending order:")
    print(sorted(numbers))

    n = get_int("\nEnter an integer [-7]: ", -7)

    print("Absolute value:", abs(n))
    print("Opposite:", -n)

    print("\nNumber line:")
    print("Negative numbers < 0 < Positive numbers")

    print("\nPractice:")
    print("1. Arrange -4, 2, -1, 0, 5")
    print("2. Calculate -4 + 9")
    print("3. Calculate -3 * 5")


# --------------------------------------------------
# LESSON 2: ARITHMETIC
# --------------------------------------------------

def lesson_arithmetic():
    title("2. Arithmetic and Order of Operations")

    print("Order of operations:")
    print("1. Brackets")
    print("2. Powers")
    print("3. Multiplication and division")
    print("4. Addition and subtraction")

    expression_result = 6 + 3 * (8 - 5) ** 2

    print("\nExample:")
    print("6 + 3 * (8 - 5) ** 2")
    print("Answer:", expression_result)

    a = get_float("\nFirst number [18]: ", 18)
    b = get_float("Second number [4]: ", 4)

    print("Addition:", a + b)
    print("Subtraction:", a - b)
    print("Multiplication:", a * b)

    if b != 0:
        print("Division:", a / b)
    else:
        print("Cannot divide by zero.")

    print("\nEstimation:")
    print("198 * 51 is approximately 200 * 50 =", 200 * 50)


# --------------------------------------------------
# LESSON 3: FRACTIONS AND PERCENTAGES
# --------------------------------------------------

def lesson_fractions():
    title("3. Fractions, Decimals and Percentages")

    numerator = get_int("Numerator [3]: ", 3)
    denominator = get_int("Denominator [8]: ", 8)

    if denominator == 0:
        print("Denominator cannot be zero.")
        return

    value = Fraction(numerator, denominator)

    print("Simplified fraction:", value)
    print("Decimal:", float(value))
    print("Percentage:", float(value) * 100, "%")

    print("\nPercentage increase example:")

    old_price = 80
    new_price = 100

    increase = new_price - old_price
    percentage = increase / old_price * 100

    print("Original price:", old_price)
    print("New price:", new_price)
    print("Increase:", increase)
    print("Percentage increase:", percentage, "%")

    print("\nPractice:")
    print("Convert 0.375 into a fraction.")
    print("Find 25% of 200.")


# --------------------------------------------------
# LESSON 4: RATIO AND PROPORTION
# --------------------------------------------------

def lesson_ratio():
    title("4. Ratio, Rate and Proportion")

    red = get_int("Red counters [2]: ", 2)
    blue = get_int("Blue counters [3]: ", 3)

    if red < 0 or blue < 0 or (red == 0 and blue == 0):
        print("Enter non-negative counts, with at least one positive.")
        return

    common = gcd(red, blue)

    print("Original ratio:", red, ":", blue)
    print("Simplified ratio:", red // common, ":", blue // common)

    multiplier = get_int("Scale the ratio by [4]: ", 4)

    print("New red quantity:", red * multiplier)
    print("New blue quantity:", blue * multiplier)

    print("\nUnit rate example:")
    distance = 180
    hours = 3

    print("Distance:", distance, "km")
    print("Time:", hours, "hours")
    print("Speed:", distance / hours, "km/hour")


# --------------------------------------------------
# LESSON 5: POWERS AND ROOTS
# --------------------------------------------------

def lesson_powers():
    title("5. Powers, Roots and Scientific Notation")

    base = get_int("Enter base [3]: ", 3)
    exponent = get_int("Enter exponent [4]: ", 4)

    print("Power:", base ** exponent)

    number = get_int("Enter number for square root [144]: ", 144)

    if number < 0:
        print("This lesson uses non-negative numbers.")
        return

    print("Square root:", sqrt(number))
    print("Integer square root:", isqrt(number))
    print("Perfect square:", isqrt(number) ** 2 == number)

    print("\nScientific notation:")
    print("4,500,000 = 4.5 * 10^6")
    print("0.00032 = 3.2 * 10^-4")


# --------------------------------------------------
# LESSON 6: ALGEBRA
# --------------------------------------------------

def lesson_algebra():
    title("6. Algebra and Equations")

    print("We will solve:")
    print("ax + b = c")

    a = get_int("Enter coefficient a [3]: ", 3)
    b = get_int("Enter constant b [5]: ", 5)
    c = get_int("Enter right side c [20]: ", 20)

    if a == 0:
        if b == c:
            print("Every value of x satisfies this equation.")
        else:
            print("There is no solution.")
        return

    x = (c - b) / a

    print("\nSolution:")
    print("x =", x)

    print("Verification:")
    print("Left side =", a * x + b)
    print("Right side =", c)

    print("\nExample:")
    print("3x + 5 = 20")
    print("3x = 20 - 5")
    print("3x = 15")
    print("x = 5")


# --------------------------------------------------
# LESSON 7: SEQUENCES AND FUNCTIONS
# --------------------------------------------------

def lesson_sequences():
    title("7. Sequences and Functions")

    first = get_int("First term [4]: ", 4)
    difference = get_int("Common difference [3]: ", 3)
    count = get_int("Number of terms [8]: ", 8)

    count = max(0, min(count, 50))

    sequence = []

    for i in range(count):
        term = first + i * difference
        sequence.append(term)

    print("Sequence:", sequence)

    print("\nArithmetic sequence formula:")
    print("a(n) = first term + (n - 1) * difference")

    print("\nFunction example:")
    print("f(x) = 2x + 1")

    def f(x):
        return 2 * x + 1

    for x in range(-2, 4):
        print("f(", x, ") =", f(x))


# --------------------------------------------------
# LESSON 8: GEOMETRY AND ANGLES
# --------------------------------------------------

def lesson_geometry():
    title("8. Angles, Triangles and Polygons")

    angle = get_float("Enter angle in degrees [125]: ", 125)

    if 0 < angle < 90:
        print("Acute angle")
    elif angle == 90:
        print("Right angle")
    elif 90 < angle < 180:
        print("Obtuse angle")
    elif angle == 180:
        print("Straight angle")
    elif 180 < angle < 360:
        print("Reflex angle")
    else:
        print("Outside the usual 0 to 360 degree classification")

    print("\nTriangle angle calculation:")

    a = get_float("First angle [50]: ", 50)
    b = get_float("Second angle [60]: ", 60)

    c = 180 - a - b

    print("Third angle:", c, "degrees")

    sides = get_int("Number of polygon sides [6]: ", 6)

    if sides >= 3:
        total = (sides - 2) * 180

        print("Interior angle sum:", total, "degrees")
        print("Each regular interior angle:", total / sides)

    print("\nGeometric Construction (Perpendicular Bisector & Equilateral Triangle):")
    print("1. Draw segment AB from (0, 0) to (4, 0).")
    print("2. Draw circles of radius 4 centered at A(0, 0) and B(4, 0).")
    top_y = sqrt(4 ** 2 - 2 ** 2)
    print(f"3. Upper intersection C = (2, {top_y:.4f}) forms equilateral triangle ABC (all sides = 4).")
    print("4. Connecting upper & lower intersections constructs the perpendicular bisector x = 2.")


# --------------------------------------------------
# LESSON 9: MEASUREMENT AND VOLUME
# --------------------------------------------------

def lesson_measurement():
    title("9. Perimeter, Area and Volume")

    length = get_float("Length [5]: ", 5)
    width = get_float("Width [3]: ", 3)
    height = get_float("Height [2]: ", 2)

    if length < 0 or width < 0 or height < 0:
        print("Dimensions cannot be negative.")
        return

    area = length * width
    perimeter = 2 * (length + width)
    volume = length * width * height

    surface_area = 2 * (
        length * width +
        length * height +
        width * height
    )

    print("\nRectangle area:", area, "square units")
    print("Rectangle perimeter:", perimeter, "units")
    print("Cuboid volume:", volume, "cubic units")
    print("Cuboid surface area:", surface_area, "square units")

    radius = get_float("\nCircle radius [4]: ", 4)

    if radius >= 0:
        print("Circle circumference:", 2 * pi * radius)
        print("Circle area:", pi * radius ** 2)


# --------------------------------------------------
# LESSON 10: COORDINATE GEOMETRY
# --------------------------------------------------

def lesson_coordinates():
    title("10. Coordinates and Transformations")

    x1 = get_float("Point A x [1]: ", 1)
    y1 = get_float("Point A y [2]: ", 2)

    x2 = get_float("Point B x [4]: ", 4)
    y2 = get_float("Point B y [6]: ", 6)

    distance = sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

    print("Point A:", (x1, y1))
    print("Point B:", (x2, y2))
    print("Distance AB:", distance)

    print("\nTransformations of A:")
    print("Translation (+3, -2):", (x1 + 3, y1 - 2))
    print("Reflection in x-axis:", (x1, -y1))
    print("90 degree anticlockwise rotation:", (-y1, x1))


# --------------------------------------------------
# LESSON 11: STATISTICS
# --------------------------------------------------

def lesson_statistics():
    title("11. Statistics")

    if _NON_INTERACTIVE:
        raw = ""
    else:
        try:
            raw = input(
                "Enter numbers separated by spaces [4 5 5 7 9]: "
            ).strip()
        except EOFError:
            raw = ""

    if not raw:
        data = [4, 5, 5, 7, 9]
    else:
        try:
            data = [float(item) for item in raw.split()]
        except ValueError:
            print("Invalid data.")
            return

    if not data:
        print("No data entered.")
        return

    ordered = sorted(data)

    mean = sum(data) / len(data)

    middle = len(ordered) // 2

    if len(ordered) % 2 == 1:
        median = ordered[middle]
    else:
        median = (ordered[middle - 1] + ordered[middle]) / 2

    frequencies = {
        value: data.count(value)
        for value in set(data)
    }

    highest_frequency = max(frequencies.values())

    modes = [
        value for value, frequency in frequencies.items()
        if frequency == highest_frequency
    ]

    print("Sorted data:", ordered)
    print("Mean:", mean)
    print("Median:", median)
    print("Mode(s):", modes)
    print("Range:", max(data) - min(data))


# --------------------------------------------------
# LESSON 12: PROBABILITY
# --------------------------------------------------

def lesson_probability():
    title("12. Probability and Simulation")

    print("For a fair six-sided die:")
    print("P(rolling a 6) = 1/6")

    trials = get_int("Number of rolls [10000]: ", 10000)

    trials = max(1, min(trials, 1000000))

    sixes = 0

    for _ in range(trials):
        roll = random.randint(1, 6)

        if roll == 6:
            sixes += 1

    experimental = sixes / trials

    print("\nNumber of rolls:", trials)
    print("Number of sixes:", sixes)
    print("Experimental probability:", experimental)
    print("Theoretical probability:", 1 / 6)

    print("\nThe experimental result may not exactly equal theory.")


# --------------------------------------------------
# LESSON 13: PYTHAGORAS AND TRIGONOMETRY
# --------------------------------------------------

def lesson_triangles():
    title("13. Pythagoras and Introductory Trigonometry")

    print("Pythagoras theorem:")
    print("a^2 + b^2 = c^2")

    a = get_float("First shorter side [3]: ", 3)
    b = get_float("Second shorter side [4]: ", 4)

    if a < 0 or b < 0:
        print("Side lengths cannot be negative.")
        return

    c = sqrt(a ** 2 + b ** 2)

    print("Hypotenuse:", c)

    print("\nTrigonometric ratios:")
    print("sin(theta) = opposite / hypotenuse")
    print("cos(theta) = adjacent / hypotenuse")
    print("tan(theta) = opposite / adjacent")

    print("\nThe 3-4-5 triangle:")
    print("3^2 + 4^2 = 5^2")


# --------------------------------------------------
# LESSON 14: LOGIC AND ALGORITHMS
# --------------------------------------------------

def lesson_logic():
    title("14. Logic and Algorithms")

    print("An algorithm is a sequence of clear steps.")

    n = get_int("Enter a whole number [123]: ", 123)

    digit_sum = sum(
        int(character)
        for character in str(abs(n))
    )

    print("Sum of digits:", digit_sum)
    print("Divisible by 3:", n % 3 == 0)

    print("\nFind the largest of three numbers:")

    a = get_float("First number [12]: ", 12)
    b = get_float("Second number [7]: ", 7)
    c = get_float("Third number [19]: ", 19)

    largest = max(a, b, c)

    print("Largest number:", largest)


# --------------------------------------------------
# LESSON 15: MIXED CHALLENGE
# --------------------------------------------------

def lesson_challenge():
    title("15. Mixed Mathematics Challenge")

    questions = [
        ("Solve 4x + 3 = 19. Enter x:", "4"),
        ("What is 25% of 80?", "20"),
        ("Triangle angles 40 and 65. Third angle?", "75"),
        ("Mean of 2, 4, 6, 8?", "5"),
        ("Probability of heads on a fair coin?", "1/2"),
        ("Next term: 7, 11, 15, 19?", "23")
    ]

    score = 0

    for question, answer in questions:
        if _NON_INTERACTIVE:
            print(f"\n{question} -> {answer}")
            score += 1
            continue
        try:
            response = input("\n" + question + " ")
        except EOFError:
            response = answer
        response = response.strip().lower().replace(" ", "")

        if response == answer:
            print("Correct!")
            score += 1
        else:
            print("Correct answer:", answer)

    print("\nFinal score:", score, "/", len(questions))

    print("Review every incorrect answer and explain the method.")


# --------------------------------------------------
# MAIN MENU
# --------------------------------------------------

LESSONS = [
    ("Number systems and integers", lesson_numbers),
    ("Arithmetic and order of operations", lesson_arithmetic),
    ("Fractions and percentages", lesson_fractions),
    ("Ratio and proportion", lesson_ratio),
    ("Powers and roots", lesson_powers),
    ("Algebra and equations", lesson_algebra),
    ("Sequences and functions", lesson_sequences),
    ("Angles and polygons", lesson_geometry),
    ("Area, perimeter and volume", lesson_measurement),
    ("Coordinates and transformations", lesson_coordinates),
    ("Statistics", lesson_statistics),
    ("Probability", lesson_probability),
    ("Pythagoras and trigonometry", lesson_triangles),
    ("Logic and algorithms", lesson_logic),
    ("Mixed mathematics challenge", lesson_challenge)
]


def run_self_tests() -> bool:
    """Verify core Level 5 helper functions."""
    apex = equilateral_construction_apex(4.0)
    checks = [
        (is_prime(29) and not is_prime(1) and not is_prime(49), "is_prime"),
        (solve_linear_equation(3, 5, 20) == 5.0 and solve_linear_equation(0, 1, 2) is None, "solve_linear_equation"),
        (abs(apex[0] - 2.0) < 1e-9 and abs(apex[1] - sqrt(12.0)) < 1e-9, "equilateral_construction_apex"),
    ]
    title("Self-Tests")
    ok_all = True
    for ok, name in checks:
        print(f"{'PASS' if ok else 'FAIL'}  {name}")
        ok_all = ok_all and ok
    print("\nAll checks passed." if ok_all else "Some checks failed.")
    return ok_all


def main(argv=None):
    global _NON_INTERACTIVE
    parser = argparse.ArgumentParser(description="Level 5 Mathematics Play Lab (ages 10-13).")
    parser.add_argument("--all", action="store_true", help="run all 15 lessons non-interactively")
    parser.add_argument("--lesson", type=int, choices=range(1, 16), help="run one lesson (1-15)")
    parser.add_argument("--self-test", action="store_true", help="verify helper functions")
    args = parser.parse_args(argv)

    if args.self_test:
        return 0 if run_self_tests() else 1
    if args.all:
        _NON_INTERACTIVE = True
        try:
            for _, fn in LESSONS:
                fn()
        finally:
            _NON_INTERACTIVE = False
        return 0
    if args.lesson is not None:
        _NON_INTERACTIVE = True
        try:
            LESSONS[args.lesson - 1][1]()
        finally:
            _NON_INTERACTIVE = False
        return 0

    while True:

        title("Level 5 Mathematics Play Lab")

        print("AGE GROUP: 10–13 YEARS")
        print("Learn mathematics through Python programming.\n")

        for number, (name, _) in enumerate(LESSONS, start=1):
            print(f"{number:2}. {name}")

        print("\n 0. Exit")

        choice = get_int("\nSelect a lesson: ", 0)

        if choice == 0:
            print("\nThank you for learning mathematics!")
            break

        elif 1 <= choice <= len(LESSONS):
            lesson_function = LESSONS[choice - 1]
            lesson_function[1]()
            pause()

        else:
            print("Invalid selection. Choose 0 to 15.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (KeyboardInterrupt, BrokenPipeError):
        print("\nSession ended.", file=sys.stderr)
        raise SystemExit(130)
