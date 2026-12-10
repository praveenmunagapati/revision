#!/usr/bin/env python3
"""LEVEL 1: BIRTH–3 YEARS — MATHEMATICAL FOUNDATIONS PLAY LAB.

Purpose
-------
A parent/caregiver/teacher-facing Python exploration tool connecting early
sensory play—quantity, comparison, shapes, sorting, patterns, space, early
measurement, logic, and cause-and-effect—to simple computational ideas.

Important:
- This program is for the adult preparing real-world play.
- A baby or toddler does not need to use a computer or learn to code.
- Always use safe, large, age-appropriate objects and supervise all play.
- Developmental bands are approximate guides, not fixed milestones.

Run:
    python birth_to_3_math_play_lab.py            # interactive menu
    python birth_to_3_math_play_lab.py --all      # print all 10 demos
    python birth_to_3_math_play_lab.py --lesson 1 # print one demo (1-10)
    python birth_to_3_math_play_lab.py --self-test
"""

from __future__ import annotations

import argparse
import sys
from typing import Any, Callable, Sequence


TITLE = "LEVEL 1 | BIRTH–3 YEARS: MATHEMATICAL FOUNDATIONS PLAY LAB"
DIVIDER = "=" * 68


def heading(title: str) -> None:
    """Print a section banner."""
    print(f"\n{DIVIDER}\n{title}\n{DIVIDER}")


def play_note(real_life: str, ask: str, python_link: str) -> None:
    """Print consistent caregiver and Python connection prompts."""
    print(f"REAL-LIFE PLAY:    {real_life}")
    print(f"TALK TOGETHER:     {ask}")
    print(f"PYTHON IDEA:       {python_link}")


# ---------------------------------------------------------------------------
# IMPORTABLE HELPERS & SELF-TEST TARGETS
# ---------------------------------------------------------------------------


def count_items(items: Sequence[Any]) -> int:
    """Count items in a playful collection."""
    return len(items)


def compare_lengths(lengths_cm: dict[str, int]) -> tuple[str, str, int]:
    """Return (longest_name, shortest_name, difference_cm)."""
    if not lengths_cm:
        raise ValueError("Need at least one object")
    longest = max(lengths_cm, key=lambda k: lengths_cm[k])
    shortest = min(lengths_cm, key=lambda k: lengths_cm[k])
    return longest, shortest, lengths_cm[longest] - lengths_cm[shortest]


def sort_by_key(items: Sequence[dict[str, str]], key: str) -> dict[str, list[str]]:
    """Group toy dictionaries by a given attribute such as colour, shape, or size."""
    groups: dict[str, list[str]] = {}
    for item in items:
        groups.setdefault(item[key], []).append(item["name"])
    return groups


def extend_pattern(unit: Sequence[str], length: int) -> list[str]:
    """Repeat a pattern unit (such as AB or AAB) up to `length` items."""
    if not unit or length < 0:
        raise ValueError("Require non-empty pattern unit and non-negative length")
    return [unit[i % len(unit)] for i in range(length)]


def fits_inside(object_width: float, opening_width: float) -> bool:
    """Return True if an object fits through a container opening."""
    return object_width <= opening_width


# ---------------------------------------------------------------------------
# 10 DETAILED DEMONSTRATIONS
# ---------------------------------------------------------------------------


def quantity_and_counting() -> None:
    heading("1. QUANTITY AND COUNTING (ONE, TWO, MANY)")
    play_note(
        "Touch one large, soft toy at a time while counting aloud: 'one, two, three'.",
        "'How many soft toys are on the blanket? Let's count again after moving them!'",
        "Lists store ordered items; enumerate() pairs each toy with 1, 2, 3...; len() stays identical when rearranged.",
    )

    toys = ["soft ball", "stacking cup", "foam block"]
    print("\nExample A — One-to-one counting:")
    for number, toy in enumerate(toys, start=1):
        print(f"  {number}: {toy}")
    print(f"Total: {count_items(toys)} toys.")

    rearranged = ["foam block", "soft ball", "stacking cup"]
    print("\nExample B — Order irrelevance (move the toys, same total):")
    print("  Original:", toys, "-> count =", count_items(toys))
    print("  Moved:   ", rearranged, "-> count =", count_items(rearranged))

    print("\nExample C — One, two, many (dot patterns):")
    for label, dots in [("One", "*"), ("Two", "*  *"), ("Three", "*  *  *"), ("Many", "*  *  *  *  *  *")]:
        print(f"  {label:5s} -> {dots}")


def comparison() -> None:
    heading("2. COMPARISON: BIG / SMALL, LONG / SHORT, MORE / LESS")
    play_note(
        "Place two large blocks or two snack bowls side by side and compare one attribute at a time.",
        "'Which bowl has more apple slices? Which tower is taller?'",
        "Dictionaries map names to sizes; >, <, == and max()/min() compare quantities.",
    )

    blocks = {"tall blue tower": 14, "medium green tower": 9, "short yellow tower": 5}
    print("\nExample A — Visual tower heights (cm):")
    for name, height_cm in blocks.items():
        print(f"  {name:18s} | {'#' * height_cm} ({height_cm} cm)")
    longest, shortest, diff = compare_lengths(blocks)
    print(f"  Tallest: {longest} | Shortest: {shortest} | Difference: {diff} cm")

    bowl_a = ["apple", "apple", "apple", "apple"]
    bowl_b = ["apple", "apple"]
    print(f"\nExample B — More vs. fewer: Bowl A ({len(bowl_a)}) > Bowl B ({len(bowl_b)}) -> {len(bowl_a) > len(bowl_b)}")


def shapes() -> None:
    heading("3. SHAPES AND FAMILIAR OBJECTS")
    play_note(
        "Trace around a round lid, square cushion, or triangular block together.",
        "'Can you feel the curved edge of the ball? Let's count the corners on this square!'",
        "Dictionaries attach descriptive properties to shape names.",
    )

    shape_features = {
        "circle": ("0 corners, smooth curved edge", "ball, clock, bowl rim"),
        "square": ("4 equal sides, 4 corners", "cushion, wooden cube face"),
        "triangle": ("3 straight sides, 3 corners", "roof block, folded napkin"),
        "rectangle": ("2 long sides, 2 short sides, 4 corners", "picture book, door"),
    }
    for shape, (desc, examples) in shape_features.items():
        print(f"  {shape.title():10s}: {desc}  (e.g. {examples})")


def sorting_and_classification() -> None:
    heading("4. SORTING AND CLASSIFICATION")
    play_note(
        "Offer two large baskets and group toys first by colour, then by kind of toy.",
        "'Let's put all the red toys in this basket! Now let's group all the balls together.'",
        "One dataset can be grouped dynamically by different dictionary keys.",
    )

    toys = [
        {"name": "red ball", "colour": "red", "kind": "ball", "size": "big"},
        {"name": "blue cup", "colour": "blue", "kind": "cup", "size": "small"},
        {"name": "red car", "colour": "red", "kind": "car", "size": "small"},
        {"name": "blue ball", "colour": "blue", "kind": "ball", "size": "big"},
    ]

    for rule in ("colour", "kind", "size"):
        print(f"\nSort by {rule}:")
        for group_name, items in sort_by_key(toys, rule).items():
            print(f"  {group_name.title():6s}: {', '.join(items)}")


def patterns() -> None:
    heading("5. PATTERNS IN SOUNDS, COLOURS, AND MOVEMENTS")
    play_note(
        "Clap-tap-clap-tap during songs or line up large red and blue blocks in an AB pattern.",
        "'Red, blue, red, blue... what colour block comes next?'",
        "Modulo indexing `unit[i % len(unit)]` repeats any cycle infinitely.",
    )

    examples = [
        ("AB colour blocks", ["red", "blue"], 8),
        ("Sound rhythm", ["clap", "tap"], 6),
        ("AAB block train", ["big", "big", "small"], 9),
        ("Movement dance", ["jump", "spin", "wave"], 6),
    ]
    for title, unit, length in examples:
        seq = extend_pattern(unit, length)
        print(f"  {title:18s}: {' - '.join(seq)}")


def space_and_position() -> None:
    heading("6. SPACE AND POSITION (IN, OUT, ABOVE, BELOW, NEAR, FAR)")
    play_note(
        "Play peekaboo with a soft teddy and an open cardboard box.",
        "'Where is Teddy? Inside the box, behind the box, or sitting on top?'",
        "Spatial states map cleanly to descriptive labels.",
    )

    print(
        "\n  [Teddy ABOVE]   o\n"
        "                +-----+\n"
        "  [INSIDE box]  |  o  |   o  [BESIDE box]\n"
        "                +-----+\n"
        "  [Teddy BELOW]    o"
    )
    positions = {
        "inside": "Teddy is inside the box.",
        "outside": "Teddy is outside the box.",
        "above": "Teddy is lifted above the box.",
        "below": "Teddy is hiding under the chair.",
        "near": "The ball rolled near your foot.",
        "far": "The ball rolled far across the rug.",
    }
    for word, sentence in positions.items():
        print(f"  {word.title():8s}: {sentence}")


def measurement() -> None:
    heading("7. EARLY MEASUREMENT (LENGTH, CAPACITY, WEIGHT)")
    play_note(
        "Compare two scarves/ribbons end-to-end, or pour water/sand between cups during bath play.",
        "'Which ribbon is longer? How many small cups fill the big jug?'",
        "Subtraction measures difference; unit counts measure capacity.",
    )

    ribbons = {"short ribbon": 10, "medium ribbon": 15, "long ribbon": 22}
    print("\nExample A — Ribbon lengths:")
    for name, cm in ribbons.items():
        print(f"  {name:14s}: {'=' * cm} ({cm} cm)")
    longest, shortest, diff = compare_lengths(ribbons)
    print(f"  The {longest} is {diff} cm longer than the {shortest}.")

    small_cup_ml, large_jug_ml = 100, 300
    print(f"\nExample B — Bath cup pours: {large_jug_ml // small_cup_ml} small cups fill the large jug.")


def early_logic() -> None:
    heading("8. EARLY LOGIC AND MATCHING")
    play_note(
        "Test safe containers: try placing a large foam block into a small cup and a wide basket.",
        "'Does this big block fit inside the little cup? Why not? What about the wide basket?'",
        "Boolean comparisons `width <= opening` and if/else model physical fit rules.",
    )

    items = [("small peg", 3), ("medium cube", 6), ("giant block", 11)]
    containers = [("cup", 5), ("bucket", 8), ("toy bin", 15)]
    for item_name, w in items:
        results = [f"{c_name} ({'fits' if fits_inside(w, cw) else 'too small'})" for c_name, cw in containers]
        print(f"  {item_name:12s} (w={w:2d}) -> " + ", ".join(results))


def cause_and_effect() -> None:
    heading("9. CAUSE AND EFFECT (ADD, REMOVE, PUSH, STACK)")
    play_note(
        "Roll a soft ball gently vs. firmly; stack 2 blocks vs. 5 blocks; add or take away a cracker.",
        "'What happens when we roll gently? What happens when we eat one apple slice?'",
        "Functions map inputs (push strength or action) to observable outcomes.",
    )

    def roll_ball(push_strength: int) -> str:
        if push_strength <= 0:
            return "The ball stays still."
        if push_strength < 4:
            return "The ball rolls a short distance."
        return "The ball rolls farther across the floor."

    print("\nExample A — Ball roll:")
    for strength in (0, 2, 6):
        print(f"  Push {strength}: {roll_ball(strength)}")

    print("\nExample B — Adding & removing crackers on a plate:")
    plate = ["cracker-1", "cracker-2"]
    print("  Start:", len(plate), "crackers")
    plate.append("cracker-3")
    print("  Add 1:", len(plate), "crackers")
    plate.pop()
    print("  Eat 1:", len(plate), "crackers")


def approximate_age_path() -> None:
    heading("10. APPROXIMATE LEARNING PATH (0–3 YEARS)")
    stages = [
        ("0–1 year", "Notice familiar faces, objects, sounds, and motion.", "Play peekaboo; shake rattles in steady rhythms."),
        ("1–2 years", "Explore in/out, big/small, one/many, and container play.", "Drop large balls in/out of a basket; stack 3–4 soft cubes."),
        ("2–3 years", "Count 1–3+ objects, match shapes, sort colours, copy AB patterns.", "Set 1 spoon per plate; build red-blue-red-blue block trains."),
    ]
    for age, focus, activity in stages:
        print(f"\n{age}\n  Focus:     {focus}\n  Play idea: {activity}")


def lesson_catalog() -> list[tuple[str, Callable[[], None]]]:
    return [
        ("Quantity and counting", quantity_and_counting),
        ("Comparison: big/small, more/less", comparison),
        ("Shapes and familiar objects", shapes),
        ("Sorting and classification", sorting_and_classification),
        ("Patterns in sounds and blocks", patterns),
        ("Space and position", space_and_position),
        ("Early measurement", measurement),
        ("Early logic and fit", early_logic),
        ("Cause and effect", cause_and_effect),
        ("Approximate age path (0–3)", approximate_age_path),
    ]


def show_all() -> None:
    """Run all 10 Birth–3 demonstrations."""
    for _, activity in lesson_catalog():
        activity()


def run_self_tests() -> bool:
    """Verify core Birth–3 helper functions."""
    checks = [
        (count_items(["a", "b", "c"]) == 3, "count_items"),
        (compare_lengths({"a": 2, "b": 5}) == ("b", "a", 3), "compare_lengths"),
        (sort_by_key([{"name": "ball", "colour": "red"}], "colour") == {"red": ["ball"]}, "sort_by_key"),
        (extend_pattern(["red", "blue"], 5) == ["red", "blue", "red", "blue", "red"], "extend_pattern"),
        (fits_inside(4, 5) and not fits_inside(6, 5), "fits_inside"),
    ]
    heading("SELF-TESTS")
    passed_all = True
    for ok, name in checks:
        print(f"{'PASS' if ok else 'FAIL'}  {name}")
        passed_all = passed_all and ok
    print("\nAll checks passed." if passed_all else "Some checks failed.")
    return passed_all


def interactive_menu() -> None:
    """Run the interactive terminal menu."""
    catalog = lesson_catalog()
    menu = {str(idx): fn for idx, (_, fn) in enumerate(catalog, start=1)}
    menu["A"] = show_all
    while True:
        print(f"\n{TITLE}")
        print("Choose a topic (for adult play preparation):")
        for idx, (name, _) in enumerate(catalog, start=1):
            print(f"{idx:2}. {name}")
        print(" A. Run all demonstrations")
        print(" Q. Quit")

        try:
            choice = input("Enter your choice: ").strip().upper()
        except EOFError:
            break
        if choice == "Q":
            print("Keep exploring through safe, playful, real-world activities!")
            break
        activity = menu.get(choice)
        if activity is None:
            print("Please choose 1–10, A, or Q.")
        else:
            activity()


def main(argv: Sequence[str] | None = None) -> int:
    """Entry point supporting CLI flags and interactive exploration."""
    parser = argparse.ArgumentParser(
        description="Adult-guided Birth–3 mathematical foundations play lab (standard library only)."
    )
    parser.add_argument("--all", action="store_true", help="print all demonstrations")
    parser.add_argument("--lesson", type=int, choices=range(1, 11), help="run one demonstration (1-10)")
    parser.add_argument("--self-test", action="store_true", help="verify helper functions")
    args = parser.parse_args(argv)

    if args.self_test:
        return 0 if run_self_tests() else 1
    if args.all:
        show_all()
        return 0
    if args.lesson is not None:
        lesson_catalog()[args.lesson - 1][1]()
        return 0
    interactive_menu()
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (KeyboardInterrupt, BrokenPipeError):
        print("\nSession ended.", file=sys.stderr)
        raise SystemExit(130)
