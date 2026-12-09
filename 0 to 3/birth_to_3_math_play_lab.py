"""Birth–3 Years: Mathematical Foundations — Python Play Lab

Purpose
-------
A parent/teacher-facing set of tiny Python demonstrations for early mathematical
ideas: quantity, comparison, shapes, sorting, patterns, space, measurement,
logic, and cause-and-effect.

Important:
- This program is for the adult to explore and use when preparing real-world play.
- A baby or toddler does not need to use a computer or learn to code.
- Use safe, age-appropriate, large objects and supervise play at all times.
- The age bands are approximate; children develop at different rates.

Run:
    python birth_to_3_math_play_lab.py
"""

from typing import Callable, Dict, List


def heading(title: str) -> None:
    print("\n" + "=" * 58)
    print(title)
    print("=" * 58)


def quantity_and_counting() -> None:
    heading("1. QUANTITY AND COUNTING")
    print("Real-life play: Count a few large toys together: one, two, three.")

    toys = ["ball", "cup", "soft block"]
    for number, toy in enumerate(toys, start=1):
        print(f"{number}: {toy}")

    print(f"\nThere are {len(toys)} toys altogether.")
    print("Python idea: a list stores several items; len() counts the items.")


def comparison() -> None:
    heading("2. COMPARISON: BIG / SMALL, MORE / LESS")
    print("Real-life play: Place two safe objects side by side and compare them.")

    blocks = {"blue block": 8, "yellow block": 5}  # illustrative lengths in cm
    for name, length_cm in blocks.items():
        print(f"{name}: {length_cm} cm")

    bigger = max(blocks, key=blocks.get)
    smaller = min(blocks, key=blocks.get)
    print(f"\nThe longer block is the {bigger}.")
    print(f"The shorter block is the {smaller}.")
    print("Python idea: numbers can be compared with >, <, and ==.")


def shapes() -> None:
    heading("3. SHAPES AND GEOMETRY")
    print("Real-life play: Find familiar shapes on toys, books, and household objects.")

    shape_features = {
        "circle": "curved edge; no corners",
        "square": "four equal sides; four corners",
        "triangle": "three sides; three corners",
    }
    for shape, description in shape_features.items():
        print(f"{shape.title()}: {description}")

    print("\nPython idea: a dictionary connects each shape to its features.")


def sorting_and_classification() -> None:
    heading("4. SORTING AND CLASSIFICATION")
    print("Real-life play: Group a few large toys by colour or type.")

    toys = [
        {"name": "red ball", "colour": "red"},
        {"name": "blue cup", "colour": "blue"},
        {"name": "red car", "colour": "red"},
        {"name": "blue block", "colour": "blue"},
    ]

    groups: Dict[str, List[str]] = {}
    for toy in toys:
        colour = toy["colour"]
        groups.setdefault(colour, []).append(toy["name"])

    for colour, items in groups.items():
        print(f"{colour.title()} group: {', '.join(items)}")

    print("Python idea: a loop examines each item; a dictionary groups items by a key.")


def patterns() -> None:
    heading("5. PATTERNS AND SEQUENCES")
    print("Real-life play: Make a simple repeated pattern with large blocks.")

    pattern = ["red", "blue"]
    sequence = [pattern[index % len(pattern)] for index in range(8)]
    print("Pattern: red, blue, red, blue ...")
    print("Sequence:", " - ".join(sequence))
    print("\nAsk together: What colour might come next?")
    print("Python idea: the modulo operator (%) repeats a cycle.")


def space_and_position() -> None:
    heading("6. SPACE AND POSITION")
    print("Real-life play: Use a soft toy and a box. Explore in, out, beside, and under.")

    positions = {
        "in": "The toy is inside the box.",
        "out": "The toy is outside the box.",
        "beside": "The toy is next to the box.",
        "under": "The toy is below the box.",
    }
    for word, example in positions.items():
        print(f"{word.title()}: {example}")

    print("Python idea: words can be used as labels for different states or positions.")


def measurement() -> None:
    heading("7. EARLY MEASUREMENT")
    print("Real-life play: Compare two ribbons or two large blocks. Use a ruler only with adult help.")

    objects = {"short ribbon": 10, "long ribbon": 18}  # illustrative cm values
    for name, length_cm in objects.items():
        print(f"{name}: {length_cm} cm")

    difference = abs(objects["long ribbon"] - objects["short ribbon"])
    print(f"The difference in length is {difference} cm.")
    print("Python idea: subtraction measures the difference between two values.")


def early_logic() -> None:
    heading("8. EARLY LOGIC AND REASONING")
    print("Real-life play: Offer simple choices: 'Does this big block fit in this small cup?'")

    big_block = 9
    cup_opening = 5
    fits = big_block <= cup_opening

    print(f"Block width: {big_block} units")
    print(f"Cup opening: {cup_opening} units")
    print("Does it fit?", "Yes" if fits else "No")
    print("Python idea: an if/else statement makes a decision from a condition.")


def cause_and_effect() -> None:
    heading("9. CAUSE AND EFFECT")
    print("Real-life play: Let a child safely roll a soft ball on a clear, flat surface.")

    def roll_ball(push_strength: int) -> str:
        if push_strength <= 0:
            return "The ball stays still."
        if push_strength < 4:
            return "The ball rolls a short distance."
        return "The ball rolls farther."

    for strength in (0, 2, 6):
        print(f"Push level {strength}: {roll_ball(strength)}")

    print("Python idea: changing an input can change the result (cause and effect).")


def approximate_age_path() -> None:
    heading("10. APPROXIMATE LEARNING PATH")
    stages = [
        (
            "0–1 year",
            "Notice familiar objects, movement, sounds, and simple differences.",
            "Play peekaboo; let the baby safely explore large, varied textures and toys.",
        ),
        (
            "1–2 years",
            "Explore in/out, big/small, one/many, and simple sorting through play.",
            "Put large toys in and out of a container; compare two safe objects.",
        ),
        (
            "2–3 years",
            "Explore simple counting words, shapes, matching, and repeated patterns.",
            "Count a few large toys; match shapes; make a two-colour block pattern.",
        ),
    ]

    for age, focus, activity in stages:
        print(f"\n{age}")
        print(f"  Mathematical focus: {focus}")
        print(f"  Play idea: {activity}")


def show_all() -> None:
    activities: List[Callable[[], None]] = [
        quantity_and_counting,
        comparison,
        shapes,
        sorting_and_classification,
        patterns,
        space_and_position,
        measurement,
        early_logic,
        cause_and_effect,
        approximate_age_path,
    ]
    for activity in activities:
        activity()


def main() -> None:
    menu = {
        "1": quantity_and_counting,
        "2": comparison,
        "3": shapes,
        "4": sorting_and_classification,
        "5": patterns,
        "6": space_and_position,
        "7": measurement,
        "8": early_logic,
        "9": cause_and_effect,
        "10": approximate_age_path,
        "A": show_all,
    }

    while True:
        print("\nBIRTH–3 YEARS: MATHEMATICAL FOUNDATIONS — PYTHON PLAY LAB")
        print("Choose a topic:")
        print(" 1. Quantity and counting")
        print(" 2. Big/small and more/less")
        print(" 3. Shapes")
        print(" 4. Sorting and grouping")
        print(" 5. Patterns")
        print(" 6. Space and position")
        print(" 7. Measurement")
        print(" 8. Early logic")
        print(" 9. Cause and effect")
        print("10. Approximate age path")
        print(" A. Run all demonstrations")
        print(" Q. Quit")

        choice = input("Enter your choice: ").strip().upper()
        if choice == "Q":
            print("Keep exploring through safe, playful, real-world activities!")
            break
        activity = menu.get(choice)
        if activity is None:
            print("Please choose 1–10, A, or Q.")
        else:
            activity()


if __name__ == "__main__":
    main()
