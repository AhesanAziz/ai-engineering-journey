"""
PYTHON TUPLES, SETS, AND DICTIONARIES — PROBLEM SET
===================================================

15 practical problems: five each for tuples, sets, and dictionaries.

HOW TO USE THIS FILE
--------------------
1. Read each problem and its example input/output.
2. Try to solve it in the blank area before opening the solutions.
3. Run the examples and test the functions with different inputs.
4. Explain why the code works and what assumptions it makes.

Solutions are included at the bottom. Try not to look until you have made a
genuine attempt.

Python 3.10+ recommended. No third-party packages are required.
"""

import argparse
import re


# =============================================================================
# TUPLE PROBLEMS
# =============================================================================

# -----------------------------------------------------------------------------
# TUPLE PROBLEM 1 — JOIN TUPLES WITH THE SAME FIRST ELEMENT
# -----------------------------------------------------------------------------

"""
Combine the remaining values from tuples that have the same first element.
Keep groups in the order that each first element appears in the input.
Empty tuples are ignored because they have no first element.

Input:
    test_list = [(5, 6), (5, 7), (5, 8), (6, 10), (7, 13)]

Expected output:
    [(5, 6, 7, 8), (6, 10), (7, 13)]
"""

# Your solution:


# -----------------------------------------------------------------------------
# TUPLE PROBLEM 2 — MULTIPLY ADJACENT ITEMS
# -----------------------------------------------------------------------------

"""
For each item, multiply it by its neighbor on the left and its neighbor on
the right, then add those products. The first and last items have only one
neighbor, so their result is the one available product.

Input:
    values = (1, 5, 7, 8, 10)

Expected output:
    (5, 40, 91, 136, 80)

Assumption:
    The tuple contains at least two numbers.
"""

# Your solution:


# -----------------------------------------------------------------------------
# TUPLE PROBLEM 3 — COMPARE TWO TUPLES
# -----------------------------------------------------------------------------

"""
Return whether two tuples have the same elements in the same order.

Example:
    first = (1, 2, 3, 0)
    second = (0, 1, 2, 3)

Expected result:
    False
"""

# Your solution:


# -----------------------------------------------------------------------------
# TUPLE PROBLEM 4 — COUNT LISTS, SETS, AND TUPLES
# -----------------------------------------------------------------------------

"""
Count how many list, set, and tuple objects appear in the input list.

Input:
    items = [
        {"hi", "bye"},
        {"Geeks", "forGeeks"},
        ("a", "b"),
        ["hi", "bye"],
        ["a", "b"]
    ]

Expected counts:
    List: 2
    Set: 2
    Tuples: 1
"""

# Your solution:


# -----------------------------------------------------------------------------
# TUPLE PROBLEM 5 — SHORTLIST STUDENTS FOR A JOB
# -----------------------------------------------------------------------------

"""
Ask for student records and job requirements. Store each student record as:

    (name, higher_education, primary_skill, graduation_year)

Print every record matching all three requirements. Matching is
case-insensitive; printed records keep the student's original spelling.
Print "No such candidate" if there are no matches.

Sample student:
    ("Manohar", "B.Tech", "Python", "2022")

Requirements:
    Skill: Python
    Higher education: B.Tech
    Graduation year: 2022

Expected matching record:
    ('Manohar', 'B.Tech', 'Python', '2022')
"""

# Your solution:


# =============================================================================
# SET PROBLEMS
# =============================================================================

# -----------------------------------------------------------------------------
# SET PROBLEM 1 — COMMON ELEMENTS IN THREE LISTS
# -----------------------------------------------------------------------------

"""
Find values that occur in all three input lists. Return them in sorted order
so the output is deterministic; a set itself has no guaranteed display order.

Input:
    first = [1, 5, 10, 20, 40, 80]
    second = [6, 7, 20, 80, 100]
    third = [3, 4, 15, 20, 30, 70, 80, 120]

Expected output:
    [20, 80]
"""

# Your solution:


# -----------------------------------------------------------------------------
# SET PROBLEM 2 — COUNT UNIQUE VOWELS
# -----------------------------------------------------------------------------

"""
Count the unique vowel characters in a string. Uppercase and lowercase
vowels count as different characters.

Input:
    text = "hands-on data science mentorship progrAm with live classes at
            affordable fee only on CampusX"

Expected output:
    6
"""

# Your solution:


# -----------------------------------------------------------------------------
# SET PROBLEM 3 — CHECK FOR EXACTLY TWO DISTINCT CHARACTERS
# -----------------------------------------------------------------------------

"""
Read a string and check whether it contains exactly two distinct characters.
This is not restricted to the characters "0" and "1", so it is more precise
to call this a two-character string check than a binary-string check.

Examples:
    "01010101010" -> Yes
    "1222211"     -> Yes
    "Campusx"     -> No
"""

# Your solution:


# -----------------------------------------------------------------------------
# SET PROBLEM 4 — UNION OF N ARRAYS
# -----------------------------------------------------------------------------

"""
Return the sorted union of values from any number of arrays.

Input:
    arrays = [
        [1, 2, 2, 4, 3, 6],
        [5, 1, 3, 4],
        [9, 5, 7, 1],
        [2, 4, 1, 3]
    ]

Expected output:
    [1, 2, 3, 4, 5, 6, 7, 9]
"""

# Your solution:


# -----------------------------------------------------------------------------
# SET PROBLEM 5 — INTERSECTION OF TWO LISTS WITH A COMPREHENSION
# -----------------------------------------------------------------------------

"""
Return the values common to both lists, once each, preserving their first
appearance order in the first list. Build the result using a list
comprehension (do not use set intersection).

Example 1:
    first = [15, 9, 10, 56, 23, 78, 4, 5, 9]
    second = [9, 4, 5, 36, 47, 26, 10, 45, 87]

Expected output:
    [9, 10, 4, 5]

Example 2:
    first = [4, 9, 1, 17, 11, 26, 28, 54, 69]
    second = [9, 9, 74, 21, 45, 11, 63, 28, 26]

Expected output:
    [9, 11, 26, 28]
"""

# Your solution:


# =============================================================================
# DICTIONARY PROBLEMS
# =============================================================================

# -----------------------------------------------------------------------------
# DICTIONARY PROBLEM 1 — KEY WITH THE MOST UNIQUE VALUES
# -----------------------------------------------------------------------------

"""
Given a dictionary whose values are lists, return the key whose list has the
most unique values.

Example 1:
    {"CampusX": [5, 7, 9, 4, 0],
     "is": [6, 7, 4, 3, 3],
     "Best": [9, 9, 6, 5, 5]}

Expected output:
    "CampusX"

If there is a tie, return the first key in dictionary insertion order.
Return None for an empty dictionary.
"""

# Your solution:


# -----------------------------------------------------------------------------
# DICTIONARY PROBLEM 2 — REPLACE WHOLE WORDS
# -----------------------------------------------------------------------------

"""
Replace words in a string using a lookup dictionary. Matching is
case-sensitive and applies to whole words only; punctuation is preserved.

Input:
    text = "CampusX best for DS students."
    replacements = {
        "best": "is the best channel",
        "DS": "Data-Science"
    }

Expected output:
    "CampusX is the best channel for Data-Science students."

If no exact word is present in the lookup dictionary, leave the string
unchanged.
"""

# Your solution:


# -----------------------------------------------------------------------------
# DICTIONARY PROBLEM 3 — CONVERT VALUES INTO DICTIONARIES
# -----------------------------------------------------------------------------

"""
Treat the keys list as the schema for each record, and group the values list
into dictionaries of that width.

Input:
    values = ["DataScience", 3, "is", 8]
    keys = ["name", "id"]

Expected output:
    [{"name": "DataScience", "id": 3},
     {"name": "is", "id": 8}]

The number of values must be a multiple of the number of keys.
"""

# Your solution:


# -----------------------------------------------------------------------------
# DICTIONARY PROBLEM 4 — CONVERT TUPLES INTO A DICTIONARY
# -----------------------------------------------------------------------------

"""
Convert (key, value) tuples into a dictionary whose values are lists.
If a key appears more than once, collect all of its values.

Input:
    [("A", 1), ("B", 2), ("A", 3)]

Expected output:
    {"A": [1, 3], "B": [2]}
"""

# Your solution:


# -----------------------------------------------------------------------------
# DICTIONARY PROBLEM 5 — SORT DICTIONARY KEYS AND VALUE LISTS
# -----------------------------------------------------------------------------

"""
Return a new dictionary with keys in sorted order and each value list sorted.

Input:
    {"c": [3], "b": [12, 10], "a": [19, 4]}

Expected output:
    {"a": [4, 19], "b": [10, 12], "c": [3]}
"""

# Your solution:


# =============================================================================
# SOLUTIONS
# =============================================================================

"""
Stop here until you have attempted the problems.
The solutions below are one set of possible answers. Other correct approaches
are possible.
"""


# =============================================================================
# TUPLE SOLUTIONS
# =============================================================================

# -----------------------------------------------------------------------------
# TUPLE SOLUTION 1
# -----------------------------------------------------------------------------

def join_tuples_by_first_element(records):
    """Combine the values from non-empty tuples that share their first item."""
    grouped = {}
    for record in records:
        if not record:
            continue
        grouped.setdefault(record[0], [record[0]]).extend(record[1:])
    return [tuple(values) for values in grouped.values()]


test_list = [(5, 6), (5, 7), (5, 8), (6, 10), (7, 13)]
print("\nTuple solution 1:", join_tuples_by_first_element(test_list))


# -----------------------------------------------------------------------------
# TUPLE SOLUTION 2
# -----------------------------------------------------------------------------

def multiply_adjacent_and_add(values):
    """Return endpoint products and sums of neighboring products."""
    if len(values) < 2:
        raise ValueError("values must contain at least two numbers")

    result = [values[0] * values[1]]
    for index in range(1, len(values) - 1):
        result.append(
            values[index - 1] * values[index]
            + values[index] * values[index + 1]
        )
    result.append(values[-2] * values[-1])
    return tuple(result)


values = (1, 5, 7, 8, 10)
print("Tuple solution 2:", multiply_adjacent_and_add(values))


# -----------------------------------------------------------------------------
# TUPLE SOLUTION 3
# -----------------------------------------------------------------------------

def tuples_are_equal(first, second):
    """Compare tuple elements and their order."""
    return first == second


first = (1, 2, 3, 0)
second = (0, 1, 2, 3)
print("Tuple solution 3:", tuples_are_equal(first, second))


# -----------------------------------------------------------------------------
# TUPLE SOLUTION 4
# -----------------------------------------------------------------------------

def count_container_types(items):
    """Count list, set, and tuple objects in an iterable."""
    counts = {"List": 0, "Set": 0, "Tuples": 0}
    for item in items:
        if isinstance(item, list):
            counts["List"] += 1
        elif isinstance(item, set):
            counts["Set"] += 1
        elif isinstance(item, tuple):
            counts["Tuples"] += 1
    return counts


items = [
    {"hi", "bye"},
    {"Geeks", "forGeeks"},
    ("a", "b"),
    ["hi", "bye"],
    ["a", "b"],
]
print("Tuple solution 4:", count_container_types(items))


# -----------------------------------------------------------------------------
# TUPLE SOLUTION 5
# -----------------------------------------------------------------------------

def shortlist_students(records, required_skill, required_education, required_year):
    """Return records matching all requirements, ignoring case and whitespace."""
    requirements = tuple(
        str(value).strip().casefold()
        for value in (required_education, required_skill, required_year)
    )
    return [
        record
        for record in records
        if tuple(str(value).strip().casefold() for value in record[1:])
        == requirements
    ]


def shortlist_students_from_input():
    """Read student records and requirements, then print matching records."""
    record_count = int(input("Enter No of records- "))
    if record_count < 0:
        raise ValueError("the number of records cannot be negative")

    records = []
    for index in range(record_count):
        print("Enter Details of student-{}".format(index + 1))
        name = input("Enter Student name- ").strip()
        education = input("Enter Higher Education- ").strip()
        skill = input("Enter Primary Skill- ").strip()
        year = input("Enter Year of Graduation- ").strip()
        records.append((name, education, skill, year))

    print("\nEnter Job Role Requirement")
    skill = input("Enter Skill- ").strip()
    education = input("Enter Higher Education- ").strip()
    year = input("Enter Year of Graduation- ").strip()

    matches = shortlist_students(records, skill, education, year)
    if matches:
        for record in matches:
            print(record)
    else:
        print("No such candidate")
    return matches


students = [
    ("Manohar", "B.Tech", "Python", "2022"),
    ("Ponian", "B.Sc.", "C++", "2020"),
]
print(
    "Tuple solution 5:",
    shortlist_students(students, "Python", "B.Tech", "2022"),
)


# =============================================================================
# SET SOLUTIONS
# =============================================================================

# -----------------------------------------------------------------------------
# SET SOLUTION 1
# -----------------------------------------------------------------------------

def common_to_three_lists(first, second, third):
    """Return common values in ascending order for deterministic output."""
    return sorted(set(first) & set(second) & set(third))


first = [1, 5, 10, 20, 40, 80]
second = [6, 7, 20, 80, 100]
third = [3, 4, 15, 20, 30, 70, 80, 120]
print("Set solution 1:", common_to_three_lists(first, second, third))


# -----------------------------------------------------------------------------
# SET SOLUTION 2
# -----------------------------------------------------------------------------

def count_unique_vowels(text):
    """Count distinct vowel characters; uppercase and lowercase differ."""
    vowels = set("aeiouAEIOU")
    return len({character for character in text if character in vowels})


text = (
    "hands-on data science mentorship progrAm with live classes "
    "at affordable fee only on CampusX"
)
print("Set solution 2:", count_unique_vowels(text))


# -----------------------------------------------------------------------------
# SET SOLUTION 3
# -----------------------------------------------------------------------------

def has_exactly_two_distinct_characters(text):
    """Return whether text contains exactly two distinct characters."""
    return len(set(text)) == 2


def check_two_character_string_from_input():
    """Read a string and print whether it has exactly two distinct characters."""
    text = input("Enter a string: ")
    print("Yes" if has_exactly_two_distinct_characters(text) else "No")


for sample in ("01010101010", "1222211", "Campusx"):
    answer = "Yes" if has_exactly_two_distinct_characters(sample) else "No"
    print("Set solution 3: {!r} -> {}".format(sample, answer))


# -----------------------------------------------------------------------------
# SET SOLUTION 4
# -----------------------------------------------------------------------------

def union_of_arrays(arrays):
    """Return the sorted union of values from any number of iterables."""
    return sorted({value for array in arrays for value in array})


arrays = [
    [1, 2, 2, 4, 3, 6],
    [5, 1, 3, 4],
    [9, 5, 7, 1],
    [2, 4, 1, 3],
]
print("Set solution 4:", union_of_arrays(arrays))


# -----------------------------------------------------------------------------
# SET SOLUTION 5
# -----------------------------------------------------------------------------

def list_intersection(first, second):
    """Return unique common values in first-list order using a comprehension."""
    return [
        value
        for index, value in enumerate(first)
        if value in second and value not in first[:index]
    ]


first = [15, 9, 10, 56, 23, 78, 4, 5, 9]
second = [9, 4, 5, 36, 47, 26, 10, 45, 87]
print("Set solution 5, example 1:", list_intersection(first, second))

first = [4, 9, 1, 17, 11, 26, 28, 54, 69]
second = [9, 9, 74, 21, 45, 11, 63, 28, 26]
print("Set solution 5, example 2:", list_intersection(first, second))


# =============================================================================
# DICTIONARY SOLUTIONS
# =============================================================================

# -----------------------------------------------------------------------------
# DICTIONARY SOLUTION 1
# -----------------------------------------------------------------------------

def key_with_most_unique_values(mapping):
    """Return the key with most unique values; ties use insertion order."""
    if not mapping:
        return None
    return max(mapping, key=lambda key: len(set(mapping[key])))


mapping = {
    "CampusX": [5, 7, 9, 4, 0],
    "is": [6, 7, 4, 3, 3],
    "Best": [9, 9, 6, 5, 5],
}
print("Dictionary solution 1:", key_with_most_unique_values(mapping))

mapping = {
    "CampusX": [5, 7, 7, 7, 7],
    "is": [6, 7, 7, 7],
    "Best": [9, 9, 6, 5, 5],
}
print("Dictionary solution 1, example 2:", key_with_most_unique_values(mapping))


# -----------------------------------------------------------------------------
# DICTIONARY SOLUTION 2
# -----------------------------------------------------------------------------

def replace_whole_words(text, replacements):
    """Replace exact, case-sensitive words while preserving punctuation."""
    return re.sub(
        r"\b\w+\b",
        lambda match: replacements.get(match.group(0), match.group(0)),
        text,
    )


text = "CampusX best for DS students."
replacements = {"best": "is the best channel", "DS": "Data-Science"}
print("Dictionary solution 2:", replace_whole_words(text, replacements))

replacements = {"good": "is the best channel", "ds": "Data-Science"}
print(
    "Dictionary solution 2, example 2:",
    replace_whole_words(text, replacements),
)


# -----------------------------------------------------------------------------
# DICTIONARY SOLUTION 3
# -----------------------------------------------------------------------------

def values_to_dictionaries(values, keys):
    """Group a flat values list into dictionaries using keys as each schema."""
    if not keys:
        raise ValueError("keys must not be empty")
    if len(values) % len(keys) != 0:
        raise ValueError("values length must be a multiple of keys length")

    width = len(keys)
    return [
        dict(zip(keys, values[index:index + width]))
        for index in range(0, len(values), width)
    ]


print(
    "Dictionary solution 3:",
    values_to_dictionaries(["DataScience", 3, "is", 8], ["name", "id"]),
)
print(
    "Dictionary solution 3, example 2:",
    values_to_dictionaries(["CampusX", 10], ["name", "id"]),
)


# -----------------------------------------------------------------------------
# DICTIONARY SOLUTION 4
# -----------------------------------------------------------------------------

def tuples_to_dictionary(records):
    """Group (key, value) records into lists, retaining repeated keys."""
    result = {}
    for key, value in records:
        result.setdefault(key, []).append(value)
    return result


records = [
    ("akash", 10),
    ("gaurav", 12),
    ("anand", 14),
    ("suraj", 20),
    ("akhil", 25),
    ("ashish", 30),
]
print("Dictionary solution 4:", tuples_to_dictionary(records))
print(
    "Dictionary solution 4, repeated key:",
    tuples_to_dictionary([("A", 1), ("B", 2), ("A", 3)]),
)


# -----------------------------------------------------------------------------
# DICTIONARY SOLUTION 5
# -----------------------------------------------------------------------------

def sort_dictionary_and_values(mapping):
    """Return a new dictionary with sorted keys and sorted value lists."""
    return {
        key: sorted(values)
        for key, values in sorted(mapping.items())
    }


print(
    "Dictionary solution 5:",
    sort_dictionary_and_values({"c": [3], "b": [12, 10], "a": [19, 4]}),
)
print(
    "Dictionary solution 5, example 2:",
    sort_dictionary_and_values({"c": [10, 34, 3]}),
)


# =============================================================================
# REVISION CHECKLIST
# =============================================================================

"""
After attempting this problem set, make sure you can explain:

[ ] How tuple grouping and tuple equality work
[ ] How to process neighboring tuple values
[ ] How to count objects by their type
[ ] How to store structured records in tuples
[ ] How sets remove duplicates and perform intersections/unions
[ ] Why set output should be sorted when deterministic order is required
[ ] How to count unique values while respecting character case
[ ] How a list comprehension can filter and deduplicate values
[ ] How to count unique dictionary values
[ ] How to replace whole words without changing punctuation
[ ] How to group a flat sequence into dictionaries
[ ] How to collect repeated dictionary keys into lists
[ ] How to sort dictionary keys and their list values
"""


def main():
    """Run optional interactive exercises after printing the examples."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--interactive",
        action="store_true",
        help="prompt for the student records in tuple problem 5",
    )
    parser.add_argument(
        "--check-string",
        action="store_true",
        help="prompt for a string in set problem 3",
    )
    args = parser.parse_args()

    if args.interactive:
        print("\nINTERACTIVE STUDENT SHORTLIST")
        shortlist_students_from_input()
    if args.check_string:
        print("\nINTERACTIVE TWO-CHARACTER STRING CHECK")
        check_two_character_string_from_input()


if __name__ == "__main__":
    main()
