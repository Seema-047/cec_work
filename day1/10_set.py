# Set Examples and Exercises

# Creating sets
print("Creating Sets:")
empty_set = set()
fruits = {"apple", "banana", "cherry", "apple"}  # duplicates are removed
numbers = {1, 2, 3, 4, 5}

print(f"Empty set: {empty_set}")
print(f"Fruits set: {fruits}")
print(f"Numbers set: {numbers}")
print()

# Accessing set elements
print("Accessing Set Elements:")
print("Sets are unordered, so we cannot access items by index")
print(f"Is 'apple' in fruits? {'apple' in fruits}")
print(f"Is 'orange' in fruits? {'orange' in fruits}")
print()

# Adding elements
print("Adding Elements:")
fruits.add("orange")
print(f"After add(): {fruits}")

more_fruits = {"mango", "grapes"}
fruits.update(more_fruits)
print(f"After update(): {fruits}")
print()

# Removing elements
print("Removing Elements:")
fruits.remove("banana") if "banana" in fruits else None
print(f"After remove banana: {fruits}")

fruits.discard("pineapple")  # no error if item does not exist
print(f"After discard pineapple: {fruits}")

removed_item = fruits.pop()
print(f"Removed item using pop(): {removed_item}")
print(f"Set after pop(): {fruits}")
print()

# Set operations
print("Set Operations:")
set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}

print(f"Set A: {set_a}")
print(f"Set B: {set_b}")
print(f"Union: {set_a | set_b}")
print(f"Intersection: {set_a & set_b}")
print(f"Difference A - B: {set_a - set_b}")
print(f"Difference B - A: {set_b - set_a}")
print(f"Symmetric Difference: {set_a ^ set_b}")
print()

# Set methods
print("Set Methods:")
print(f"Length of set_a: {len(set_a)}")
print(f"Is set_a subset of union? {set_a.issubset(set_a | set_b)}")
print(f"Is union superset of set_b? {(set_a | set_b).issuperset(set_b)}")
print(f"Are set_a and set_b disjoint? {set_a.isdisjoint(set_b)}")
print()

# Iterating through a set
print("Iterating Through Set:")
colors = {"red", "green", "blue"}
for color in colors:
    print(f"Color: {color}")
print()

# Converting between list and set
print("Converting Between List and Set:")
list_data = [1, 2, 2, 3, 4, 4, 5]
set_data = set(list_data)
back_to_list = list(set_data)

print(f"List data: {list_data}")
print(f"Converted to set: {set_data}")
print(f"Back to list: {back_to_list}")
print()

# Frozen set
print("Frozen Set:")
immutable_set = frozenset([10, 20, 30])
print(f"Frozen set: {immutable_set}")
print("Frozen sets cannot be changed after creation")
print()

# Practical example
print("Practical Example:")
course_students = {"Alice", "Bob", "Charlie", "Alice"}
new_students = {"Bob", "David", "Eva"}

print(f"Course students: {course_students}")
print(f"New students: {new_students}")
print(f"All unique students: {course_students | new_students}")
print(f"Common students: {course_students & new_students}")
