# Python Data Engineer - Study Repository

Repository for technical interview preparation as a Data Engineer.

## Prerequisites

- Python 3.10+
- pip (comes with Python)
- Terminal/Command Line

---

## Setup - Create Virtual Environment

### Option 1: venv (recommended - built-in)

```bash
# Navigate to repo
cd ~/.openclaw/workspace-queen/python-data-engineer

# Create virtual environment
python3 -m venv .venv

# Activate it
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Verify installation
python --version
pip list
```

### Option 2: virtualenv (more features)

```bash
# Install virtualenv
pip install virtualenv

# Create env
cd ~/.openclaw/workspace-queen/python-data-engineer
virtualenv .venv

# Activate
source .venv/bin/activate

# Install deps
pip install -r requirements.txt
```

### Option 3: pyenv + venv (version management)

```bash
# List available Python versions
pyenv versions

# Create env with specific version
pyenv virtualenv 3.11.9 data-engineer-env

# Activate
pyenv activate data-engineer-env

# Install deps
pip install -r requirements.txt
```

### Option 4: conda/mamba

```bash
# Create environment
conda create -n data-engineer python=3.11 -y

# Activate
conda activate data-engineer

# Install deps
pip install -r requirements.txt
```

### Deactivate when done

```bash
deactivate
```

---

## Repository Structure

```
python-data-engineer/
├── 01_basics/              # Variables, types, operators, flow control
├── 02_data_types/          # Lists, dicts, sets, comprehensions
├── 03_file_handling/       # CSV, JSON, Parquet, TXT, Excel
├── 04_pandas/              # DataFrames, groupby, merge, dates
├── 05_databases/           # SQL queries, JOINs, Window Functions
├── 06_etl_patterns/        # ETL templates, idempotency, validation
├── 07_best_practices/      # Type hints, pytest, logging, SOLID
├── 08_interview_questions/ # 50+ Q&A with explanations
├── exercises/              # Practice problems with solutions
├── data/                   # Sample data files for exercises
└── requirements.txt        # Dependencies
```

---

## Topics Covered

### Level 1 - Fundamentals
- [x] Variables, data types, operators
- [x] Flow control (if, for, while)
- [x] Functions and scope
- [x] List/Dict/Set comprehensions
- [x] Error handling (try/except)
- [x] Lambda functions
- [x] Decorators basics

### Level 2 - Data Manipulation
- [x] File I/O (txt, csv, json, parquet, excel)
- [x] Pandas DataFrame operations
- [x] GroupBy, merge, concat, join
- [x] Data cleaning (nulls, duplicates)
- [x] Feature engineering
- [x] Date/time operations

### Level 3 - Databases
- [x] SQL queries (SELECT, JOIN, GROUP BY)
- [x] Window Functions (ROW_NUMBER, RANK, LAG, LEAD)
- [x] CTEs and subqueries
- [x] Indexing and performance

### Level 4 - ETL & Patterns
- [x] Reading/writing APIs (requests)
- [x] Batch processing
- [x] Data validation
- [x] Incremental loads
- [x] Idempotency
- [x] Schema evolution

### Level 5 - Best Practices
- [x] Type hints
- [x] Docstrings
- [x] Unit tests (pytest)
- [x] Logging
- [x] Config management (yaml, env)
- [x] SOLID principles
- [x] Git workflow

---

## Running the Code

```bash
# Activate environment first
source .venv/bin/activate

# Run any module
python 01_basics/01_variables_and_types.py

# Run with pytest
pytest 07_best_practices/tests/

# Run specific test
pytest 07_best_practices/tests/test_type_hints.py -v
```

---

## Quick Install

```bash
# All dependencies at once
pip install pandas numpy pytest pyyaml sqlalchemy psycopg2-binary \
    python-dotenv openpyxl pyarrow fastparquet lxml beautifulsoup4
```

Or simply:
```bash
pip install -r requirements.txt
```

---

## Interview Tips

### Do
- Practice solving problems out loud
- Know trade-offs: list vs dict vs set vs tuple
- Use list comprehension vs map vs loop appropriately
- Explain your reasoning before coding
- Ask clarifying questions

### Common Pitfalls
- Forgetting to handle edge cases (empty inputs, nulls)
- Not considering time/space complexity
- Mixing up mutable and immutable types
- Forgetting about index alignment in pandas

### Pythonic Things to Know
```python
# Swap values
a, b = b, a

# Multiple assignment
x, y, z = 1, 2, 3

# Ternary
value = "big" if x > 10 else "small"

# Unpacking
first, *rest, last = [1, 2, 3, 4, 5]

# Default dict
from collections import defaultdict
dd = defaultdict(list)

# Counter
from collections import Counter
cnt = Counter(['a', 'b', 'a'])

# Enum
from enum import Enum
class Status(Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"
```

---

## Good luck! 🍀
