# Dictionary Examples and Exercises

# Creating a dictionary
person = {
    "name": "John",
    "age": 25,
    "city": "New York",
    "profession": "Developer"
}   

print("Original Dictionary:")
print(person)
print()

# Accessing values
print("Accessing values:")
print(f"Name: {person['name']}")
print(f"Age: {person['age']}")
print()

# Adding new key-value pairs
person["email"] = "john@example.com"
print("After adding email:")
print(person)
print()

# Modifying values
person["age"] = 26
print("After modifying age:")
print(person)
print()

# Deleting key-value pairs
del person["profession"]
print("After deleting profession:")
print(person)
print()

# Dictionary methods
print("Dictionary Keys:")
print(person.keys())
print()

print("Dictionary Values:")
print(person.values())
print()

print("Dictionary Items:")
print(person.items())
print()

# Iterating through dictionary
print("Iterating through dictionary:")
for key, value in person.items():
    print(f"{key}: {value}")
print()

# Checking if key exists
if "name" in person:
    print("'name' key exists in dictionary")
print()

# Using get() method
print(f"Phone (with get): {person.get('phone', 'Not found')}")
print(f"Email (with get): {person.get('email', 'Not found')}")
print()

# Dictionary with mixed data types
student = {
    "roll_no": 101,
    "name": "Alice",
    "marks": [85, 90, 78],
    "is_active": True,
    "contact": {"email": "alice@school.com", "phone": "123456"}
}

print("Complex Dictionary:")
print(student)
print()

# Accessing nested dictionary
print(f"Student email: {student['contact']['email']}")
