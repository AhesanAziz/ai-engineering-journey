"""
PYTHON LISTS — PROBLEM SET
==========================

15 practical problems covering:
- nested lists and indexing
- zip() and parallel lists
- loops and accumulators
- filtering, sorting, and set-like operations
- strings and list comprehensions
- matrices: rows, columns, transpose, and flattening

HOW TO USE THIS FILE
--------------------
1. Read the problem and study the example input/output.
2. Try to solve it in the blank area before opening the solution.
3. Run the solution and test it with different inputs.
4. Explain to yourself why the code works.

Solutions are included at the bottom of this file. Try not to look at them
until you have made a genuine attempt.

Python version: 3.10+ recommended.
No third-party packages are required.
"""


# =============================================================================
# PROBLEM 1 — COMBINE TWO LISTS INDEX-WISE
# =============================================================================

"""
Combine corresponding items from two lists into pairs.

If the lists have different lengths, append the remaining items as individual
items at the end of the result.

Input:
    list1 = ["M", "na", "i", "Kh"]
    list2 = ["y", "me", "s", "an"]

Expected output:
    [["M", "y"], ["na", "me"], ["i", "s"], ["Kh", "an"]]

Also test with lists of unequal lengths:
    [1, 2, 3] and ["a", "b"]

Expected:
    [[1, "a"], [2, "b"], [3]]
"""

# Your solution:




# =============================================================================
# PROBLEM 2 — INSERT INTO A NESTED LIST
# =============================================================================

"""
Insert 7000 immediately after 6000 in the innermost list.

Input:
    list1 = [10, 20, [300, 400, [5000, 6000], 500], 30, 40]

Expected output:
    [10, 20, [300, 400, [5000, 6000, 7000], 500], 30, 40]

Think about how many levels of indexing are needed.
"""

# Your solution:




# =============================================================================
# PROBLEM 3 — DISPLAY ITEMS USING TWO RELATED LISTS
# =============================================================================

"""
The first list contains candy names. The second contains the quantity of each
candy. Both lists have corresponding values at the same index.

Display each candy and its quantity on a separate line.

Input:
    candy_list = [
        "Jelly Belly", "Kit Kat", "Double Bubble",
        "Milky Way", "Three Musketeers"
    ]
    no_of_items = [10, 20, 34, 74, 32]

Expected output:
    Jelly Belly - 10
    Kit Kat - 20
    Double Bubble - 34
    Milky Way - 74
    Three Musketeers - 32

Use zip() to pair the values. Consider what happens if the lists have
different lengths.
"""

# Your solution:




# =============================================================================
# PROBLEM 4 — RUNNING SUM
# =============================================================================

"""
Create a new list in which each item is the sum of all items up to that
position in the original list.

Input:
    numbers = [1, 2, 3, 4, 5, 6]

Expected output:
    [1, 3, 6, 10, 15, 21]

Hint:
    Keep a variable that stores the running total.
"""

# Your solution:




# =============================================================================
# PROBLEM 5 — SUM EACH VALUE WITH ALL GREATER VALUES
# =============================================================================

"""
For every item in the input list, calculate:

    current item + the sum of every item STRICTLY GREATER than it

Keep the original order and create a new list.

Input:
    numbers = [2, 4, 6, 10, 1]

Expected output:
    [22, 20, 16, 10, 23]

Explanation:
    For 2: 2 + 4 + 6 + 10 = 22
    For 4: 4 + 6 + 10 = 20
    For 6: 6 + 10 = 16
    For 10: 10 = 10
    For 1: 1 + 2 + 4 + 6 + 10 = 23

Note:
    "Strictly greater" means equal values are not added a second time.
    If the input contains duplicate values, each occurrence is still processed
    separately as the current item.
"""

# Your solution:




# =============================================================================
# PROBLEM 6 — COMMON UNIQUE ITEMS IN SORTED ORDER
# =============================================================================

"""
Find the values that appear in BOTH lists.
The result must contain no duplicates and must be in increasing order.

Input:
    num1 = [23, 45, 67, 78, 89, 34]
    num2 = [34, 89, 55, 56, 39, 67]

Expected output:
    [34, 67, 89]

Try solving this using sets, then consider how you would preserve order
without using sets.
"""

# Your solution:




# =============================================================================
# PROBLEM 7 — SORT STRINGS BY THE PRODUCT OF THEIR DIGITS
# =============================================================================

"""
Sort the strings by the product of the numeric digits they contain, in
DESCENDING order (largest product first).

Rules:
- Ignore non-numeric characters.
- Multiply all digits found in each string.
- If a string contains no digits, its product is 1.
- If products are equal, preserve their original relative order (Python's
  sort is stable).

Input:
    items = ["1ac21", "23fg", "456", "098d", "1", "kls"]

Digit products:
    "1ac21" -> 1 * 2 * 1 = 2
    "23fg"  -> 2 * 3 = 6
    "456"   -> 4 * 5 * 6 = 120
    "098d"  -> 0 * 9 * 8 = 0
    "1"     -> 1
    "kls"   -> 1 (no digits)

Expected output:
    ["456", "23fg", "1ac21", "1", "kls", "098d"]

Hint:
    sorted(items, key=..., reverse=True)
"""

# Your solution:




# =============================================================================
# PROBLEM 8 — SPLIT WORDS IN A LIST OF STRINGS
# =============================================================================

"""
Split each string on whitespace and combine all resulting words into one list.

Input:
    sentences = [
        "CampusX is a channel",
        "for data-science",
        "aspirants."
    ]

Expected output:
    ["CampusX", "is", "a", "channel", "for", "data-science", "aspirants."]

Hint:
    A string's split() method returns a list of words. Use a loop or a
    nested list comprehension to combine the results.
"""

# Your solution:




# =============================================================================
# PROBLEM 9 — JOIN A CHARACTER MATRIX INTO A STRING
# =============================================================================

"""
Each inner list contains the characters of one word.
Join each inner list into a word, then join the words with spaces.

Input:
    character_matrix = [
        ["c", "a", "m", "p", "u", "s", "x"],
        ["i", "s"],
        ["b", "e", "s", "t"],
        ["c", "h", "a", "n", "n", "e", "l"]
    ]

Expected output:
    "campusx is best channel"

Hint:
    Use "".join(...) for characters within a word and " ".join(...) between
    words.
"""

# Your solution:




# =============================================================================
# PROBLEM 10 — ADD SPACES AT CAMEL-CASE BOUNDARIES
# =============================================================================

"""
Insert a space before each uppercase letter that follows a lowercase letter.

Input:
    words = ["campusxIs", "bestFor", "dataScientist"]

Expected output:
    ["campusx Is", "best For", "data Scientist"]

Hint:
    You can solve this with a loop and str.isupper(), or with the re module.
    Do not split acronyms such as "HTMLParser" unless you deliberately extend
    the problem's rules.
"""

# Your solution:




# =============================================================================
# PROBLEM 11 — UNION OF TWO LISTS
# =============================================================================

"""
Create a union of two lists:
- include every distinct value from either list;
- do not include duplicates;
- preserve first-appearance order (values from the first list come first).

Input:
    list1 = [1, 2, 3, 4, 5, 1]
    list2 = [2, 3, 5, 7, 8]

Expected output:
    [1, 2, 3, 4, 5, 7, 8]

Hint:
    You can build the result with a loop and membership testing.
    A set alone does not guarantee the requested order.
"""

# Your solution:




# =============================================================================
# PROBLEM 12 — MAXIMUM VALUE IN EACH MATRIX ROW
# =============================================================================

"""
Find the maximum value from each row of a matrix.

Input:
    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]

Expected output:
    [3, 6, 9]

Assumption:
    Every row contains at least one comparable value.
"""

# Your solution:




# =============================================================================
# PROBLEM 13 — CREATE A MATRIX USING LIST COMPREHENSION
# =============================================================================

"""
Use a list comprehension to create this 3 x 3 matrix:

    [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8]
    ]

Hint:
    The value at row r and column c is r * 3 + c.
"""

# Your solution:




# =============================================================================
# PROBLEM 14 — TRANSPOSE A MATRIX USING LIST COMPREHENSION
# =============================================================================

"""
Transpose the rows and columns of a matrix.

Input:
    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]

Expected output:
    [
        [1, 4, 7],
        [2, 5, 8],
        [3, 6, 9]
    ]

A useful way to think about it:
    The first output row contains the first item from every input row.

Hint:
    Use a nested list comprehension and range(len(matrix[0])).

Assumption for this exercise:
    The matrix is non-empty and rectangular (all rows have equal length).
"""

# Your solution:




# =============================================================================
# PROBLEM 15 — FLATTEN A 2D LIST USING LIST COMPREHENSION
# =============================================================================

"""
Convert a 2D list into a 1D list by collecting each row's items in order.

Input:
    matrix = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]

Expected output:
    [1, 2, 3, 4, 5, 6, 7, 8, 9]

This problem asks for one-level flattening, not recursively flattening lists
that may be nested more deeply.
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

# -----------------------------------------------------------------------------
# SOLUTION 1
# -----------------------------------------------------------------------------

list1 = ["M", "na", "i", "Kh"]
list2 = ["y", "me", "s", "an"]

# zip() pairs matching positions. The loop handles any leftover items.
result = [[a, b] for a, b in zip(list1, list2)]
longer_list = list1 if len(list1) > len(list2) else list2
for leftover in longer_list[min(len(list1), len(list2)):]:
    result.append([leftover])

print("\nSolution 1:", result)

# A compact alternative for the equal-length example:
# result = [[a, b] for a, b in zip(list1, list2)]


# -----------------------------------------------------------------------------
# SOLUTION 2
# -----------------------------------------------------------------------------

list1 = [10, 20, [300, 400, [5000, 6000], 500], 30, 40]
list1[2][2].insert(2, 7000)
print("Solution 2:", list1)


# -----------------------------------------------------------------------------
# SOLUTION 3
# -----------------------------------------------------------------------------

candy_list = [
    "Jelly Belly", "Kit Kat", "Double Bubble",
    "Milky Way", "Three Musketeers"
]
no_of_items = [10, 20, 34, 74, 32]

for candy, quantity in zip(candy_list, no_of_items):
    print(f"{candy} - {quantity}")


# -----------------------------------------------------------------------------
# SOLUTION 4
# -----------------------------------------------------------------------------

numbers = [1, 2, 3, 4, 5, 6]
running_total = 0
running_sums = []

for number in numbers:
    running_total += number
    running_sums.append(running_total)

print("Solution 4:", running_sums)


# -----------------------------------------------------------------------------
# SOLUTION 5
# -----------------------------------------------------------------------------

numbers = [2, 4, 6, 10, 1]
result = [
    current + sum(number for number in numbers if number > current)
    for current in numbers
]
print("Solution 5:", result)


# -----------------------------------------------------------------------------
# SOLUTION 6
# -----------------------------------------------------------------------------

num1 = [23, 45, 67, 78, 89, 34]
num2 = [34, 89, 55, 56, 39, 67]

common_items = sorted(set(num1).intersection(num2))
print("Solution 6:", common_items)


# -----------------------------------------------------------------------------
# SOLUTION 7
# -----------------------------------------------------------------------------

items = ["1ac21", "23fg", "456", "098d", "1", "kls"]

def digit_product(text):
    """Return the product of digits in text, or 1 when there are no digits."""
    product = 1
    found_digit = False

    for character in text:
        if character.isdigit():
            product *= int(character)
            found_digit = True

    return product if found_digit else 1


sorted_items = sorted(items, key=digit_product, reverse=True)
print("Solution 7:", sorted_items)


# -----------------------------------------------------------------------------
# SOLUTION 8
# -----------------------------------------------------------------------------

sentences = [
    "CampusX is a channel",
    "for data-science",
    "aspirants."
]

words = [word for sentence in sentences for word in sentence.split()]
print("Solution 8:", words)


# -----------------------------------------------------------------------------
# SOLUTION 9
# -----------------------------------------------------------------------------

character_matrix = [
    ["c", "a", "m", "p", "u", "s", "x"],
    ["i", "s"],
    ["b", "e", "s", "t"],
    ["c", "h", "a", "n", "n", "e", "l"]
]

sentence = " ".join("".join(characters) for characters in character_matrix)
print("Solution 9:", sentence)


# -----------------------------------------------------------------------------
# SOLUTION 10
# -----------------------------------------------------------------------------

words = ["campusxIs", "bestFor", "dataScientist"]

def add_camel_case_spaces(word):
    """Add a space before uppercase letters following lowercase letters."""
    result = []

    for index, character in enumerate(word):
        if (
            index > 0
            and character.isupper()
            and word[index - 1].islower()
        ):
            result.append(" ")

        result.append(character)

    return "".join(result)


spaced_words = [add_camel_case_spaces(word) for word in words]
print("Solution 10:", spaced_words)


# -----------------------------------------------------------------------------
# SOLUTION 11
# -----------------------------------------------------------------------------

list1 = [1, 2, 3, 4, 5, 1]
list2 = [2, 3, 5, 7, 8]

union = []
for item in list1 + list2:
    if item not in union:
        union.append(item)

print("Solution 11:", union)


# -----------------------------------------------------------------------------
# SOLUTION 12
# -----------------------------------------------------------------------------

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

row_maximums = [max(row) for row in matrix]
print("Solution 12:", row_maximums)


# -----------------------------------------------------------------------------
# SOLUTION 13
# -----------------------------------------------------------------------------

matrix = [
    [row * 3 + column for column in range(3)]
    for row in range(3)
]

print("Solution 13:", matrix)


# -----------------------------------------------------------------------------
# SOLUTION 14
# -----------------------------------------------------------------------------

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

transposed = [
    [matrix[row][column] for row in range(len(matrix))]
    for column in range(len(matrix[0]))
]

print("Solution 14:", transposed)

# Python also provides zip(*matrix) as a concise alternative:
# transposed = [list(row) for row in zip(*matrix)]


# -----------------------------------------------------------------------------
# SOLUTION 15
# -----------------------------------------------------------------------------

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

flattened = [item for row in matrix for item in row]
print("Solution 15:", flattened)


# =============================================================================
# REVISION CHECKLIST
# =============================================================================

"""
After completing this problem set, make sure you can explain:

[ ] How zip() combines items by index and handles unequal lengths
[ ] How to access and modify deeply nested lists
[ ] How to use zip() with related data stored in separate lists
[ ] How an accumulator produces a running sum
[ ] How to filter values using a condition
[ ] How to use set intersection and sorted()
[ ] How sorted() uses a key function
[ ] How to split and join strings
[ ] How to identify camel-case boundaries
[ ] How to preserve order while removing duplicates
[ ] How to use max() with each matrix row
[ ] How nested list comprehensions build matrices
[ ] How matrix transposition swaps rows and columns
[ ] How a nested comprehension flattens a 2D list

Do not measure progress only by whether the solutions make sense when read.
You should be able to close the solution section and recreate the logic
yourself.
"""
