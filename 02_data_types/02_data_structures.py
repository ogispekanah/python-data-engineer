"""
==========================================
MODULE 02: Data Structures
==========================================

Topics:
- Lists
- Tuples
- Dictionaries
- Sets
- List/Dict/Set Comprehensions
"""

# ==========================================
# 1. LISTS
# ==========================================

# Creation
names = ["Ana", "Bruno", "Carlos"]
numbers = list(range(1, 6))  # [1, 2, 3, 4, 5]
empty = []

# Access by index
first = names[0]    # "Ana"
last = names[-1]    # "Carlos"

# Slicing
sublist = numbers[1:4]    # [2, 3, 4]
sublist = numbers[::2]    # [1, 3, 5] (step 2)
reversed_list = numbers[::-1]    # [5, 4, 3, 2, 1]

# Operations
names.append("Diana")       # Add at the end
names.insert(1, "Eva")      # Insert at position 1
names.remove("Bruno")       # Remove by value
del names[0]                # Remove by index
last = names.pop()          # Remove and return the last

# Sorting
numbers.sort()              # In-place (modifies the list)
numbers_sorted = sorted(numbers)  # Returns new list

# List length
length = len(names)

# Checking membership
exists = "Ana" in names    # True

# ==========================================
# 2. TUPLES (Immutable)
# ==========================================

# Creation
coordinates = (10, 20)
point = tuple([1, 2])

# Access (same as list)
x, y = coordinates  # Unpacking

# Tuples are faster than lists
# Use tuples for data that does not change (constants)

# Named tuples (more readable)
from collections import namedtuple

Person = namedtuple('Person', ['name', 'age'])
person = Person("Cauê", 25)
name = person.name      # "Cauê"
age = person.age        # 25

# ==========================================
# 3. DICTIONARIES
# ==========================================

# Creation
user = {
    "name": "Cauê",
    "age": 25,
    "skills": ["Python", "SQL"]
}

# Alternative syntax
user = dict(name="Cauê", age=25)

# Access
name = user["name"]           # "Cauê"
name = user.get("name")       # "Cauê" (safe)
name = user.get("nickname", "N/A")  # With default

# Add/Update
user["email"] = "cauê@email.com"
user.update({"city": "São Paulo", "country": "Brasil"})

# Remove
del user["email"]
email = user.pop("email", None)  # With default

# Keys, Values, Items
keys = user.keys()       # dict_keys(['name', 'age', ...])
values = user.values()   # dict_values(['Cauê', 25, ...])
items = user.items()     # dict_items([('name', 'Cauê'), ...])

# Iteration
for key, value in user.items():
    print(f"{key}: {value}")

# Check key
exists = "name" in user  # True

# ==========================================
# 4. SETS (No duplicates)
# ==========================================

# Creation
skills = {"Python", "SQL", "Docker", "Python"}  # {"Python", "SQL", "Docker"}

# Set operations
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

union = a | b          # {1, 2, 3, 4, 5, 6}
intersection = a & b  # {3, 4}
difference_a = a - b   # {1, 2}
difference_b = b - a  # {5, 6}
symmetric_diff = a ^ b  # {1, 2, 5, 6}

# Add/Remove
skills.add("Java")
skills.remove("Python")      # Error if not exists
skills.discard("Python")     # No error if not exists

# Check membership
exists = "SQL" in skills   # True

# ==========================================
# 5. COMPREHENSIONS (Pythonic!)
# ==========================================

# List Comprehension
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Traditional
evens = []
for n in numbers:
    if n % 2 == 0:
        evens.append(n)

# Comprehension
evens = [n for n in numbers if n % 2 == 0]

# With transformation
squares = [n**2 for n in numbers]

# Dict Comprehension
names = ["Ana", "Bruno", "Carlos"]
lengths = {name: len(name) for name in names}
# {"Ana": 3, "Bruno": 5, "Carlos": 6}

# Set Comprehension
numbers = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
unique = {n for n in numbers}  # {1, 2, 3, 4}

# With if/else (put if-else BEFORE the for)
classification = ["even" if n % 2 == 0 else "odd" for n in numbers]

# With multiple for
pairs = [(x, y) for x in range(3) for y in range(3)]
# [(0,0), (0,1), (0,2), (1,0), (1,1), (1,2), (2,0), (2,1), (2,2)]

# ==========================================
# 6. USEFUL FUNCTIONS
# ==========================================

# enumerate - with index
for i, name in enumerate(["Ana", "Bruno", "Carlos"]):
    print(f"{i}: {name}")

# zip - iterate multiple lists
names = ["Ana", "Bruno"]
ages = [25, 30]
for name, age in zip(names, ages):
    print(f"{name}: {age}")

# map - apply function
numbers = [1, 2, 3]
doubled = list(map(lambda x: x * 2, numbers))

# filter - filter
evens = list(filter(lambda x: x % 2 == 0, numbers))

# any, all
has_even = any(n % 2 == 0 for n in [1, 3, 5])
all_positive = all(n > 0 for n in [1, 2, 3])

# ==========================================
# EXERCISES
# ==========================================

def exercise_1():
    """Find unique numbers in a list"""
    numbers = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
    # Return: {1, 2, 3, 4}
    return set(numbers)

def exercise_2():
    """Count the frequency of each word"""
    text = "python java python sql python java python"
    words = text.split()
    # Return: {"python": 3, "java": 2, "sql": 1}
    count = {}
    for word in words:
        count[word] = count.get(word, 0) + 1
    return count

def exercise_3():
    """Filter only valid emails (containing @)"""
    contacts = ["ana@email.com", "bruno", "carlos@email.com", None]
    # Return only valid emails
    return [c for c in contacts if c and "@" in c]

def exercise_4():
    """Invert a dictionary (values -> keys)"""
    mapping = {"a": 1, "b": 2, "c": 1}
    # Return: {1: ["a", "c"], 2: ["b"]}
    inverted = {}
    for key, value in mapping.items():
        if value not in inverted:
            inverted[value] = []
        inverted[value].append(key)
    return inverted


if __name__ == "__main__":
    print("=" * 50)
    print("MODULE 02: Data Structures")
    print("=" * 50)

    print(f"\nExercise 1 - Unique: {exercise_1()}")
    print(f"Exercise 2 - Count: {exercise_2()}")
    print(f"Exercise 3 - Valid emails: {exercise_3()}")
    print(f"Exercise 4 - Inverted dictionary: {exercise_4()}")
