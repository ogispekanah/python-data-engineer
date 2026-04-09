"""
==========================================
MODULE 08: Interview Questions & Answers
==========================================

50+ common interview questions for Data Engineer Python tests.
Each question includes detailed explanation and code examples.
"""

# ==========================================
# PART 1: PYTHON FUNDAMENTALS
# ==========================================

# Q1: What is the difference between a list and a tuple?
"""
ANSWER:
- List: mutable, created with [], slower, can be modified
- Tuple: immutable, created with (), faster, cannot be modified
- Use tuples for fixed data, lists for data that changes
- Tuples can be used as dictionary keys, lists cannot
"""

# Q2: What is the difference between deep copy and shallow copy?
import copy

# Shallow copy - copies references
original = [[1, 2], [3, 4]]
shallow = copy.copy(original)  # or original[:]
shallow[0][0] = 99  # Modifies original!

# Deep copy - copies everything
original = [[1, 2], [3, 4]]
deep = copy.deepcopy(original)
deep[0][0] = 99  # Does NOT modify original

# Q3: What is a decorator?
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Before function")
        result = func(*args, **kwargs)
        print("After function")
        return result
    return wrapper

@my_decorator
def say_hello(name):
    return f"Hello, {name}!"

# Q4: What is a lambda function?
square = lambda x: x ** 2
add = lambda x, y: x + y
# Lambda is anonymous function, good for short operations

# Q5: What is the difference between == and is?
"""
== checks value equality (content)
is checks identity (memory address)
"""
a = [1, 2, 3]
b = [1, 2, 3]
print(a == b)  # True - same values
print(a is b)  # False - different objects

c = a
print(a is c)  # True - same object

# Q6: What is *args and **kwargs?
def func(*args, **kwargs):
    print(f"args: {args}")      # Tuple of positional args
    print(f"kwargs: {kwargs}")  # Dict of keyword args

func(1, 2, 3, name="John", age=30)

# Q7: What is a generator?
def count_to_3():
    yield 1
    yield 2
    yield 3

gen = count_to_3()
print(next(gen))  # 1
print(next(gen))  # 2

# Or use generator expression
squares_gen = (x**2 for x in range(10))

# ==========================================
# PART 2: DATA STRUCTURES
# ==========================================

# Q8: When would you use a dict vs set vs list?
"""
List: ordered sequence, allow duplicates, index access O(1)
Dict: key-value pairs, unique keys, lookup O(1) average
Set: unordered unique elements, membership check O(1)
"""

# Q9: How to merge two dictionaries?
dict1 = {"a": 1, "b": 2}
dict2 = {"b": 3, "c": 4}

# Python 3.9+
merged = dict1 | dict2  # {'a': 1, 'b': 3, 'c': 4}

# Python 3.5+
merged = {**dict1, **dict2}

# Q10: What is defaultdict?
from collections import defaultdict

dd = defaultdict(list)  # Default value for missing keys is []
dd["fruits"].append("apple")
dd["fruits"].append("banana")
print(dd["fruits"])  # ['apple', 'banana']
print(dd["vegetables"])  # [] - empty list, no error!

# Q11: What is Counter?
from collections import Counter

data = ["a", "b", "a", "c", "a", "b"]
cnt = Counter(data)
print(cnt.most_common(2))  # [('a', 3), ('b', 2)]

# Q12: List comprehension vs map vs filter
data = [1, 2, 3, 4, 5]

# List comprehension
squares = [x**2 for x in data]

# map
squares = list(map(lambda x: x**2, data))

# filter
evens = [x for x in data if x % 2 == 0]

# Q13: What is enumerate?
for index, value in enumerate(["a", "b", "c"], start=1):
    print(f"{index}: {value}")

# ==========================================
# PART 3: PANDAS
# ==========================================

import pandas as pd
import numpy as np

# Q14: How to handle missing values?
df = pd.DataFrame({
    "A": [1, 2, None, 4],
    "B": [None, 5, 6, 7]
})

# Check for nulls
df.isnull().sum()

# Drop rows with nulls
df.dropna()

# Fill nulls with value
df.fillna(0)

# Fill with forward fill (previous value)
df.fillna(method="ffill")

# Fill with mean
df.fillna(df.mean())

# Interpolate
df.interpolate()

# Q15: What is the difference between loc and iloc?
"""
loc: label-based selection
iloc: integer position-based selection
"""
df = pd.DataFrame({"name": ["Ana", "Bruno", "Carlos"], "age": [25, 30, 35]})

df.loc[0, "name"]     # Row 0, column "name" -> "Ana"
df.iloc[0, 0]         # Row 0, column 0 -> "Ana"

df.loc[0:2, ["name"]]  # Rows 0-2, column name
df.iloc[0:2, [0]]      # Rows 0-1, column 0

# Q16: What is groupby?
df = pd.DataFrame({
    "category": ["A", "B", "A", "B", "A"],
    "value": [10, 20, 30, 40, 50]
})

# Basic aggregation
df.groupby("category")["value"].sum()

# Multiple aggregations
df.groupby("category").agg({
    "value": ["sum", "mean", "count", "min", "max"]
})

# Q17: What is merge vs concat vs join?
"""
merge: SQL-style join on columns
concat: stack along axis (0=rows, 1=columns)
join: index-based join
"""

# Concat - stack vertically
df1 = pd.DataFrame({"A": [1, 2], "B": [3, 4]})
df2 = pd.DataFrame({"A": [5, 6], "B": [7, 8]})
pd.concat([df1, df2])

# Merge - join on column
df1 = pd.DataFrame({"id": [1, 2], "name": ["Ana", "Bruno"]})
df2 = pd.DataFrame({"id": [1, 2], "salary": [5000, 6000]})
pd.merge(df1, df2, on="id")

# Q18: How to change data types?
df["age"] = df["age"].astype(int)
df["date"] = pd.to_datetime(df["date"])
df["price"] = pd.to_numeric(df["price"], errors="coerce")

# Q19: How to pivot and unpivot?
# Pivot
df.pivot(index="date", columns="product", values="sales")

# Unpivot (melt)
df.melt(id_vars=["date"], value_vars=["product_a", "product_b"])

# Q20: What is transform?
df = pd.DataFrame({
    "group": ["A", "A", "B", "B"],
    "value": [10, 20, 30, 40]
})

# Transform with groupby - apply function within groups
df["pct_of_group"] = df.groupby("group")["value"].transform(lambda x: x / x.sum())

# ==========================================
# PART 4: SQL & DATABASES
# ==========================================

# Q21: What is a CTE?
"""
CTE (Common Table Expression) is a temporary named result set.
It improves readability and allows recursive queries.
"""
query = """
WITH monthly_sales AS (
    SELECT 
        DATE_TRUNC('month', sale_date) as month,
        SUM(amount) as total
    FROM sales
    GROUP BY DATE_TRUNC('month', sale_date)
)
SELECT * FROM monthly_sales WHERE total > 10000
"""

# Q22: Window Functions
"""
ROW_NUMBER: sequential integer (1, 2, 3...)
RANK: same rank for ties, next skips (1, 1, 3...)
DENSE_RANK: same rank, no skip (1, 1, 2...)
LAG: previous row value
LEAD: next row value
"""

# Example in SQL:
"""
SELECT 
    employee_id,
    salary,
    department_id,
    ROW_NUMBER() OVER (PARTITION BY department_id ORDER BY salary DESC) as rank_in_dept,
    LAG(salary) OVER (ORDER BY hire_date) as prev_salary,
    LEAD(salary) OVER (ORDER BY hire_date) as next_salary
FROM employees
"""

# Q23: What is a self-join?
"""
A table joined with itself. Useful for hierarchical data.
"""
"""
SELECT 
    e.name as employee,
    m.name as manager
FROM employees e
LEFT JOIN employees m ON e.manager_id = m.id
"""

# ==========================================
# PART 5: ETL PATTERNS
# ==========================================

# Q24: What is idempotency in ETL?
"""
Idempotent: running the same job multiple times produces the same result.
Key techniques:
- Upsert instead of insert
- Overwrite partitions by date/key
- Use transaction timestamps
- Delete + insert pattern
"""

# Q25: How to implement incremental load?
def incremental_load(last_run_timestamp):
    query = f"""
        SELECT * FROM source_table
        WHERE updated_at > '{last_run_timestamp}'
    """
    df = pd.read_sql(query, connection)
    return df

# Q26: Data validation patterns
def validate_data(df):
    errors = []
    
    # Check not null
    if df["id"].isnull().any():
        errors.append("Null values found in id column")
    
    # Check duplicates
    if df["id"].duplicated().any():
        errors.append("Duplicate ids found")
    
    # Check data types
    if not pd.api.types.is_numeric_dtype(df["amount"]):
        errors.append("Amount column is not numeric")
    
    # Check range
    if (df["amount"] < 0).any():
        errors.append("Negative amounts found")
    
    return errors

# Q27: Schema evolution
"""
When source schema changes, strategies:
1. Ignore new columns (lenient reading)
2. Add new columns to target
3. Version your schemas
4. Use schema registry
"""

# ==========================================
# PART 6: BEST PRACTICES
# ==========================================

# Q28: Type hints
def process_data(
    df: pd.DataFrame,
    column: str,
    threshold: float = 0.5
) -> pd.Series:
    """Filter dataframe by threshold and return series."""
    return df[df[column] > threshold][column]

# Q29: Logging
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

def ETL_job():
    logger.info("Starting ETL job")
    try:
        # do work
        logger.info("ETL job completed")
    except Exception as e:
        logger.error(f"ETL job failed: {e}")
        raise

# Q30: Config management
import yaml
from dataclasses import dataclass
from typing import Optional

@dataclass
class Config:
    db_host: str
    db_port: int
    db_name: str
    db_user: str
    db_password: str
    log_level: str = "INFO"
    
    @classmethod
    def from_yaml(cls, path: str) -> "Config":
        with open(path) as f:
            data = yaml.safe_load(f)
        return cls(**data)

# ==========================================
# PART 7: CODING CHALLENGES
# ==========================================

# Q31: Flatten nested list
def flatten(nested):
    return [item for sublist in nested for item in sublist]

# Q32: Count word frequency
from collections import Counter

def word_frequency(text):
    words = text.lower().split()
    return Counter(words)

# Q33: Find duplicates
def find_duplicates(lst):
    seen = set()
    duplicates = set()
    for item in lst:
        if item in seen:
            duplicates.add(item)
        seen.add(item)
    return list(duplicates)

# Q34: Merge overlapping intervals
def merge_intervals(intervals):
    if not intervals:
        return []
    
    intervals.sort(key=lambda x: x[0])
    merged = [intervals[0]]
    
    for start, end in intervals[1:]:
        if start <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((start, end))
    
    return merged

# Q35: Group by key
def group_by_key(pairs):
    result = {}
    for key, value in pairs:
        if key not in result:
            result[key] = []
        result[key].append(value)
    return result

# ==========================================
# PART 8: DATA ENGINEERING SPECIFIC
# ==========================================

# Q36: Read large CSV efficiently
# Option 1: Chunk reading
chunks = pd.read_csv("large_file.csv", chunksize=10000)
for chunk in chunks:
    process(chunk)

# Option 2: Only needed columns
df = pd.read_csv("file.csv", usecols=["id", "name", "date"])

# Option 3: dtype optimization
df = pd.read_csv("file.csv", dtype={"id": "int32", "amount": "float32"})

# Q37: Optimize pandas memory
def reduce_memory(df):
    for col in df.columns:
        col_type = df[col].dtype
        
        if col_type != object:
            c_min = df[col].min()
            c_max = df[col].max()
            
            if str(col_type)[:3] == "int":
                if c_min > np.iinfo(np.int8).min and c_max < np.iinfo(np.int8).max:
                    df[col] = df[col].astype(np.int8)
                elif c_min > np.iinfo(np.int16).min and c_max < np.iinfo(np.int16).max:
                    df[col] = df[col].astype(np.int16)
            else:
                if c_min > np.finfo(np.float32).min and c_max < np.finfo(np.float32).max:
                    df[col] = df[col].astype(np.float32)
    
    return df

# Q38: Parquet advantages
"""
- Columnar format (fast for analytical queries)
- Compressed storage (5-10x smaller)
- Schema preservation
- Fast read (only reads needed columns)
"""

# Q39: Connection pooling
from sqlalchemy import create_engine
from sqlalchemy.pool import QueuePool

engine = create_engine(
    "postgresql://user:pass@host/db",
    poolclass=QueuePool,
    pool_size=5,
    max_overflow=10,
    pool_pre_ping=True  # Test connections before use
)

# Q40: Batch inserts
def batch_insert(df, table_name, batch_size=1000):
    records = df.to_dict("records")
    for i in range(0, len(records), batch_size):
        batch = records[i:i+batch_size]
        connection.execute(table.insert().values(batch))

# ==========================================
# EXERCISES
# ==========================================

def exercise_1():
    """Reverse a string without using reversed()"""
    pass

def exercise_2():
    """Check if string is palindrome"""
    pass

def exercise_3():
    """Find the second highest number in a list"""
    pass

def exercise_4():
    """Remove duplicates from list while preserving order"""
    pass

def exercise_5():
    """Calculate moving average"""
    pass


if __name__ == "__main__":
    print("=" * 60)
    print("Data Engineer Interview Questions")
    print("=" * 60)
    
    print("\nQ1: List vs Tuple")
    print("List: mutable, slower. Tuple: immutable, faster, hashable")
    
    print("\nQ2: Shallow vs Deep copy")
    print("Shallow copies references, Deep copies all nested objects")
    
    print("\nQ14: Handling missing values")
    print("dropna(), fillna(value), fillna(method='ffill'), interpolate()")
