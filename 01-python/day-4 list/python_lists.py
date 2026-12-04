"""
PYTHON LISTS — A PRACTICAL TUTORIAL
===================================

A beginner-friendly reference for Python's built-in list type.

How to use this file
--------------------
1. Read one section at a time.
2. Run the examples in VS Code or from a terminal:
       python python_lists_tutorial.py
3. Change the values and predict the output before running the code.
4. Try the practice problems at the end without looking at their solutions.

A list is an ordered, mutable collection. It can hold objects of different
types, contain duplicates, and grow or shrink while the program runs.

Note: This tutorial uses only Python's standard library.
"""


# =============================================================================
# 1. WHAT IS A LIST?
# =============================================================================

# A list stores multiple values under one variable name.
numbers = [10, 20, 30, 40]

print("1. A list:", numbers)

# Lists are useful when:
# - you need to keep several related values together;
# - the number of values may change;
# - you need to access values by position;
# - you need to add, update, or remove values.


# =============================================================================
# 2. LISTS VS ARRAYS
# =============================================================================

"""
Python's built-in list and an array are related ideas, but they are not
identical.

Built-in list:
- Dynamic: it can grow or shrink.
- Can contain different object types.
- Stores references to Python objects.
- Convenient and widely used.

Array:
- Usually stores values of one declared type.
- Can be more memory-efficient for large collections of numeric data.
- The exact behavior depends on the array implementation.

Python also has the standard-library `array` module and third-party NumPy
arrays. Do not assume every language's "array" behaves the same way.
"""

mixed = [10, "Python", 3.14, True]
print("\n2. A heterogeneous list:", mixed)


# =============================================================================
# 3. HOW LISTS ARE STORED IN MEMORY
# =============================================================================

"""
A Python list is a dynamic array of references (pointers) to Python objects.

That means the list's slots refer to objects; the objects themselves are not
necessarily stored side-by-side inside the list.

`id()` returns an object's identity for the current Python process. It is
useful for demonstrating identity, but its numeric value is not a memory
address you should rely on. Small integers and some other objects may be
reused or cached by Python, so do not use `id()` to infer a general memory
layout.
"""

sample = [1000, 2000, 3000]
print("\n3. List identity:", id(sample))
for item in sample:
    print(f"Item {item} has identity {id(item)}")


# =============================================================================
# 4. CHARACTERISTICS OF A LIST
# =============================================================================

"""
1. Ordered: items keep their position unless the list is changed.
2. Mutable: items can be replaced, added, or removed.
3. Heterogeneous: items can have different types.
4. Duplicates are allowed.
5. Dynamic: the list can grow or shrink.
6. Nestable: a list can contain other lists.
7. Indexable and sliceable.
8. Can contain references to any kind of Python object.
"""

values = [1, "one", 1, [2, 3]]
print("\n4. Example list:", values)
print("Duplicate value 1 appears", values.count(1), "times")

# Equality compares contents in order.
print([1, 2, 3] == [3, 2, 1])  # False


# =============================================================================
# 5. CREATING LISTS
# =============================================================================

empty_list = []
numbers = [1, 2, 3, 4, 5]                   # One-dimensional
nested_list = [1, 2, 3, [4, 5]]             # Nested list
matrix = [[1, 2], [3, 4]]                   # 2D list
three_d = [[[1, 2], [3, 4]], [[5, 6], [7, 8]]]
mixed = [1, True, 5.6, 5 + 6j, "Hello"]      # Different types

# list(iterable) creates a list from an iterable.
letters = list("hello")
from_range = list(range(1, 6))

print("\n5. Empty:", empty_list)
print("1D:", numbers)
print("Nested:", nested_list)
print("2D:", matrix)
print("3D:", three_d)
print("Mixed:", mixed)
print("From string:", letters)
print("From range:", from_range)

# Important: list(5) raises TypeError because an integer is not iterable.


# =============================================================================
# 6. ACCESSING ITEMS: INDEXING AND SLICING
# =============================================================================

items = ["a", "b", "c", "d", "e"]

# Positive indexing starts at 0.
print("\n6. First item:", items[0])
print("Third item:", items[2])

# Negative indexing counts from the end. -1 means the last item.
print("Last item:", items[-1])
print("Second-last item:", items[-2])

# Slicing: list[start:stop:step]
# The start is included; the stop is excluded.
print("First three:", items[0:3])
print("From index 2 onward:", items[2:])
print("Every second item:", items[::2])
print("Reversed copy:", items[::-1])

# Nested indexing: access an item inside an inner list.
grid = [[1, 2], [3, 4]]
print("Item in second row, first column:", grid[1][0])

# An invalid index raises IndexError.
# print(items[10])


# =============================================================================
# 7. ADDING ITEMS
# =============================================================================

# append(value): adds ONE object to the end.
numbers = [1, 2, 3]
numbers.append(4)
print("\n7. append:", numbers)

# Appending a list adds that whole list as one nested item.
numbers.append([5, 6])
print("append a list:", numbers)

# extend(iterable): adds each item from the iterable.
numbers = [1, 2, 3]
numbers.extend([4, 5, 6])
print("extend:", numbers)

# Strings are iterable, so extend adds their characters individually.
letters = ["a"]
letters.extend("cat")
print("extend with a string:", letters)

# insert(index, value): inserts before the specified index.
numbers = [10, 20, 30]
numbers.insert(1, 15)
print("insert:", numbers)

# Remember:
# append([4, 5]) -> adds one nested list
# extend([4, 5]) -> adds 4 and 5 as separate items


# =============================================================================
# 8. UPDATING ITEMS
# =============================================================================

numbers = [10, 20, 30, 40, 50]

numbers[0] = 100                       # Update one item by index
numbers[-1] = 500                     # Update the last item
numbers[1:3] = [200, 300]              # Replace a slice

print("\n8. Updated list:", numbers)

# Slice assignment can change the list's length.
numbers[1:3] = [7, 8, 9]
print("Slice assignment with a different number of items:", numbers)


# =============================================================================
# 9. DELETING ITEMS
# =============================================================================

# del: deletes by index or slice.
numbers = [10, 20, 30, 40, 50]
del numbers[-1]
print("\n9. del by index:", numbers)

del numbers[1:3]
print("del by slice:", numbers)

# remove(value): removes the FIRST matching value.
numbers = [1, 2, 3, 2]
numbers.remove(2)
print("remove first matching 2:", numbers)

# pop(index): removes and RETURNS an item. No index means the last item.
numbers = [10, 20, 30]
removed = numbers.pop()
print("pop returned:", removed)
print("After pop:", numbers)

removed = numbers.pop(0)
print("pop(0) returned:", removed)
print("After pop(0):", numbers)

# clear(): removes all items but keeps the list object.
numbers.clear()
print("After clear:", numbers)

"""
Be careful:
- remove(value) raises ValueError if the value is not present.
- pop() on an empty list raises IndexError.
- del list_name[index] raises IndexError for an invalid index.
"""


# =============================================================================
# 10. COMMON LIST OPERATIONS
# =============================================================================

first = [1, 2, 3]
second = [4, 5, 6]

# + creates a new concatenated list.
print("\n10. Concatenation:", first + second)

# * repeats the sequence and creates a new list.
print("Repetition:", first * 3)

# Membership checks whether an item is present.
print("2 in first:", 2 in first)
print("9 not in first:", 9 not in first)

# For a nested list, membership checks for the whole nested item.
nested = [1, 2, [3, 4]]
print("[3, 4] in nested:", [3, 4] in nested)
print("3 in nested:", 3 in nested)  # False: 3 is inside the inner list.

# Loop through items directly.
for item in first:
    print("Item:", item)

# Loop through indices when you need positions.
for index in range(len(first)):
    print(f"Index {index}: {first[index]}")


# =============================================================================
# 11. BUILT-IN FUNCTIONS AND LIST METHODS
# =============================================================================

numbers = [2, 1, 5, 7, 0]

print("\n11. Length:", len(numbers))
print("Minimum:", min(numbers))
print("Maximum:", max(numbers))
print("Sorted copy:", sorted(numbers))
print("Sorted descending:", sorted(numbers, reverse=True))

# count(value): number of occurrences.
values = [1, 2, 1, 3, 1]
print("Count of 1:", values.count(1))

# index(value): index of the FIRST occurrence.
print("First index of 1:", values.index(1))

# reverse(): reverses the list IN PLACE; returns None.
numbers = [2, 1, 5, 7, 0]
result = numbers.reverse()
print("After reverse:", numbers)
print("Return value of reverse():", result)

# sort(): sorts the list IN PLACE; returns None.
numbers = [2, 1, 5, 7, 0]
result = numbers.sort()
print("After sort:", numbers)
print("Return value of sort():", result)

# sorted(iterable): returns a NEW sorted list; original is unchanged.
numbers = [2, 1, 5, 7, 0]
sorted_numbers = sorted(numbers)
print("sorted() result:", sorted_numbers)
print("Original after sorted():", numbers)

"""
Quick distinction:
- sorted(my_list) -> returns a new sorted list.
- my_list.sort()  -> changes my_list and returns None.
- reversed(my_list) -> returns an iterator, not a list.
- my_list.reverse() -> reverses my_list in place.
"""


# =============================================================================
# 12. COPYING A LIST: ALIASING, SHALLOW COPY, DEEP COPY
# =============================================================================

# Assignment does NOT copy a list. It creates another reference to the same list.
original = [1, 2, 3]
alias = original
alias.append(4)

print("\n12. Original after changing alias:", original)
print("Are they the same object?", original is alias)

# A shallow copy creates a different outer list.
original = [1, 2, 3]
shallow_copy = original.copy()
shallow_copy.append(4)

print("Original:", original)
print("Shallow copy:", shallow_copy)
print("Same outer object?", original is shallow_copy)

# Important: a shallow copy does not copy nested objects.
original = [[1, 2], [3, 4]]
shallow_copy = original.copy()
shallow_copy[0].append(99)

print("Nested original after shallow-copy edit:", original)
print("Nested shallow copy:", shallow_copy)

# Use deepcopy when you need independent nested lists/objects.
import copy

original = [[1, 2], [3, 4]]
deep_copy = copy.deepcopy(original)
deep_copy[0].append(99)

print("Original after deep-copy edit:", original)
print("Deep copy:", deep_copy)


# =============================================================================
# 13. LIST COMPREHENSIONS
# =============================================================================

"""
A list comprehension is a concise way to build a list from an iterable.

General form:
    [expression for item in iterable if condition]

The condition is optional. The expression determines what is added.
Comprehensions are often concise and can be efficient, but they are not
automatically more memory-efficient than every loop-based alternative.
"""

# The loop version:
result = []
for number in range(1, 11):
    result.append(number)

# Equivalent list comprehension:
result = [number for number in range(1, 11)]
print("\n13. Numbers 1 to 10:", result)

# Transform each item.
vector = [2, 3, 4]
scalar = -3
scaled_vector = [scalar * item for item in vector]
print("Scalar multiplication:", scaled_vector)

# Squares:
squares = [number ** 2 for number in range(1, 6)]
print("Squares:", squares)

# Filter values: numbers divisible by 5.
multiples_of_five = [
    number for number in range(1, 51)
    if number % 5 == 0
]
print("Multiples of 5:", multiples_of_five)

# Filter strings by a condition.
languages = ["java", "python", "php", "c", "javascript"]
p_languages = [
    language for language in languages
    if language.startswith("p")
]
print("Languages starting with p:", p_languages)

# Multiple conditions.
basket = ["apple", "guava", "cherry", "banana"]
my_fruits = ["apple", "kiwi", "grapes", "banana"]

matching_fruits = [
    fruit for fruit in my_fruits
    if fruit in basket and fruit.startswith("a")
]
print("Matching fruits:", matching_fruits)

# Nested list comprehension: create a 3 x 3 multiplication table.
matrix = [
    [row * column for column in range(1, 4)]
    for row in range(1, 4)
]
print("3 x 3 multiplication table:", matrix)

# Cartesian product: every pair of items from two lists.
first = [1, 2, 3]
second = [10, 20]
pairs = [(a, b) for a in first for b in second]
print("Cartesian product:", pairs)


# =============================================================================
# 14. TRAVERSING A LIST
# =============================================================================

items = ["Python", "C", "Java"]

# Item-wise traversal: use when you only need values.
for item in items:
    print("\nLanguage:", item)

# Index-wise traversal: use when you need positions.
for index in range(len(items)):
    print(index, items[index])

# enumerate() is usually the cleanest option when you need both.
for index, item in enumerate(items):
    print(f"{index}: {item}")


# =============================================================================
# 15. ZIP
# =============================================================================

"""
zip() pairs items from multiple iterables by position.
It stops when the shortest iterable is exhausted.

In Python 3, zip() returns an iterator. Use list(zip(...)) to see all pairs
at once.
"""

names = ["Asha", "Rafi", "Mina"]
scores = [85, 92, 78]

paired = list(zip(names, scores))
print("\n15. Zipped pairs:", paired)

# Add corresponding values from two lists.
first = [1, 2, 3, 4]
second = [-1, -2, -3, -4]
sums = [a + b for a, b in zip(first, second)]
print("Index-wise sums:", sums)

# zip() stops at the shortest input.
print("Different lengths:", list(zip([1, 2, 3], ["a", "b"])))

# zip(..., strict=True) (Python 3.10+) raises ValueError if lengths differ.
# list(zip([1, 2], ["a", "b"], strict=True))


# =============================================================================
# 16. LISTS CAN CONTAIN FUNCTIONS AND OTHER OBJECTS
# =============================================================================

# Functions are objects in Python, so a list can hold references to them.
operations = [print, type, input]
print("\n16. Objects stored in a list:", operations)
print("Type of the first object:", type(operations[0]))


# =============================================================================
# 17. PERFORMANCE: WHAT TO REMEMBER
# =============================================================================

"""
Typical time complexity for Python lists (n = number of items):

Operation                         Typical complexity
-----------------------------------------------------
Index access, e.g. items[i]       O(1)
Append at end                     O(1) amortized
Pop from end                      O(1)
Insert/delete near the beginning  O(n)
Search by value, e.g. x in items  O(n)
Remove by value                   O(n)
Sort                              O(n log n) typical

Why can lists use more memory than a tightly packed numeric array?
A list stores references to Python objects, and each object has its own
overhead. Lists are flexible and convenient; that flexibility has a cost.

Avoid repeatedly inserting at index 0 in a large list. A deque from the
collections module is often a better fit for frequent operations at both ends.
"""


# =============================================================================
# 18. PRACTICE PROGRAMS — TRY THESE YOURSELF
# =============================================================================

"""
Try each problem before reading the solutions in the next section.

1. Separate a list into odd and even numbers.
2. Take a sequence of integers as input and store them in a list.
3. Merge two lists without using the + operator.
4. Replace every occurrence of a target value with a new value.
5. Flatten a 2D list (one level) into a 1D list.
6. Remove duplicates while preserving the original order.
7. Check whether a list is in ascending (non-decreasing) order.

Input example for problem 2:
    Enter numbers separated by spaces: 10 20 30 40
"""


# =============================================================================
# 19. PRACTICE PROGRAMS — SAMPLE SOLUTIONS
# =============================================================================

# 1. Separate odd and even numbers.
numbers = [1, 2, 3, 4, 5, 6]
odd_numbers = [number for number in numbers if number % 2 != 0]
even_numbers = [number for number in numbers if number % 2 == 0]
print("\n19. Odd numbers:", odd_numbers)
print("Even numbers:", even_numbers)

# 2. Take list input from the user.
# Uncomment these lines when you want to practise input:
# user_numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
# print("You entered:", user_numbers)

# 3. Merge two lists without using +.
first = [1, 2, 3]
second = [4, 5, 6]
merged = first.copy()
merged.extend(second)
print("Merged:", merged)

# 4. Replace every occurrence of a value.
numbers = [1, 2, 3, 2, 4, 2]
target = 2
replacement = 200
for index in range(len(numbers)):
    if numbers[index] == target:
        numbers[index] = replacement
print("After replacement:", numbers)

# 5. Flatten a 2D list by one level.
matrix = [[1, 2], [3, 4], [5, 6]]
flattened = [item for row in matrix for item in row]
print("Flattened:", flattened)

# 6. Remove duplicates while preserving order.
numbers = [1, 2, 1, 3, 2, 4, 3]
unique_numbers = []
for number in numbers:
    if number not in unique_numbers:
        unique_numbers.append(number)
print("Unique, original order:", unique_numbers)

# This simple approach is easy to understand but can take O(n^2) time.
# For hashable items, dict.fromkeys() is a concise alternative:
print("Unique via dict:", list(dict.fromkeys(numbers)))

# 7. Check whether a list is in ascending (non-decreasing) order.
numbers = [1, 2, 2, 4, 5]
is_ascending = all(
    numbers[index] <= numbers[index + 1]
    for index in range(len(numbers) - 1)
)
print("Is ascending:", is_ascending)


# =============================================================================
# 20. QUICK REVISION CHECKLIST
# =============================================================================

"""
Make sure you can explain and demonstrate these without looking:

[ ] Indexing and negative indexing
[ ] Slicing: start, stop, step
[ ] append() vs extend() vs insert()
[ ] Updating an item and updating a slice
[ ] del vs remove() vs pop() vs clear()
[ ] +, *, in, and not in
[ ] len(), min(), max(), sorted()
[ ] count(), index(), reverse(), sort()
[ ] sorted() vs sort()
[ ] Assignment vs shallow copy vs deep copy
[ ] List comprehensions with filters and nested loops
[ ] Traversal with for, range(), and enumerate()
[ ] zip() and what happens when iterable lengths differ
[ ] The basic time complexity of common list operations

Learning tip:
Do not just reread this file. Re-type the examples, change the data, predict
the output, and solve the practice problems from a blank file.
"""

print("\nTutorial finished. Now change the examples and practise!")
