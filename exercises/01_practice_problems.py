"""
==========================================
EXERCISES - Practice Problems
==========================================

Practice problems with solutions for Data Engineer interviews.
Run with: python exercises/01_practice_problems.py
"""

import pandas as pd
import numpy as np
from collections import defaultdict, Counter


# ==========================================
# LEVEL 1: FUNDAMENTALS
# ==========================================

def problem_1_reverse_string(s: str) -> str:
    """Reverse a string without using reversed() or [::-1]"""
    # YOUR SOLUTION HERE
    result = ""
    for char in s:
        result = char + result
    return result


def problem_2_palindrome(s: str) -> bool:
    """Check if string is a palindrome (ignore spaces, case-insensitive)"""
    # YOUR SOLUTION HERE
    cleaned = s.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


def problem_3_fizzbuzz(n: int) -> list:
    """Return FizzBuzz list from 1 to n"""
    # YOUR SOLUTION HERE
    result = []
    for i in range(1, n + 1):
        if i % 15 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(i)
    return result


def problem_4_find_duplicates(lst: list) -> list:
    """Find all duplicates in a list"""
    # YOUR SOLUTION HERE
    seen = set()
    duplicates = set()
    for item in lst:
        if item in seen:
            duplicates.add(item)
        seen.add(item)
    return list(duplicates)


def problem_5_remove_duplicates_preserve_order(lst: list) -> list:
    """Remove duplicates while preserving original order"""
    # YOUR SOLUTION HERE
    seen = set()
    result = []
    for item in lst:
        if item not in seen:
            result.append(item)
            seen.add(item)
    return result


def problem_6_two_sum(nums: list, target: int) -> list:
    """Find two numbers that add up to target, return their indices"""
    # YOUR SOLUTION HERE
    seen = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in seen:
            return [seen[complement], i]
        seen[num] = i
    return []


# ==========================================
# LEVEL 2: DATA STRUCTURES
# ==========================================

def problem_7_flatten_nested_list(nested: list) -> list:
    """Flatten [[1,2], [3,4]] -> [1,2,3,4]"""
    # YOUR SOLUTION HERE
    return [item for sublist in nested for item in sublist]


def problem_8_group_by_key(pairs: list) -> dict:
    """Group list of (key, value) pairs by key"""
    # YOUR SOLUTION HERE
    result = defaultdict(list)
    for key, value in pairs:
        result[key].append(value)
    return dict(result)


def problem_9_word_frequency(text: str) -> dict:
    """Count word frequency in text"""
    # YOUR SOLUTION HERE
    words = text.lower().split()
    return dict(Counter(words))


def problem_10_merge_intervals(intervals: list) -> list:
    """Merge overlapping intervals: [(1,3), (2,6), (8,10)] -> [(1,6), (8,10)]"""
    # YOUR SOLUTION HERE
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


# ==========================================
# LEVEL 3: PANDAS
# ==========================================

def problem_11_load_and_clean_csv(path: str) -> pd.DataFrame:
    """Load CSV, handle missing values, remove duplicates"""
    # YOUR SOLUTION HERE
    df = pd.read_csv(path)
    
    # Remove duplicates
    df = df.drop_duplicates()
    
    # Fill missing values (example: with median for numeric, mode for categorical)
    for col in df.columns:
        if df[col].dtype in ['int64', 'float64']:
            df[col] = df[col].fillna(df[col].median())
        else:
            df[col] = df[col].fillna(df[col].mode()[0] if len(df[col].mode()) > 0 else '')
    
    return df


def problem_12_pivot_table(df: pd.DataFrame) -> pd.DataFrame:
    """Create pivot table showing sales by product and region"""
    # YOUR SOLUTION HERE
    return pd.pivot_table(
        df,
        values='sales',
        index='product',
        columns='region',
        aggfunc='sum',
        fill_value=0
    )


def problem_13_calculate_moving_average(
    df: pd.DataFrame, 
    column: str, 
    window: int = 7
) -> pd.Series:
    """Calculate moving average for a column"""
    # YOUR SOLUTION HERE
    return df[column].rolling(window=window).mean()


def problem_14_date_features(df: pd.DataFrame, date_col: str) -> pd.DataFrame:
    """Add date features: year, month, day, quarter, day_of_week"""
    # YOUR SOLUTION HERE
    df[date_col] = pd.to_datetime(df[date_col])
    df['year'] = df[date_col].dt.year
    df['month'] = df[date_col].dt.month
    df['day'] = df[date_col].dt.day
    df['quarter'] = df[date_col].dt.quarter
    df['day_of_week'] = df[date_col].dt.dayofweek
    df['is_weekend'] = df['day_of_week'].isin([5, 6])
    return df


def problem_15_conditional_aggregation(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate metrics by group with conditional logic"""
    # YOUR SOLUTION HERE
    return df.groupby('department').agg({
        'salary': ['mean', 'sum', 'min', 'max'],
        'performance_score': 'mean',
        'employee_id': 'count'
    }).round(2)


# ==========================================
# LEVEL 4: ETL PATTERNS
# ==========================================

def problem_16_upsert(df: pd.DataFrame, table_name: str, keys: list):
    """
    Implement upsert logic: insert new rows, update existing
    This is pseudocode - adapt to your database
    """
    # YOUR SOLUTION HERE (pseudocode)
    """
    for _, row in df.iterrows():
        if row[keys].exists():
            UPDATE row in table_name WHERE keys = row[keys]
        else:
            INSERT row INTO table_name
    """
    pass


def problem_17_incremental_load(
    last_run: pd.Timestamp, 
    source_table: str
) -> pd.DataFrame:
    """
    Load only new/updated records since last run
    """
    # YOUR SOLUTION HERE
    query = f"""
        SELECT * FROM {source_table}
        WHERE updated_at > '{last_run}'
        OR created_at > '{last_run}'
    """
    # df = pd.read_sql(query, connection)
    return pd.DataFrame()


def problem_18_validate_schema(
    df: pd.DataFrame, 
    expected_schema: dict
) -> list:
    """
    Validate dataframe matches expected schema
    Returns list of validation errors
    """
    # YOUR SOLUTION HERE
    errors = []
    
    # Check required columns
    missing_cols = set(expected_schema.keys()) - set(df.columns)
    if missing_cols:
        errors.append(f"Missing columns: {missing_cols}")
    
    # Check data types
    for col, dtype in expected_schema.items():
        if col in df.columns:
            if not pd.api.types.is_dtype_equal(df[col].dtype, dtype):
                errors.append(f"Column '{col}' should be {dtype}, got {df[col].dtype}")
    
    return errors


def problem_19_change_data_capture(old_df: pd.DataFrame, new_df: pd.DataFrame) -> dict:
    """
    Detect changes between old and new versions of data
    Returns dict with 'inserts', 'updates', 'deletes'
    """
    # YOUR SOLUTION HERE
    old_keys = set(old_df['id'])
    new_keys = set(new_df['id'])
    
    inserts = new_df[~new_df['id'].isin(old_keys)]
    deletes = old_df[~old_df['id'].isin(new_keys)]
    
    # Updates: common keys but different values
    common_keys = old_keys & new_keys
    updates = []
    for key in common_keys:
        old_row = old_df[old_df['id'] == key].iloc[0]
        new_row = new_df[new_df['id'] == key].iloc[0]
        if not old_row.equals(new_row):
            updates.append(new_row)
    
    return {
        'inserts': inserts,
        'updates': pd.DataFrame(updates) if updates else pd.DataFrame(),
        'deletes': deletes
    }


# ==========================================
# LEVEL 5: SQL PATTERNS
# ==========================================

def problem_20_rank_within_group(df: pd.DataFrame) -> pd.DataFrame:
    """Add rank column within each group"""
    # YOUR SOLUTION HERE
    df['rank'] = df.groupby('department')['salary'].rank(
        method='dense',
        ascending=False
    )
    return df


def problem_21_running_total(df: pd.DataFrame, value_col: str) -> pd.Series:
    """Calculate running total"""
    # YOUR SOLUTION HERE
    return df[value_col].cumsum()


def problem_22_lag_lead_comparison(df: pd.DataFrame) -> pd.DataFrame:
    """Add previous and next period comparison"""
    # YOUR SOLUTION HERE
    df = df.sort_values('date')
    df['previous_value'] = df['value'].shift(1)
    df['next_value'] = df['value'].shift(-1)
    df['change'] = df['value'] - df['previous_value']
    df['change_pct'] = (df['change'] / df['previous_value'] * 100).round(2)
    return df


# ==========================================
# TEST YOUR SOLUTIONS
# ==========================================

def run_tests():
    print("=" * 60)
    print("Running Tests")
    print("=" * 60)
    
    # Test 1: Reverse string
    result = problem_1_reverse_string("hello")
    assert result == "olleh", f"Expected 'olleh', got {result}"
    print("✓ Test 1: Reverse string - PASSED")
    
    # Test 2: Palindrome
    result = problem_2_palindrome("A man a plan a canal Panama")
    assert result == True, f"Expected True, got {result}"
    print("✓ Test 2: Palindrome - PASSED")
    
    # Test 3: FizzBuzz
    result = problem_3_fizzbuzz(15)
    assert result[-1] == "FizzBuzz", f"Expected 'FizzBuzz', got {result[-1]}"
    print("✓ Test 3: FizzBuzz - PASSED")
    
    # Test 4: Find duplicates
    result = problem_4_find_duplicates([1, 2, 3, 2, 4, 3, 5])
    assert set(result) == {2, 3}, f"Expected {{2, 3}}, got {set(result)}"
    print("✓ Test 4: Find duplicates - PASSED")
    
    # Test 5: Remove duplicates
    result = problem_5_remove_duplicates_preserve_order([1, 2, 2, 3, 1, 4])
    assert result == [1, 2, 3, 4], f"Expected [1, 2, 3, 4], got {result}"
    print("✓ Test 5: Remove duplicates - PASSED")
    
    # Test 6: Two sum
    result = problem_6_two_sum([2, 7, 11, 15], 9)
    assert result == [0, 1], f"Expected [0, 1], got {result}"
    print("✓ Test 6: Two sum - PASSED")
    
    # Test 7: Flatten
    result = problem_7_flatten_nested_list([[1, 2], [3, 4]])
    assert result == [1, 2, 3, 4], f"Expected [1, 2, 3, 4], got {result}"
    print("✓ Test 7: Flatten nested list - PASSED")
    
    # Test 8: Group by key
    result = problem_8_group_by_key([('a', 1), ('b', 2), ('a', 3)])
    assert result == {'a': [1, 3], 'b': [2]}, f"Got {result}"
    print("✓ Test 8: Group by key - PASSED")
    
    # Test 9: Word frequency
    result = problem_9_word_frequency("hello world hello")
    assert result == {'hello': 2, 'world': 1}, f"Got {result}"
    print("✓ Test 9: Word frequency - PASSED")
    
    # Test 10: Merge intervals
    result = problem_10_merge_intervals([(1, 3), (2, 6), (8, 10)])
    assert result == [(1, 6), (8, 10)], f"Got {result}"
    print("✓ Test 10: Merge intervals - PASSED")
    
    # Test 11: Rank within group
    df = pd.DataFrame({
        'department': ['A', 'A', 'B', 'B'],
        'salary': [5000, 6000, 4500, 5500]
    })
    df = problem_20_rank_within_group(df)
    assert list(df['rank']) == [2, 1, 2, 1], f"Got {list(df['rank'])}"
    print("✓ Test 11: Rank within group - PASSED")
    
    print("\n" + "=" * 60)
    print("All tests passed! 🎉")
    print("=" * 60)


if __name__ == "__main__":
    run_tests()
