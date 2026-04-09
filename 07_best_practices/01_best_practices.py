"""
==========================================
MODULE 07: Best Practices
==========================================

Topics:
- Type Hints
- Docstrings
- Testing (pytest)
- Logging
- Config Management
- SOLID Principles
- Git Workflow
"""

from typing import List, Dict, Optional, Any, Union
import logging
import yaml
import os

# ==========================================
# 1. TYPE HINTS (Python 3.5+)
# ==========================================

# WITHOUT type hints (hard to maintain)
def process_data(data, config):
    result = []
    for item in data:
        if item["value"] > config["limit"]:
            result.append(item["name"])
    return result

# WITH type hints (clear and documented)
def process_data(
    data: List[Dict[str, Any]],
    config: Dict[str, float]
) -> List[str]:
    """
    Process data filtering by limit.

    Args:
        data: List of dictionaries with 'name' and 'value' fields
        config: Dictionary with 'limit' key

    Returns:
        List of names that meet the criteria

    Raises:
        ValueError: If limit is not positive
    """
    if config.get("limit", 0) <= 0:
        raise ValueError("limit must be positive")

    result: List[str] = []
    for item in data:
        if item.get("value", 0) > config["limit"]:
            result.append(item["name"])

    return result


# Useful typing generics
def func_with_generics(
    items: List[int],
    mapping: Dict[str, float],
    optional: Optional[str] = None,
    union: Union[str, int, None] = None
) -> tuple[List[int], Dict[str, float]]:
    """Example of various types"""
    return items, mapping


# Type aliases (more readable)
UserId = int
UserData = Dict[str, Union[str, int, float]]

def get_user(user_id: UserId) -> UserData:
    """Get user by ID"""
    return {"id": user_id, "name": "Example"}


# ==========================================
# 2. DOCSTRINGS
# ===========================================

def calculate_bmi(weight: float, height: float) -> float:
    """
    Calculate Body Mass Index (BMI).

    Args:
        weight: Weight in kilograms (kg)
        height: Height in meters (m)

    Returns:
        Calculated BMI (weight / height²)

    Examples:
        >>> calculate_bmi(70, 1.75)
        22.86

    Notes:
        - BMI < 18.5: Underweight
        - 18.5 <= BMI < 25: Normal weight
        - 25 <= BMI < 30: Overweight
        - BMI >= 30: Obesity
    """
    if weight <= 0 or height <= 0:
        raise ValueError("weight and height must be positive")
    return weight / (height ** 2)


class DataProcessor:
    """
    Data processor with logging and validation.

    Attributes:
        logger: Logger for recording operations
        config: Processor configurations

    Example:
        >>> processor = DataProcessor({"debug": True})
        >>> processor.process([{"id": 1, "value": 100}])
    """

    def __init__(self, config: Dict[str, Any]):
        """
        Initialize the processor.

        Args:
            config: Configuration dictionary
        """
        self.config = config
        self.logger = logging.getLogger(__name__)

    def process(self, data: List[Dict]) -> List[Dict]:
        """
        Process a list of data.

        Args:
            data: List of records to process

        Returns:
            List of processed records
        """
        self.logger.info(f"Processing {len(data)} records")
        return [self._process_record(r) for r in data]

    def _process_record(self, record: Dict) -> Dict:
        """Process a single record (private)"""
        return record


# ==========================================
# 3. TESTS WITH PYTEST
# ===========================================

# Test structure
# tests/
#   __init__.py
#   test_data_processing.py

# test_data_processing.py

"""
Tests for the data processing module.
"""

import pytest
from datetime import datetime

# Fixtures (reusable test data)
@pytest.fixture
def sample_data():
    """Sample data for tests"""
    return [
        {"id": 1, "name": "Ana", "value": 100},
        {"id": 2, "name": "Bruno", "value": 200},
        {"id": 3, "name": "Carlos", "value": 150},
    ]

@pytest.fixture
def sample_config():
    return {"limit": 120}


# Basic tests
def test_calculate_bmi():
    """Basic test of pure function"""
    assert round(calculate_bmi(70, 1.75), 2) == 22.86
    assert calculate_bmi(50, 1.60) == pytest.approx(19.53, rel=0.01)


def test_calculate_bmi_error():
    """Exception test"""
    with pytest.raises(ValueError):
        calculate_bmi(-70, 1.75)


# Tests with fixtures
def test_process_data_filtering(sample_data, sample_config):
    """Test data filtering"""
    result = process_data(sample_data, sample_config)
    assert len(result) == 2
    assert "Bruno" in result
    assert "Ana" in result


def test_process_data_empty():
    """Test with empty list"""
    result = process_data([], {"limit": 100})
    assert result == []


# Parametrized tests (multiple scenarios)
@pytest.mark.parametrize("weight,height,expected", [
    (70, 1.75, 22.86),
    (50, 1.60, 19.53),
    (90, 1.80, 27.78),
])
def test_calculate_bmi_parametrized(weight, height, expected):
    """Test multiple BMI values"""
    assert round(calculate_bmi(weight, height), 2) == expected


# Test specific exceptions
def test_division_by_zero():
    with pytest.raises(ZeroDivisionError):
        1 / 0


# ==========================================
# 4. LOGGING
# ===========================================

def setup_logger(name: str, level: int = logging.INFO) -> logging.Logger:
    """
    Setup logger with consistent formatting.
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)

    # Console handler
    console = logging.StreamHandler()
    console.setLevel(level)

    # Formatter
    formatter = logging.Formatter(
        fmt="%(asctime)s | %(levelname)-8s | %(name)s:%(lineno)d | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )
    console.setFormatter(formatter)

    logger.addHandler(console)
    return logger


# Example usage
def example_logging():
    logger = setup_logger(__name__)

    logger.debug("Debug message (verbose)")
    logger.info("Informational message")
    logger.warning("Warning - something unexpected")
    logger.error("Error occurred")
    logger.critical("Critical error!")

    # With extra context
    logger.info("Processing user %s, ID: %d", "Ana", 123)


# ==========================================
# 5. CONFIG MANAGEMENT
# ===========================================

# config.yaml
"""
database:
  host: localhost
  port: 5432
  name: sales_db
  user: admin
  password: secret

etl:
  batch_size: 1000
  retry_attempts: 3
  timeout_seconds: 300

logging:
  level: INFO
  format: "%(asctime)s | %(levelname)s | %(message)s"
"""

def load_config(config_path: str = "config.yaml") -> Dict[str, Any]:
    """
    Load configuration from YAML file.
    """
    with open(config_path, "r") as f:
        config = yaml.safe_load(f)
    return config


def get_env_or_default(key: str, default: str) -> str:
    """
    Get environment variable with default value.
    """
    return os.getenv(key, default)


# Example config with validation
class Config:
    """Configuration with type validation"""

    def __init__(self, config_dict: Dict[str, Any]):
        self.batch_size: int = config_dict.get("etl", {}).get("batch_size", 100)
        self.host: str = config_dict.get("database", {}).get("host", "localhost")
        self.port: int = config_dict.get("database", {}).get("port", 5432)
        self._validate()

    def _validate(self):
        if self.batch_size <= 0:
            raise ValueError("batch_size must be positive")
        if self.port < 1 or self.port > 65535:
            raise ValueError("port must be between 1 and 65535")


# ==========================================
# 6. SOLID PRINCIPLES (summary)
# ===========================================

# S - Single Responsibility Principle
# A class/function should have only one responsibility

# BAD: Mixes responsibilities
class UserManager:
    def create_user(self, data):
        # create user
        pass
    def send_email(self, message):
        # send email
        pass

# GOOD: Separate responsibilities
class UserService:
    def create_user(self, data):
        # create user
        pass

class EmailService:
    def send_email(self, message):
        # send email
        pass


# O - Open/Closed Principle
# Entities should be OPEN for extension, CLOSED for modification

# BAD: Modifies existing class
def calculate_area_square(side):
    return side * side

def calculate_area_circle(radius):
    return 3.14159 * radius * radius

# GOOD: Extends without modifying
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Square(Shape):
    def __init__(self, side):
        self.side = side
    def area(self):
        return self.side * self.side

# Now I can add Triangle, Circle, etc. without modifying Square


# L - Liskov Substitution Principle
# Objects of a derived class should be able to replace objects of the base class


# D - Dependency Inversion Principle
# Depend on abstractions, not on concrete implementations

# BAD: Depends on concrete implementation
class MySQLDatabase:
    def connect(self):
        pass

class UserService:
    def __init__(self):
        self.db = MySQLDatabase()  # Strong coupling

# GOOD: Depends on abstraction
class Database(ABC):
    @abstractmethod
    def connect(self):
        pass

class MySQLDatabase(Database):
    def connect(self):
        pass

class UserService:
    def __init__(self, db: Database):  # Dependency injection
        self.db = db


# ==========================================
# EXERCISES
# ===========================================

def exercise_1():
    """
    Add type hints to this function:
    """
    # Implement the version with type hints
    def filter_and_sort(items, key, descending):
        filtered = [x for x in items if x[key] is not None]
        return sorted(filtered, key=lambda x: x[key], reverse=descending)

    return filter_and_sort


def exercise_2():
    """
    Write a pytest test for the calculate_bmi function
    """
    test_cases = [
        (70, 1.75, 22.86),
        (80, 1.80, 24.69),
        (60, 1.65, 22.04),
    ]

    for weight, height, expected in test_cases:
        result = round(calculate_bmi(weight, height), 2)
        assert result == pytest.approx(expected, rel=0.01), \
            f"BMI({weight}, {height}) = {result}, expected {expected}"


if __name__ == "__main__":
    print("=" * 50)
    print("MODULE 07: Best Practices")
    print("=" * 50)

    exercise_2()
    print("Tests passed!")
