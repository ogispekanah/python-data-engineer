"""
==========================================
MODULE 01: Variables and Data Types
==========================================

Topics:
- Variables and assignment
- Primitive types (int, float, str, bool)
- Type conversion
- Arithmetic and logical operators
"""


# ==========================================
# 1. VARIABLES AND ASSIGNMENT
# ==========================================

# Simple assignment
name = "Cauê"
age = 25
height = 1.75
is_student = True

# Multiple assignment
x, y, z = 1, 2, 3

# Swap values (Pythonic!)
a, b = 10, 20
a, b = b, a  # a=20, b=10

# ==========================================
# 2. PRIMITIVE TYPES
# ==========================================

# int - integers
quantity = 100
print(type(quantity))  # <class 'int'>

# float - decimal numbers
price = 99.99
print(type(price))  # <class 'float'>

# str - text
message = "Hello, World!"
print(type(message))  # <class 'str'>

# bool - True or False
active = True
print(type(active))  # <class 'bool'>

# None - null value
result = None

# ==========================================
# 3. TYPE CONVERSION (Casting)
# ==========================================

# To int
number = int("42")          # "42" -> 42
number = int(3.99)          # 3.99 -> 3 (truncates)
number = int(True)          # True -> 1

# To float
price = float("19.99")      # "19.99" -> 19.99
price = float(10)           # 10 -> 10.0

# To str
text = str(100)             # 100 -> "100"
text = str([1, 2, 3])       # [1,2,3] -> "[1, 2, 3]"

# To bool
is_true = bool(1)           # 1 -> True
is_true = bool("")          # empty string -> False
is_true = bool(0)           # 0 -> False
is_true = bool(None)        # None -> False
is_true = bool("text")      # any non-empty string -> True

# ==========================================
# 4. ARITHMETIC OPERATORS
# ==========================================

a, b = 10, 3

sum_ = a + b        # 13
sub = a - b          # 7
mult = a * b         # 30
div = a / b          # 3.333... (float!)
int_div = a // b     # 3 (integer division)
remainder = a % b    # 1 (division remainder)
power = a ** b       # 1000 (10³)

# Combined assignment operators
x = 5
x += 3   # x = x + 3  -> 8
x -= 2   # x = x - 2  -> 6
x *= 2   # x = x * 2  -> 12

# ==========================================
# 5. LOGICAL OPERATORS
# ==========================================

# and, or, not
True and True    # True
True and False   # False
True or False    # True
not True         # False

# Short-circuit evaluation
# a or b: if a is True, returns a, otherwise returns b
# a and b: if a is False, returns a, otherwise returns b

# ==========================================
# 6. COMPARISON OPERATORS
# ==========================================

a, b = 5, 10

a == b    # Equal: False
a != b    # Not equal: True
a < b     # Less than: True
a > b     # Greater than: False
a <= b    # Less than or equal: True
a >= b    # Greater than or equal: False

# Chained comparisons (Python 3)
1 < x < 10    # True if 1 < x < 10

# ==========================================
# 7. STRING FORMATTING
# ==========================================

name = "Cauê"
age = 25

# f-strings (preferred in Python 3.6+)
msg = f"Hello, {name}! You are {age} years old."

# .format()
msg = "Hello, {}! You are {} years old.".format(name, age)

# % formatting (old, but still used)
msg = "Hello, %s! You are %d years old." % (name, age)

# f-strings with expressions
price = 19.99
msg = f"Price: R$ {price:.2f}"  # "Price: R$ 19.99"

# f-strings with debugging
x = 10
msg = f"{x=}"  # "x=10" (Python 3.8+)

# ==========================================
# EXERCISES
# ==========================================

def exercise_1():
    """Calculate BMI: weight / (height ** 2)"""
    weight = 70  # kg
    height = 1.75  # meters
    # YOUR CODE HERE:
    bmi = weight / (height ** 2)
    return bmi

def exercise_2():
    """Convert temperature from Celsius to Fahrenheit"""
    celsius = 25
    # Formula: F = C * 9/5 + 32
    # YOUR CODE HERE:
    fahrenheit = celsius * 9/5 + 32
    return fahrenheit

def exercise_3():
    """Format a message with name and age"""
    name = "Maria"
    age = 30
    # Return: "Maria is 30 years old"
    # YOUR CODE HERE:
    return f"{name} is {age} years old"


if __name__ == "__main__":
    print("=" * 50)
    print("MODULE 01: Variables and Data Types")
    print("=" * 50)

    print(f"\nExercise 1 - BMI: {exercise_1():.2f}")
    print(f"Exercise 2 - Fahrenheit: {exercise_2():.2f}°F")
    print(f"Exercise 3 - Message: {exercise_3()}")
