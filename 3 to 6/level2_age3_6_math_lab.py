#!/usr/bin/env python3
"""LEVEL 2 MATHEMATICS PLAY LAB (AGES 3-6)

A parent/teacher-guided, standard-library-only Python program.

The program connects play-based early mathematics to beginner Python ideas:
1. Number sense and counting
2. Comparing quantities and attributes
3. Sorting and classification
4. 2D and 3D shapes
5. Repeating and growing patterns
6. Early addition and subtraction
7. Informal measurement
8. Position and spatial language
9. Sequencing and early time concepts
10. Simple data collection and representation

IMPORTANT:
- This is an adult preparation / exploration tool, not a screen task for toddlers.
- Children should learn with real objects, movement, talk, stories and supervised play.
- Age ranges are approximate. Follow the child's interest and development.
- No external Python packages are required. Turtle graphics are optional.

Run:
    python level2_age3_6_math_lab.py          # interactive menu
    python level2_age3_6_math_lab.py --all    # show all lesson demonstrations
    python level2_age3_6_math_lab.py --lesson 1
    python level2_age3_6_math_lab.py --turtle # optional shape drawing window
    python level2_age3_6_math_lab.py --self-test
"""

from __future__ import annotations

import argparse
import random
import sys
from collections import Counter
from typing import Any, Iterable, Sequence


TITLE = "LEVEL 2 | MATHEMATICS PLAY LAB | AGES 3-6"
DIVIDER = "=" * 76


def heading(title: str) -> None:
    print("\n" + DIVIDER)
    print(title)
    print(DIVIDER)


def explain(concept: str, child_activity: str, adult_prompt: str, python_link: str) -> None:
    print(f"\nMATHEMATICAL IDEA: {concept}")
    print(f"PLAY ACTIVITY:      {child_activity}")
    print(f"ASK THE CHILD:      {adult_prompt}")
    print(f"PYTHON CONNECTION:  {python_link}")


def wait_for_enter() -> None:
    try:
        input("\nPress Enter to return to the lesson menu...")
    except (EOFError, KeyboardInterrupt):
        print()


def safe_int(prompt: str, minimum: int | None = None, maximum: int | None = None) -> int:
    """Read an integer safely, applying optional inclusive bounds."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Please enter a whole number, such as 3 or 8.")
            continue
        if minimum is not None and value < minimum:
            print(f"Please enter {minimum} or more.")
            continue
        if maximum is not None and value > maximum:
            print(f"Please enter {maximum} or less.")
            continue
        return value


def safe_choice(prompt: str, choices: Sequence[str]) -> str:
    """Read a case-insensitive choice from a known list."""
    allowed = {choice.lower(): choice for choice in choices}
    while True:
        raw = input(prompt).strip().lower()
        if raw in allowed:
            return allowed[raw]
        print("Choose one of: " + ", ".join(choices))


# ---------------------------------------------------------------------------
# LESSON 1: NUMBER SENSE AND COUNTING
# ---------------------------------------------------------------------------


def count_objects(objects: Sequence[Any]) -> int:
    """Return how many objects are in a collection."""
    return len(objects)


def count_with_labels(objects: Sequence[str]) -> list[tuple[int, str]]:
    """Pair each object with its counting word / position number."""
    return list(enumerate(objects, start=1))


def show_dice_patterns() -> None:
    """Show simple dot patterns for quick quantity recognition (subitizing)."""
    dice = {
        1: ["●"],
        2: ["●     ●"],
        3: ["●     ●", "   ●"],
        4: ["●     ●", "●     ●"],
        5: ["●     ●", "   ●", "●     ●"],
        6: ["●     ●", "●     ●", "●     ●"],
    }
    print("\nQUICK-LOOK DOT CARDS")
    for amount, rows in dice.items():
        print(f"\n{amount}")
        for row in rows:
            print("  " + row)


def lesson_1(demo: bool = False) -> None:
    heading("1. NUMBER SENSE AND COUNTING")
    explain(
        "Recognise small quantities, count objects one at a time, and understand that the last number said tells how many objects are in the whole group.",
        "Place 1-10 safe objects on a table. Touch or move each object once while counting aloud. Count the same objects in a different arrangement.",
        "How many are there altogether? Can we count them again without missing one or counting one twice?",
        "Python lists, enumerate(), len(), range(), and integers.",
    )
    toys = ["ball", "block", "cup", "car", "teddy"]
    print("\nEXAMPLE: Count five pretend toys")
    for number, toy in count_with_labels(toys):
        print(f"{number}. {toy}")
    print("Total toys:", count_objects(toys))

    fruit = ["apple", "banana", "apple", "orange", "apple"]
    print("\nEXAMPLE: Count a collection")
    print("Fruit:", fruit)
    print("Number of fruit:", len(fruit))
    print("Apples:", fruit.count("apple"))

    print("\n1-100 NUMBER CHART (tens and counting recognition)")
    for row_start in range(1, 101, 10):
        print("  " + " ".join(f"{n:3d}" for n in range(row_start, row_start + 10)))

    show_dice_patterns()
    print("\nPRACTICE IDEAS")
    print("- Count 3 spoons, 4 socks, or 5 blocks during everyday routines.")
    print("- Ask the child to give you exactly 2 blocks (one-to-one matching).")
    print("- Show 1-3 objects briefly, hide them, and ask how many were seen.")
    print("- After counting, ask: 'So how many are there?' to build cardinality.")
    if not demo:
        print("\nTRY A COUNTING CHALLENGE")
        amount = safe_int("How many pretend objects should we place in the basket? (1-20): ", 1, 20)
        basket = [f"object-{i}" for i in range(1, amount + 1)]
        print("Basket:", " | ".join(basket))
        print("Count them aloud, then check with Python:", len(basket))


# ---------------------------------------------------------------------------
# LESSON 2: COMPARISON
# ---------------------------------------------------------------------------


def compare_groups(group_a: Sequence[Any], group_b: Sequence[Any]) -> str:
    """Compare two groups by their number of items."""
    a, b = len(group_a), len(group_b)
    if a > b:
        return "Group A has more."
    if a < b:
        return "Group B has more."
    return "Both groups have the same number."


def compare_number_words(a: int, b: int) -> str:
    if a > b:
        return f"{a} is greater than {b}."
    if a < b:
        return f"{a} is less than {b}."
    return f"{a} is equal to {b}."


def lesson_2(demo: bool = False) -> None:
    heading("2. COMPARISON: MORE, LESS, SAME, BIG, SMALL, LONG, SHORT")
    explain(
        "Compare one attribute at a time: quantity, height, length, size, or weight. 'More' and 'bigger' do not mean the same thing.",
        "Make two plates of blocks. Match one block from each plate. Notice which plate has extra blocks. Compare two ribbons or two boxes.",
        "Which has more? Are they the same? Which ribbon is longer? Which object feels heavier?",
        "len(), comparison operators (>, <, ==), and if/elif/else.",
    )
    red_bowl = ["apple", "apple", "apple", "apple"]
    yellow_bowl = ["apple", "apple", "apple"]
    print("\nQUANTITY COMPARISON")
    print("Red bowl:", len(red_bowl), "apples")
    print("Yellow bowl:", len(yellow_bowl), "apples")
    print(compare_groups(red_bowl, yellow_bowl))

    pairs = [(2, 5), (4, 4), (7, 3)]
    print("\nNUMBER COMPARISON")
    for first, second in pairs:
        print(compare_number_words(first, second))

    ribbon_a_cm, ribbon_b_cm = 12, 9
    print("\nMEASURING TWO RIBBONS (pretend lengths in centimetres)")
    print(f"Ribbon A: {ribbon_a_cm} cm; Ribbon B: {ribbon_b_cm} cm")
    print("Ribbon A is longer by", ribbon_a_cm - ribbon_b_cm, "cm.")

    print("\nIMPORTANT LANGUAGE")
    print("- more / fewer / same number")
    print("- bigger / smaller; taller / shorter; longer / shorter")
    print("- heavier / lighter (compare safely, with adult help)")
    print("- compare one feature at a time")
    if not demo:
        a = safe_int("Enter number of blocks in Group A (0-20): ", 0, 20)
        b = safe_int("Enter number of blocks in Group B (0-20): ", 0, 20)
        print(compare_number_words(a, b))


# ---------------------------------------------------------------------------
# LESSON 3: SORTING AND CLASSIFICATION
# ---------------------------------------------------------------------------

OBJECTS: list[dict[str, str]] = [
    {"name": "red ball", "color": "red", "shape": "circle", "kind": "toy"},
    {"name": "blue ball", "color": "blue", "shape": "circle", "kind": "toy"},
    {"name": "red block", "color": "red", "shape": "square", "kind": "block"},
    {"name": "yellow block", "color": "yellow", "shape": "square", "kind": "block"},
    {"name": "green triangle", "color": "green", "shape": "triangle", "kind": "shape card"},
    {"name": "blue car", "color": "blue", "shape": "rectangle", "kind": "toy"},
]


def group_by(objects: Iterable[dict[str, str]], key: str) -> dict[str, list[str]]:
    """Group object names by a chosen property such as color or shape."""
    groups: dict[str, list[str]] = {}
    for item in objects:
        value = item.get(key, "unknown")
        groups.setdefault(value, []).append(item["name"])
    return groups


def print_groups(groups: dict[str, list[str]]) -> None:
    for category, names in sorted(groups.items()):
        print(f"{category.title():<12}: {', '.join(names)} ({len(names)} item(s))")


def lesson_3(demo: bool = False) -> None:
    heading("3. SORTING AND CLASSIFICATION")
    explain(
        "Notice properties and make groups. One object can belong to different groups depending on the rule: a red block is red by colour and square by shape.",
        "Sort safe household objects by colour, shape, use, or size. Change the rule and sort the same objects again.",
        "What is the same about these objects? What is different? Can you find another way to sort them?",
        "Lists of dictionaries, dictionary keys, loops, and setdefault().",
    )
    print("\nSORT BY COLOUR")
    print_groups(group_by(OBJECTS, "color"))
    print("\nSORT BY SHAPE")
    print_groups(group_by(OBJECTS, "shape"))
    print("\nSORT BY KIND")
    print_groups(group_by(OBJECTS, "kind"))
    print("\nTHINKING CHALLENGE")
    print("The blue ball and blue car are both blue, but they have different shapes and uses.")
    print("Ask the child to explain the sorting rule rather than only putting objects into piles.")
    if not demo:
        key = safe_choice("Choose a sorting rule (color/shape/kind): ", ["color", "shape", "kind"])
        print(f"\nYour objects sorted by {key}:")
        print_groups(group_by(OBJECTS, key))


# ---------------------------------------------------------------------------
# LESSON 4: SHAPES AND GEOMETRY
# ---------------------------------------------------------------------------

SHAPES_2D: dict[str, dict[str, Any]] = {
    "circle": {"flat_sides": 0, "corners": 0, "clue": "round; no straight sides or corners"},
    "triangle": {"flat_sides": 3, "corners": 3, "clue": "3 straight sides and 3 corners"},
    "square": {"flat_sides": 4, "corners": 4, "clue": "4 equal sides and 4 corners"},
    "rectangle": {"flat_sides": 4, "corners": 4, "clue": "4 sides; opposite sides are equal"},
}

SHAPES_3D: dict[str, str] = {
    "sphere": "like a ball; can roll in many directions",
    "cube": "like a dice or cube block; flat square faces",
    "cylinder": "like a can; two flat circular ends and one curved surface",
    "cone": "like an ice-cream cone; one circular base and one point",
}


def lesson_4(demo: bool = False) -> None:
    heading("4. SHAPES: 2D AND 3D")
    explain(
        "Recognise and describe shapes by their features. A 2D shape is flat; a 3D object has depth and can be held or explored from different sides.",
        "Find circles on plates, rectangles on doors, spheres in balls, cylinders in cans, and cubes in blocks. Trace outlines with a finger.",
        "How many corners can you find? Does it roll? Does it have a flat face?",
        "Dictionaries describe shape properties; optional turtle graphics can draw flat shapes.",
    )
    print("\n2D SHAPES")
    for name, facts in SHAPES_2D.items():
        print(f"{name.title():<10} | sides: {facts['flat_sides']} | corners: {facts['corners']} | {facts['clue']}")
    print("\n3D SHAPES")
    for name, clue in SHAPES_3D.items():
        print(f"{name.title():<10} | {clue}")
    print("\nLOOK AROUND THE ROOM")
    print("- Circle: clock face, plate, wheel")
    print("- Rectangle: book cover, door, phone screen")
    print("- Sphere: ball, orange")
    print("- Cylinder: tin can, some cups")
    print("- Cube: toy block, dice")
    print("\nCAUTION: Use large, non-chokable objects and supervise exploration.")
    if not demo:
        print("\nOPTIONAL TURTLE DRAWING: run this program with --turtle")
        print("The turtle window draws a circle, square and triangle for adult-led discussion.")


def draw_shapes_with_turtle() -> None:
    """Open a simple drawing window; requires a desktop Python installation."""
    try:
        import turtle
    except Exception as exc:  # pragma: no cover - platform-dependent
        print("Turtle graphics are unavailable in this Python installation:", exc)
        return
    screen = turtle.Screen()
    screen.title("Shapes: circle, square and triangle")
    pen = turtle.Turtle()
    pen.pensize(4)
    pen.speed(3)
    # Circle
    pen.penup()
    pen.goto(-220, 0)
    pen.pendown()
    pen.circle(55)
    pen.penup()
    pen.goto(-220, -95)
    pen.write("CIRCLE", align="center", font=("Arial", 14, "bold"))
    # Square
    pen.goto(-30, 0)
    pen.setheading(0)
    pen.pendown()
    for _ in range(4):
        pen.forward(100)
        pen.left(90)
    pen.penup()
    pen.goto(20, -95)
    pen.write("SQUARE", align="center", font=("Arial", 14, "bold"))
    # Triangle
    pen.goto(210, 0)
    pen.setheading(0)
    pen.pendown()
    for _ in range(3):
        pen.forward(110)
        pen.left(120)
    pen.penup()
    pen.goto(265, -95)
    pen.write("TRIANGLE", align="center", font=("Arial", 14, "bold"))
    pen.hideturtle()
    screen.mainloop()


# ---------------------------------------------------------------------------
# LESSON 5: PATTERNS
# ---------------------------------------------------------------------------


def repeat_pattern(unit: Sequence[str], repetitions: int) -> list[str]:
    """Repeat a small pattern unit a chosen number of times."""
    if not unit:
        raise ValueError("The pattern unit cannot be empty.")
    if repetitions < 0:
        raise ValueError("Repetitions cannot be negative.")
    return list(unit) * repetitions


def next_in_repeating_pattern(unit: Sequence[str], current_length: int) -> str:
    """Return the next item in a repeating pattern of a known unit."""
    if not unit:
        raise ValueError("The pattern unit cannot be empty.")
    return unit[current_length % len(unit)]


def lesson_5(demo: bool = False) -> None:
    heading("5. PATTERNS: NOTICE, COPY, CONTINUE, CREATE")
    explain(
        "A pattern follows a rule. Children can copy, continue, and eventually create repeating or growing patterns.",
        "Make a line of large blocks, claps and stamps, or coloured paper shapes. Leave a space and ask what should come next.",
        "What repeats? What comes next? How do you know? Can you invent your own pattern?",
        "Lists, repetition, indexing, modulo (%), and loops.",
    )
    examples = {
        "AB": ["red", "blue"],
        "AAB": ["red", "red", "blue"],
        "ABB": ["red", "blue", "blue"],
        "ABC": ["red", "blue", "yellow"],
    }
    for label, unit in examples.items():
        sequence = repeat_pattern(unit, 3)
        print(f"{label} pattern: {' - '.join(sequence)}")
        print("Next item:", next_in_repeating_pattern(unit, len(sequence)))
    print("\nGROWING PATTERN EXAMPLE")
    for row in range(1, 5):
        print("* " * row, f"({row} star(s))")
    print("\nREAL-WORLD PATTERNS")
    print("- clap, tap, clap, tap")
    print("- big block, small block, big block, small block")
    print("- one bead, two beads, three beads (growing pattern)")
    if not demo:
        pattern = safe_choice("Choose a repeating pattern (AB/AAB/ABB/ABC): ", ["AB", "AAB", "ABB", "ABC"])
        unit = examples[pattern]
        print("Pattern:", " - ".join(repeat_pattern(unit, 3)))
        print("What should come next? Python says:", next_in_repeating_pattern(unit, 3 * len(unit)))


# ---------------------------------------------------------------------------
# LESSON 6: EARLY ADDITION AND SUBTRACTION
# ---------------------------------------------------------------------------


def join_groups(first: Sequence[Any], second: Sequence[Any]) -> list[Any]:
    """Model addition by putting two collections together."""
    return list(first) + list(second)


def take_away(group: Sequence[Any], amount: int) -> tuple[list[Any], list[Any]]:
    """Model subtraction by separating a chosen number of items."""
    if amount < 0:
        raise ValueError("Amount to take away cannot be negative.")
    if amount > len(group):
        raise ValueError("Cannot take away more objects than are available.")
    remaining = list(group[:-amount]) if amount else list(group)
    removed = list(group[-amount:]) if amount else []
    return remaining, removed


def lesson_6(demo: bool = False) -> None:
    heading("6. EARLY ADDITION AND SUBTRACTION (USING OBJECTS)")
    explain(
        "Addition joins groups. Subtraction takes some away or compares how many remain. Begin with visible objects and small totals, often within 5 and then within 10.",
        "Use blocks, spoons or large counters. Move each object as the child counts; act out a short story such as 2 cars arriving and 1 more joining.",
        "You had 2 blocks and got 1 more. How many now? There were 5 grapes and 2 were eaten. How many remain?",
        "List concatenation, len(), integer addition/subtraction, and simple validation.",
    )
    group_a = ["red block", "red block"]
    group_b = ["blue block", "blue block", "blue block"]
    combined = join_groups(group_a, group_b)
    print("\nADDITION AS JOINING GROUPS")
    print("Group A:", group_a)
    print("Group B:", group_b)
    print("Together:", combined)
    print(f"{len(group_a)} + {len(group_b)} = {len(combined)}")

    apples = ["apple"] * 5
    remaining, removed = take_away(apples, 2)
    print("\nSUBTRACTION AS TAKING AWAY")
    print("Start with 5 apples:", apples)
    print("Take away:", removed)
    print("Remain:", remaining)
    print(f"5 - 2 = {len(remaining)}")

    print("\nTEACHING PROGRESSION")
    print("1. Act out the story with real objects.")
    print("2. Count the objects before and after the action.")
    print("3. Say the number sentence: 2 + 1 = 3.")
    print("4. Later, connect the story to number symbols.")
    if not demo:
        start = safe_int("How many objects do we start with? (0-10): ", 0, 10)
        add = safe_int("How many more objects arrive? (0-10): ", 0, 10)
        print(f"{start} + {add} = {start + add}")
        take = safe_int("For a take-away story, start again. How many to take away? ", 0, start)
        print(f"{start} - {take} = {start - take}")


# ---------------------------------------------------------------------------
# LESSON 7: MEASUREMENT
# ---------------------------------------------------------------------------


def measure_in_units(length: int, unit_name: str = "blocks") -> str:
    """Describe a pretend length measured with equal-sized informal units."""
    if length < 0:
        raise ValueError("Length cannot be negative.")
    noun = unit_name if length == 1 or unit_name.endswith("s") else unit_name + "s"
    return f"The object is {length} {noun} long."


def lesson_7(demo: bool = False) -> None:
    heading("7. MEASUREMENT: LENGTH, HEIGHT, WEIGHT AND CAPACITY")
    explain(
        "Compare and describe measurable attributes. At this age, informal units such as blocks, hand spans, or scoops are useful before standard units become important.",
        "Measure a book using identical blocks placed end to end. Compare two towers. Compare empty and full containers using adult-supervised water play.",
        "Which is longer? How many blocks long is the book? Which container holds more?",
        "Integers, arithmetic, lists of measurements, and differences.",
    )
    objects = {"storybook": 6, "toy car": 4, "pencil case": 8}
    print("\nMEASURE LENGTH USING IDENTICAL BLOCKS")
    for object_name, blocks in objects.items():
        print(f"{object_name.title():<14}: {measure_in_units(blocks)}")
    longest = max(objects, key=objects.get)
    shortest = min(objects, key=objects.get)
    print(f"Longest: {longest} ({objects[longest]} blocks)")
    print(f"Shortest: {shortest} ({objects[shortest]} blocks)")
    print("Difference:", objects[longest] - objects[shortest], "blocks")
    print("\nMEASUREMENT WORDS")
    print("length: long / short; height: tall / short; weight: heavy / light")
    print("capacity: full / empty / holds more / holds less")
    print("time: takes longer / takes less time")
    print("\nIMPORTANT: For a fair informal measurement, use units of the same size with no gaps or overlaps.")
    if not demo:
        length = safe_int("Enter a pretend length in identical blocks (0-30): ", 0, 30)
        print(measure_in_units(length))


# ---------------------------------------------------------------------------
# LESSON 8: POSITION AND SPATIAL LANGUAGE
# ---------------------------------------------------------------------------


def describe_position(x: int, y: int) -> str:
    """Describe a point on a small coordinate grid using simple language."""
    horizontal = "left" if x < 0 else "right" if x > 0 else "middle"
    vertical = "below" if y < 0 else "above" if y > 0 else "centre"
    if x == 0 and y == 0:
        return "The object is at the centre."
    if x == 0:
        return f"The object is in the middle, {vertical} the centre line."
    if y == 0:
        return f"The object is to the {horizontal}, on the middle line."
    return f"The object is {horizontal} and {vertical}."


def lesson_8(demo: bool = False) -> None:
    heading("8. POSITION AND SPATIAL LANGUAGE")
    explain(
        "Understand where objects are in relation to other objects: in, on, under, beside, between, in front, behind, inside and outside.",
        "Place a teddy in a box, beside a chair, under a table, and behind a cushion. Let the child give simple directions too.",
        "Where is the teddy? Put the ball inside the box. Now put it beside the box.",
        "Coordinates, tuples, variables, and conditionals can model position for an adult learner.",
    )
    examples = [(0, 0), (-2, 1), (3, -1), (0, 2), (-1, 0)]
    print("\nA SIMPLE POSITION GRID (0,0 IS THE CENTRE)")
    for x, y in examples:
        print(f"Position ({x}, {y}): {describe_position(x, y)}")
    print("\nWORD PAIRS TO PRACTISE")
    print("inside / outside | on / under | above / below")
    print("in front / behind | near / far | beside / between")
    print("\nMOVEMENT GAME")
    print("Give one direction at a time: 'Put the block on the book.'")
    print("Then switch roles and let the child direct the adult.")


# ---------------------------------------------------------------------------
# LESSON 9: SEQUENCING AND EARLY TIME
# ---------------------------------------------------------------------------


def check_sequence(sequence: Sequence[str], correct_order: Sequence[str]) -> bool:
    """Check whether a routine's events are listed in the intended order."""
    return list(sequence) == list(correct_order)


def lesson_9(demo: bool = False) -> None:
    heading("9. SEQUENCING AND EARLY TIME CONCEPTS")
    explain(
        "Understand order and duration through familiar routines. First/next/last and yesterday/today/tomorrow are often more meaningful initially than reading a clock.",
        "Use picture cards for waking up, brushing teeth, eating breakfast and going outside. Ask the child to place them in order.",
        "What happens first? What comes next? What did we do yesterday? What will we do tomorrow?",
        "Lists, indexing, and checking whether events are in the correct order.",
    )
    routine = ["wake up", "brush teeth", "eat breakfast", "get dressed"]
    print("\nA DAILY ROUTINE IN ORDER")
    for index, event in enumerate(routine, start=1):
        print(f"{index}. {event.title()}")
    shuffled = ["eat breakfast", "wake up", "get dressed", "brush teeth"]
    print("\nUnordered cards:", " -> ".join(shuffled))
    print("Correct order:", " -> ".join(routine))
    print("Is the unordered set in the correct order?", check_sequence(shuffled, routine))
    print("\nTIME LANGUAGE")
    print("before / after | first / next / last | morning / afternoon / night")
    print("yesterday / today / tomorrow | quick / slow | short time / long time")
    print("\nCLOCKS: A child may notice clock faces and daily time routines; precise clock reading is not the goal of this lesson.")


# ---------------------------------------------------------------------------
# LESSON 10: SIMPLE DATA
# ---------------------------------------------------------------------------


def make_tally(votes: Sequence[str]) -> dict[str, int]:
    """Count how often each response occurs."""
    return dict(Counter(votes))


def print_text_bar_chart(counts: dict[str, int]) -> None:
    """Print a simple horizontal bar chart using text characters."""
    if not counts:
        print("No data to display.")
        return
    for label, amount in sorted(counts.items()):
        print(f"{label.title():<12} | {'#' * amount} ({amount})")


def lesson_10(demo: bool = False) -> None:
    heading("10. SIMPLE DATA: ASK, COUNT, RECORD AND SHOW")
    explain(
        "Collect small amounts of information and compare the results. The goal is to see that data are answers or observations that can be counted and displayed.",
        "Ask family members to choose a favourite fruit. Add one mark for each answer. Compare which fruit has the most votes.",
        "Which got the most votes? Which got the fewest? Are any tied?",
        "Dictionaries, Counter, loops, sorting, and a simple text bar chart.",
    )
    answers = ["apple", "banana", "apple", "grapes", "banana", "apple", "orange"]
    counts = make_tally(answers)
    print("\nSAMPLE SURVEY: FAVOURITE FRUIT")
    print("Answers:", ", ".join(answers))
    print("\nTALLY / FREQUENCY")
    print_text_bar_chart(counts)
    most_favourite = max(counts, key=counts.get)
    print("Most chosen in this sample:", most_favourite)
    print("\nDISCUSS")
    print("- What question did we ask?")
    print("- How many people answered?")
    print("- Which category has the most / fewest marks?")
    print("- Does this small family survey tell us what everybody in the world likes? No.")


# ---------------------------------------------------------------------------
# LESSON 11: REVIEW GAME AND TEACHER GUIDANCE
# ---------------------------------------------------------------------------


def review_game(demo: bool = False) -> None:
    heading("11. REVIEW GAME: THINK, COUNT AND EXPLAIN")
    questions = [
        ("You have 2 blocks and get 1 more. How many?", ["2", "3", "4"], "3", "Addition joins groups: 2 + 1 = 3."),
        ("Which shape has 3 straight sides?", ["Circle", "Triangle", "Square"], "Triangle", "A triangle has 3 straight sides and 3 corners."),
        ("Which is more: 4 apples or 2 apples?", ["4 apples", "2 apples", "Same"], "4 apples", "Four is greater than two."),
        ("What comes next: red, blue, red, blue, ...?", ["Red", "Green", "Yellow"], "Red", "The AB pattern repeats red, blue."),
        ("If a teddy is under a chair, where is it?", ["Above", "Below", "Inside"], "Below", "Under means below something."),
    ]
    score = 0
    for index, (question, options, answer, explanation) in enumerate(questions, start=1):
        print(f"\nQ{index}. {question}")
        for option_number, option in enumerate(options, start=1):
            print(f"  {option_number}. {option}")
        if demo:
            print("Suggested answer:", answer)
            print("Reason:", explanation)
            continue
        choice = safe_int("Choose 1, 2 or 3: ", 1, 3)
        selected = options[choice - 1]
        if selected.lower() == answer.lower():
            print("That's right!")
            score += 1
        else:
            print("Let's explore it together. Suggested answer:", answer)
        print("Reason:", explanation)
    if not demo:
        print(f"\nAdult-guided practice score: {score}/{len(questions)}")
        print("Use the explanations as a conversation; do not treat this as a formal test.")


def age_guidance() -> None:
    heading("ADULT GUIDE: FLEXIBLE DEVELOPMENTAL PROGRESSION")
    print("AGES 3-4 | EXPLORE AND NAME")
    print("- Notice shapes, sort familiar objects, compare obvious differences.")
    print("- Count small groups with real objects; learn number words through songs.")
    print("- Copy simple AB patterns and use position words during play.")
    print("\nAGES 4-5 | COMPARE AND CONNECT")
    print("- Count and organise larger collections when ready; match number words to objects.")
    print("- Compare groups, recognise more shapes, continue AB/AAB patterns.")
    print("- Act out very small addition and take-away stories.")
    print("\nAGES 5-6 | EXPLAIN AND SOLVE")
    print("- Explore quantities and number relationships within 10, then beyond as appropriate.")
    print("- Make and explain patterns, measure with informal units, sort by two features.")
    print("- Draw simple charts and solve everyday problems with objects and pictures.")
    print("\nThese are broad examples, not deadlines or diagnostic milestones. Children vary.")
    print("Stop or simplify an activity when the child loses interest; celebrate trying and explaining.")


def lesson_catalog() -> list[tuple[str, Any]]:
    return [
        ("Number sense and counting", lesson_1),
        ("Comparison", lesson_2),
        ("Sorting and classification", lesson_3),
        ("Shapes: 2D and 3D", lesson_4),
        ("Patterns", lesson_5),
        ("Early addition and subtraction", lesson_6),
        ("Measurement", lesson_7),
        ("Position and spatial language", lesson_8),
        ("Sequencing and early time", lesson_9),
        ("Simple data", lesson_10),
        ("Review game", review_game),
    ]


def run_all_lessons() -> None:
    for _, function in lesson_catalog():
        function(demo=True)
    age_guidance()


def run_self_tests() -> bool:
    """Run simple checks to confirm core examples work as expected."""
    checks = [
        (count_objects([1, 2, 3]) == 3, "count_objects"),
        (compare_groups([1, 2], [3]) == "Group A has more.", "compare_groups"),
        (group_by(OBJECTS, "color")["red"] == ["red ball", "red block"], "group_by"),
        (len(repeat_pattern(["A", "B"], 3)) == 6, "repeat_pattern"),
        (next_in_repeating_pattern(["A", "B"], 3) == "B", "next_in_repeating_pattern"),
        (len(join_groups([1, 2], [3])) == 3, "join_groups"),
        (take_away([1, 2, 3, 4], 2)[0] == [1, 2], "take_away"),
        (measure_in_units(3) == "The object is 3 blocks long.", "measure_in_units"),
        ("right" in describe_position(2, 1), "describe_position"),
        (check_sequence(["a", "b"], ["a", "b"]), "check_sequence"),
        (make_tally(["a", "b", "a"]) == {"a": 2, "b": 1}, "make_tally"),
    ]
    heading("SELF-TESTS")
    all_passed = True
    for passed, name in checks:
        print(f"{'PASS' if passed else 'FAIL'}  {name}")
        all_passed = all_passed and passed
    print("\nAll checks passed." if all_passed else "Some checks failed.")
    return all_passed


def interactive_menu() -> None:
    while True:
        heading(TITLE)
        print("Choose a lesson to explore. An adult should guide all child activities.\n")
        for index, (name, _) in enumerate(lesson_catalog(), start=1):
            print(f"{index:>2}. {name}")
        print("12. Flexible age guide (3-4, 4-5, 5-6)")
        print("13. Show all lesson demonstrations")
        print("14. Open shape drawing window (optional Turtle graphics)")
        print(" 0. Exit")
        choice = safe_int("\nYour choice: ", 0, 14)
        if choice == 0:
            print("Keep exploring mathematics through play. Goodbye!")
            break
        if 1 <= choice <= 11:
            lesson_catalog()[choice - 1][1](demo=False)
            wait_for_enter()
        elif choice == 12:
            age_guidance()
            wait_for_enter()
        elif choice == 13:
            run_all_lessons()
            wait_for_enter()
        elif choice == 14:
            draw_shapes_with_turtle()


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Adult-guided early mathematics activities for ages 3-6, modelled with Python."
    )
    parser.add_argument("--all", action="store_true", help="print demonstrations for all lessons")
    parser.add_argument("--lesson", type=int, choices=range(1, 12), help="run one lesson demonstration (1-11)")
    parser.add_argument("--turtle", action="store_true", help="open an optional Turtle shape drawing window")
    parser.add_argument("--self-test", action="store_true", help="test the core Python functions")
    args = parser.parse_args(argv)

    if args.self_test:
        return 0 if run_self_tests() else 1
    if args.turtle:
        draw_shapes_with_turtle()
        return 0
    if args.all:
        run_all_lessons()
        return 0
    if args.lesson is not None:
        lesson_catalog()[args.lesson - 1][1](demo=True)
        return 0
    interactive_menu()
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (KeyboardInterrupt, BrokenPipeError):
        print("\nSession ended.", file=sys.stderr)
        raise SystemExit(130)
