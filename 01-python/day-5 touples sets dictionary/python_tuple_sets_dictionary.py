"""
Tuples, sets, and dictionaries

Choose a collection based on what the data needs to do:
- tuple: an ordered, fixed-size grouping of values
- set: unique, hashable values and set operations
- dict: key-value lookup
"""


def demo_tuples():
    print("\n" + "=" * 60)
    print("TUPLES")
    print("=" * 60)

    # Creating tuples
    empty = ()
    one_item = ("hello",)  # The comma makes this a tuple.
    numbers = (1, 2, 3, 4)
    mixed = (1, 2.5, True, [1, 2, 3])
    nested = (1, 2, 3, (4, 5))

    print("Empty:", empty)
    print("One item:", one_item, "- type:", type(one_item).__name__)
    print("Numbers:", numbers)
    print("Mixed values:", mixed)
    print("Nested tuple:", nested)
    print("tuple('hello'):", tuple("hello"))
    print("tuple([1, 2, 3]):", tuple([1, 2, 3]))

    # Tuples are ordered and support indexing and slicing.
    print("First and last:", numbers[0], numbers[-1])
    print("Slice:", numbers[1:3])
    print("Reverse:", numbers[::-1])
    print("Nested item:", nested[-1][0])

    # A tuple cannot be reassigned item-by-item. A tuple may, however,
    # contain a mutable object, and that object can still be changed.
    mutable_contents = ("fruit", ["apple", "pear"])
    mutable_contents[1].append("plum")
    print("Mutable object inside tuple:", mutable_contents)

    # Concatenation and repetition create new tuples.
    print("Concatenation:", numbers + (5, 6))
    print("Repetition:", ("ha",) * 3)
    print("Membership:", 3 in numbers)
    print("Count:", (1, 2, 1, 3).count(1))
    print("Index:", numbers.index(3))
    print("Length and sum:", len(numbers), sum(numbers))
    print("Sorted descending:", sorted(numbers, reverse=True))

    # Unpacking assigns tuple values to variables.
    name, age = ("Ada", 36)
    print("Unpacked:", name, age)
    first, *middle, last = (10, 20, 30, 40)
    print("Star unpacking:", first, middle, last)

    left = 1
    right = 2
    left, right = right, left
    print("Swapped values:", left, right)

    # zip() pairs items; it stops at the shortest input.
    print("Zipped:", tuple(zip((1, 2, 3), ("a", "b", "c"))))

    # del removes a name, not an individual tuple element.
    temporary = (1, 2, 3)
    del temporary

    print(
        "Use tuples for fixed groupings such as coordinates or records. "
        "Immutability applies to tuple slots, not to mutable objects inside."
    )


def demo_sets():
    print("\n" + "=" * 60)
    print("SETS")
    print("=" * 60)

    # {} creates an empty dictionary; use set() for an empty set.
    empty = set()
    numbers = {1, 2, 3}
    mixed = {1, "hello", 4.5, (1, 2, 3)}
    from_list = set([1, 2, 2, 3])

    print("Empty:", empty)
    print("Numbers:", numbers)
    print("Mixed values:", mixed)
    print("Duplicates removed:", from_list)
    print("Set from string:", set("hello"))

    # Sets have no positional indexing or slicing. Their iteration order
    # is not a data-order guarantee.
    print("Membership:", 2 in numbers)
    print("Sorted for display:", sorted(numbers))

    # Set elements must be hashable. Lists and dictionaries are not.
    # Tuples are hashable only when all their elements are hashable.
    nested_values = {1, 2, frozenset({3, 4})}
    print("Set containing a frozenset:", nested_values)

    # Add one element or several elements.
    editable = {1, 2, 3}
    editable.add(4)
    editable.update([5, 6], (7, 8))
    print("After add() and update():", sorted(editable))

    # discard() is safe when an item is absent; remove() raises KeyError.
    editable.discard(99)
    editable.remove(8)
    print("After discard() and remove():", sorted(editable))

    # pop() removes an arbitrary element; do not rely on which one.
    popped = editable.pop()
    print("Popped an arbitrary element:", popped)
    print("Remaining:", sorted(editable))

    first = {1, 2, 3, 4, 5}
    second = {4, 5, 6, 7, 8}
    print("Union:", sorted(first | second))
    print("Intersection:", sorted(first & second))
    print("Difference (first - second):", sorted(first - second))
    print("Symmetric difference:", sorted(first ^ second))
    print("Disjoint:", first.isdisjoint({10, 11}))
    print("Subset:", {4, 5}.issubset(first))
    print("Superset:", first.issuperset({4, 5}))

    # Set methods can accept any iterable; operators require sets.
    print("Union with a list:", first.union([5, 6]))

    squares = {value ** 2 for value in range(1, 6)}
    print("Set comprehension:", sorted(squares))

    # A frozenset is immutable and can itself be a set element or dict key.
    frozen = frozenset({1, 2, 3})
    print("Frozen set:", frozen)
    print("Frozen set union:", frozen | frozenset({3, 4}))


def demo_dictionaries():
    print("\n" + "=" * 60)
    print("DICTIONARIES")
    print("=" * 60)

    # Dictionaries map unique, hashable keys to values. Values may be
    # mutable or repeated. In Python 3.7+, insertion order is guaranteed.
    empty = {}
    person = {"name": "Ada", "age": 36}
    mixed_keys = {(1, 2, 3): "coordinates", "active": True}
    duplicate_key = {"name": "old value", "name": "new value"}

    print("Empty:", empty)
    print("Person:", person)
    print("Mixed keys:", mixed_keys)
    print("Duplicate key keeps the last value:", duplicate_key)

    # dict() can create a dictionary from key-value pairs.
    from_pairs = dict([("name", "Grace"), ("age", 85)])
    print("From pairs:", from_pairs)
    print("From two sequences:", dict(zip(("x", "y"), (10, 20))))

    # A dictionary of dictionaries is often called a nested dictionary.
    student = {
        "name": "Sam",
        "college": "Example University",
        "subjects": {"python": 90, "math": 85},
    }
    print("Nested value:", student["subjects"]["python"])

    # [] raises KeyError if the key is missing; get() returns a default.
    print("Age:", person["age"])
    print("Missing city with get():", person.get("city", "Not provided"))

    # Add or update values with assignment.
    person["city"] = "London"
    person["age"] = 37
    student["subjects"]["science"] = 88
    print("Updated person:", person)
    print("Updated student:", student)

    # Membership checks keys, not values.
    print("'name' is a key:", "name" in person)
    print("'Ada' is a value:", "Ada" in person.values())

    # Iterating over a dictionary directly yields its keys.
    for key in person:
        print("Key:", key, "Value:", person[key])

    print("Keys:", list(person.keys()))
    print("Values:", list(person.values()))
    print("Items:", list(person.items()))
    print("Length:", len(person))
    print("Sorted keys:", sorted(person))

    # update() overwrites matching keys and adds new ones.
    defaults = {"theme": "light", "notifications": True}
    preferences = {"theme": "dark", "font_size": 14}
    defaults.update(preferences)
    print("After update():", defaults)

    # pop() removes a named key and can provide a default.
    removed_age = person.pop("age")
    absent_value = person.pop("country", "Not found")
    print("Removed age:", removed_age)
    print("Missing key with pop() default:", absent_value)

    # popitem() removes the most recently inserted item in Python 3.7+.
    remaining = {"first": 1, "second": 2}
    print("popitem():", remaining.popitem())
    print("After popitem():", remaining)

    # A dictionary comprehension builds key-value pairs from an iterable.
    squares = {value: value ** 2 for value in range(1, 6)}
    print("Dictionary comprehension:", squares)

    # dict.fromkeys() reuses the same value object for every key. Avoid a
    # mutable default when each key needs its own independent container.
    shared = dict.fromkeys(("a", "b"), 0)
    print("fromkeys() with immutable value:", shared)
    independent_lists = {key: [] for key in ("a", "b")}
    independent_lists["a"].append("only for a")
    print("Independent mutable values:", independent_lists)

    # A tuple can be a key when all of its contents are hashable.
    locations = {(10, 20): "origin"}
    print("Tuple key lookup:", locations[(10, 20)])


def main():
    demo_tuples()
    demo_sets()
    demo_dictionaries()


if __name__ == "__main__":
    main()
