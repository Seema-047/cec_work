# Tuple Examples and Exercises

# Creating tuples
print("Creating Tuples:")
empty_tuple = ()
single_element = (5,)  # Note: comma is necessary for single element
multi_element = (1, 2, 3, 4, 5)
mixed_tuple = (1, "hello", 3.14, True)

print(f"Empty tuple: {empty_tuple}")
print(f"Single element tuple: {single_element}")
print(f"Multi-element tuple: {multi_element}")
print(f"Mixed tuple: {mixed_tuple}")
print()

# Accessing tuple elements
print("Accessing Tuple Elements:")
fruits = ("apple", "banana", "cherry", "date", "elderberry")
print(f"First fruit: {fruits[0]}")
print(f"Last fruit: {fruits[-1]}")
print(f"Third fruit: {fruits[2]}")
print()

# Slicing tuples
print("Slicing Tuples:")
print(f"First 3 fruits: {fruits[0:3]}")
print(f"From index 1 to 4: {fruits[1:4]}")
print(f"Every 2nd fruit: {fruits[::2]}")
print()

# Tuple unpacking
print("Tuple Unpacking:")
coordinates = (10, 20, 30)
x, y, z = coordinates
print(f"x={x}, y={y}, z={z}")
print()

# Tuple immutability
print("Tuple Immutability:")
numbers = (1, 2, 3)
print(f"Original tuple: {numbers}")
# numbers[0] = 10  # This would cause an error
print("Tuples cannot be modified (immutable)")
print()

# Tuple methods
print("Tuple Methods:")
numbers = (1, 2, 3, 2, 4, 2, 5)
print(f"Count of 2: {numbers.count(2)}")
print(f"Index of 3: {numbers.index(3)}")
print()

# Tuple operations
print("Tuple Operations:")
tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)
print(f"Concatenation: {tuple1 + tuple2}")
print(f"Repetition: {tuple1 * 3}")
print(f"Length: {len(tuple1)}")
print(f"5 in tuple2: {5 in tuple2}")
print(f"7 in tuple2: {7 in tuple2}")
print()

# Nested tuples
print("Nested Tuples:")
nested = ((1, 2), (3, 4), (5, 6))
print(f"Nested tuple: {nested}")
print(f"First inner tuple: {nested[0]}")
print(f"First element of first inner tuple: {nested[0][0]}")
print()

# Converting between tuple and list
print("Converting Tuple to List and vice versa:")
tuple_data = (10, 20, 30)
list_data = list(tuple_data)
print(f"Tuple to list: {list_data}")
back_to_tuple = tuple(list_data)
print(f"List to tuple: {back_to_tuple}")
print()

# Tuple of tuples
print("Tuple of Tuples (2D):")
matrix = ((1, 2, 3), (4, 5, 6), (7, 8, 9))
print("Matrix:")
for row in matrix:
    print(row)
print()

# Iterating through tuples
print("Iterating Through Tuples:")
colors = ("red", "green", "blue")
for color in colors:
    print(f"Color: {color}")
print()

# Tuple with different data types
print("Tuple with Mixed Data Types:")
person_info = ("Alice", 25, "Engineer", (1990, 5, 15))
name, age, job, birth_date = person_info
print(f"Name: {name}")
print(f"Age: {age}")
print(f"Job: {job}")
print(f"Birth Date: {birth_date}")
print(f"Birth Year: {birth_date[0]}")
