"""
==========================================
MODULE 03: File Handling
==========================================

Topics:
- Reading and writing text files
- CSV files (csv module + pandas)
- JSON files
- Parquet files
- Context managers (with open)
- Exception handling in files
"""

import csv
import json
import os
from pathlib import Path
from datetime import datetime

# ==========================================
# 1. TEXT FILES
# ==========================================

# Reading - mode 'r' (read)
with open("data.txt", "r", encoding="utf-8") as file:
    content = file.read()           # All content
    # or
    lines = file.readlines()        # List of lines
    # or
    for line in file:
        print(line.strip())

# Read line by line
with open("data.txt", "r") as f:
    first_line = f.readline().strip()

# Writing - mode 'w' (write - overwrites)
with open("output.txt", "w", encoding="utf-8") as file:
    file.write("Hello, World!\n")
    file.writelines(["line 1\n", "line 2\n"])

# Append - mode 'a' (append)
with open("output.txt", "a", encoding="utf-8") as file:
    file.write("New line\n")

# File modes:
# 'r' - read (default)
# 'w' - write (overwrites)
# 'a' - append
# 'x' - create (error if exists)
# 'b' - binary (e.g.: 'rb', 'wb')
# '+' - read and write (e.g.: 'r+', 'w+')

# ==========================================
# 2. CSV FILES (NATIVE MODE)
# ==========================================

# WRITING
data = [
    ["name", "age", "city"],
    ["Ana", "25", "São Paulo"],
    ["Bruno", "30", "Rio de Janeiro"]
]

with open("people.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(data)

# READING
with open("people.csv", "r", encoding="utf-8") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

# CSV with DictReader/DictWriter (more readable)
with open("people.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for record in reader:
        print(record["name"], record["age"])

# WRITING with DictWriter
data_dict = [
    {"name": "Ana", "age": 25, "city": "São Paulo"},
    {"name": "Bruno", "age": 30, "city": "Rio de Janeiro"}
]

with open("people_dict.csv", "w", newline="", encoding="utf-8") as file:
    fields = ["name", "age", "city"]
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(data_dict)

# ==========================================
# 3. JSON FILES
# ==========================================

# Reading
with open("config.json", "r", encoding="utf-8") as file:
    data = json.load(file)  # Load JSON to dict

# Writing
config = {
    "database": {
        "host": "localhost",
        "port": 5432,
        "password": "secret"
    },
    "debug": True,
    "tags": ["python", "data"]
}

with open("config.json", "w", encoding="utf-8") as file:
    json.dump(config, file, indent=2, ensure_ascii=False)

# JSON String <-> Dict
json_str = '{"name": "Ana", "age": 25}'
data = json.loads(json_str)

# Pretty print
print(json.dumps(config, indent=2, sort_keys=True))

# ==========================================
# 4. PARQUET FILES (Apache Arrow)
# Widely used in Data Lakes and Big Data
# ==========================================

# Install: pip install pyarrow pandas

try:
    import pandas as pd
    import pyarrow.parquet as pq

    # Create example DataFrame
    df = pd.DataFrame({
        "name": ["Ana", "Bruno", "Carlos"],
        "age": [25, 30, 35],
        "salary": [5000, 7000, 9000]
    })

    # Write Parquet
    df.to_parquet("data.parquet", engine="pyarrow", compression="snappy")

    # Read Parquet
    df_read = pd.read_parquet("data.parquet")

    # Read only some columns
    columns = ["name", "salary"]
    df_partial = pd.read_parquet("data.parquet", columns=columns)

    # Read with PyArrow directly
    table = pq.read_table("data.parquet")
    df_arrow = table.to_pandas()

    print("Parquet read successfully!")
    print(df_read)

except ImportError:
    print("Install pyarrow: pip install pyarrow pandas")

# ==========================================
# 5. PATHS (pathlib) - Modern and Pythonic
# ==========================================

# pathlib is cleaner than os.path
path = Path("data") / "2024" / "sales.csv"

# Check existence
if path.exists():
    print("File exists!")

# Create directories
Path("data/2024/months").mkdir(parents=True, exist_ok=True)

# List files
for file in Path("data").glob("*.csv"):
    print(file)

# Get just the name
file_name = path.name        # "sales.csv"
without_extension = path.stem        # "sales"
extension = path.suffix          # ".csv"

# Absolute vs relative path
absolute = path.resolve()      # Absolute path
relative = path.relative_to(Path.cwd())

# ==========================================
# 6. EXCEPTION HANDLING IN FILES
# ==========================================

def read_file_safe(file_path):
    """Read file with error handling"""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"ERROR: File not found: {file_path}")
        return None
    except PermissionError:
        print(f"ERROR: No permission to read: {file_path}")
        return None
    except UnicodeDecodeError:
        print(f"ERROR: Invalid encoding: {file_path}")
        return None
    finally:
        print("Finally block always executes (cleanup)")

# Example with multiple error types
def write_file_safe(path, content):
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        return True
    except (IOError, OSError) as e:
        print(f"I/O ERROR: {e}")
        return False

# ==========================================
# 7. OS MODULE (System Operations)
# ==========================================

# File information
os.path.getsize("data.csv")      # Size in bytes
os.path.getmtime("data.csv")     # Last modification (timestamp)
datetime.fromtimestamp(os.path.getmtime("data.csv"))

# List directory
os.listdir("data/")             # List of files
os.stat("data.csv")             # Complete statistics

# Operations
os.rename("old.csv", "new.csv")
os.remove("temp.csv")
os.makedirs("new/directory", exist_ok=True)
os.rmdir("empty_directory")      # Only works if empty

# Checks
os.path.exists("file.csv")
os.path.isfile("file.csv")
os.path.isdir("directory")

# Absolute path
absolute_path = os.path.abspath("relative.csv")

# ==========================================
# EXERCISES
# ==========================================

def exercise_1():
    """Count the number of lines in a CSV file"""
    with open("people.csv", "r") as f:
        return sum(1 for _ in f) - 1  # -1 to not count the header

def exercise_2():
    """Read a JSON and return only the top-level keys"""
    data = {
        "database": {"host": "localhost", "port": 5432},
        "debug": True
    }
    return list(data.keys())

def exercise_3():
    """Convert list of tuples to dictionary"""
    pairs = [("a", 1), ("b", 2), ("c", 3)]
    return dict(pairs)

def exercise_4():
    """Find all .csv files in a directory recursively"""
    # Use pathlib
    path = Path(".")
    return list(path.rglob("*.csv"))


if __name__ == "__main__":
    print("=" * 50)
    print("MODULE 03: File Handling")
    print("=" * 50)

    print(f"\nExercise 2 - JSON Keys: {exercise_2()}")
    print(f"Exercise 3 - Dict from tuples: {exercise_3()}")
