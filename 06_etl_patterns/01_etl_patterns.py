"""
==========================================
MODULE 06: ETL Patterns
==========================================

Topics:
- What is ETL
- Extract
- Transform
- Load
- Incremental loads
- Idempotency
- Data validation
- Logging
"""

import logging
from datetime import datetime, timedelta
from typing import Any, Dict, List, Optional, Callable
import hashlib

# ==========================================
# 1. BASIC ETL STRUCTURE
# ==========================================

class ETLPipeline:
    """
    Basic ETL pipeline template
    """

    def __init__(self, name: str, config: Dict[str, Any]):
        self.name = name
        self.config = config
        self.logger = self._setup_logger()

    def _setup_logger(self) -> logging.Logger:
        """Setup logging"""
        logger = logging.getLogger(self.name)
        logger.setLevel(logging.INFO)
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        return logger

    def extract(self, source: str) -> List[Dict]:
        """Extract data from source"""
        self.logger.info(f"Extracting data from: {source}")
        # Implement extraction logic
        data = []
        self.logger.info(f"Extracted {len(data)} records")
        return data

    def transform(self, data: List[Dict]) -> List[Dict]:
        """Transform data"""
        self.logger.info(f"Transforming {len(data)} records")
        transformed = []

        for record in data:
            try:
                # Apply transformations
                clean_record = self._clean_record(record)
                if clean_record:
                    transformed.append(clean_record)
            except Exception as e:
                self.logger.warning(f"Error transforming record: {e}")
                continue

        self.logger.info(f"After transformation: {len(transformed)} records")
        return transformed

    def _clean_record(self, record: Dict) -> Optional[Dict]:
        """Clean a record"""
        # Remove nulls
        record = {k: v for k, v in record.items() if v is not None}

        # Normalize strings
        if "name" in record:
            record["name"] = record["name"].strip().upper()

        # Validate required fields
        required_fields = ["id", "date"]
        for field in required_fields:
            if field not in record or not record[field]:
                return None

        return record

    def load(self, data: List[Dict], destination: str) -> int:
        """Load data to destination"""
        self.logger.info(f"Loading {len(data)} records to: {destination}")
        loaded = 0

        for record in data:
            try:
                # Implement load logic (INSERT, etc.)
                self._insert_record(record)
                loaded += 1
            except Exception as e:
                self.logger.error(f"Error loading record: {e}")
                continue

        self.logger.info(f"Loaded {loaded} records")
        return loaded

    def _insert_record(self, record: Dict):
        """Insert a record into destination (stub)"""
        pass

    def run(self, source: str, destination: str) -> Dict[str, int]:
        """Run the complete pipeline"""
        self.logger.info(f"Starting pipeline: {self.name}")

        start_time = datetime.now()

        # Extract
        raw_data = self.extract(source)

        # Transform
        clean_data = self.transform(raw_data)

        # Load
        loaded_count = self.load(clean_data, destination)

        duration = (datetime.now() - start_time).total_seconds()

        result = {
            "extracted": len(raw_data),
            "transformed": len(clean_data),
            "loaded": loaded_count,
            "duration_seconds": duration
        }

        self.logger.info(f"Pipeline completed: {result}")
        return result


# ==========================================
# 2. INCREMENTAL LOAD
# ===========================================

class IncrementalETL:
    """
    ETL with incremental load
    Saves the last run state to process only new data
    """

    def __init__(self, state_file: str = ".etl_state.json"):
        self.state_file = state_file
        self.last_run = self._load_state()

    def _load_state(self) -> Optional[datetime]:
        """Load the timestamp of the last run"""
        import json
        try:
            with open(self.state_file, "r") as f:
                state = json.load(f)
                return datetime.fromisoformat(state["last_run"])
        except FileNotFoundError:
            return None

    def _save_state(self, timestamp: datetime):
        """Save the current timestamp"""
        import json
        with open(self.state_file, "w") as f:
            json.dump({"last_run": timestamp.isoformat()}, f)

    def extract_incremental(self, source: str) -> List[Dict]:
        """
        Extract only new data (since last run)
        """
        if self.last_run is None:
            # First run: load everything
            self.logger.info("First run: loading complete history")
            return self._full_extract(source)
        else:
            # Incremental load: only new data
            self.logger.info(f"Loading data since: {self.last_run}")
            return self._incremental_extract(source, self.last_run)

    def _full_extract(self, source: str) -> List[Dict]:
        """Extract all data"""
        return []

    def _incremental_extract(self, source: str, since: datetime) -> List[Dict]:
        """Extract only new data"""
        # Example: SELECT * FROM table WHERE updated_at > :last_run
        return []

    def run(self, source: str):
        """Run the incremental pipeline"""
        data = self.extract_incremental(source)

        if not data:
            self.logger.info("No new data to process")
            return

        # Process data
        processed = self.transform(data)

        # Load
        self.load(processed)

        # Save state
        self._save_state(datetime.now())


# ==========================================
# 3. IDEMPOTENCY
# ===========================================

class IdempotentETL:
    """
    Idempotent ETL: can be run multiple times without duplicating data
    """

    def __init__(self):
        self.processed_ids = set()

    def _get_record_hash(self, record: Dict) -> str:
        """
        Generate unique hash for the record
        Used to detect duplicates
        """
        # Combine important fields to generate hash
        key_fields = [str(record.get(f, "")) for f in ["id", "date", "amount"]]
        key_string = "|".join(key_fields)
        return hashlib.md5(key_string.encode()).hexdigest()

    def transform(self, data: List[Dict]) -> List[Dict]:
        """
        Transform and remove duplicates based on hash
        """
        unique_records = []
        seen_hashes = set()

        for record in data:
            record_hash = self._get_record_hash(record)

            if record_hash not in seen_hashes:
                unique_records.append(record)
                seen_hashes.add(record_hash)

        self.logger.info(f"After deduplication: {len(unique_records)} of {len(data)}")
        return unique_records

    def load(self, data: List[Dict], destination: str, batch_size: int = 1000):
        """
        Load in batches (more efficient)
        """
        total = len(data)
        for i in range(0, total, batch_size):
            batch = data[i:i + batch_size]
            self._batch_insert(batch, destination)
            self.logger.info(f"Loaded {min(i + batch_size, total)}/{total}")


# ==========================================
# 4. DATA VALIDATION
# ===========================================

class DataValidator:
    """
    Data validation before load
    """

    @staticmethod
    def validate_schema(
        data: List[Dict],
        required_fields: List[str],
        field_types: Dict[str, type]
    ) -> tuple[bool, List[str]]:
        """
        Validate data schema
        Returns: (is_valid, list_of_errors)
        """
        errors = []

        for i, record in enumerate(data):
            # Check required fields
            for field in required_fields:
                if field not in record:
                    errors.append(f"Row {i}: field '{field}' is missing")

                # Check types
                if field in record and record[field] is not None:
                    expected_type = field_types.get(field)
                    if expected_type and not isinstance(record[field], expected_type):
                        errors.append(
                            f"Row {i}: field '{field}' "
                            f"expected {expected_type}, "
                            f"got {type(record[field])}"
                        )

        return len(errors) == 0, errors

    @staticmethod
    def validate_business_rules(data: List[Dict]) -> tuple[bool, List[str]]:
        """
        Validate business rules
        """
        errors = []

        for i, record in enumerate(data):
            # Example: amount cannot be negative
            if "amount" in record and record["amount"] < 0:
                errors.append(f"Row {i}: negative amount ({record['amount']})")

            # Example: date cannot be in the future
            if "date" in record:
                if record["date"] > datetime.now():
                    errors.append(f"Row {i}: date in the future ({record['date']})")

            # Example: email must contain @
            if "email" in record and "@" not in str(record["email"]):
                errors.append(f"Row {i}: invalid email ({record['email']})")

        return len(errors) == 0, errors


# ==========================================
# 5. COMPLETE PIPELINE EXAMPLE
# ===========================================

class SalesETL(ETLPipeline):
    """
    Complete sales ETL example
    """

    def __init__(self, config: Dict[str, Any]):
        super().__init__("SalesETL", config)

    def _clean_record(self, record: Dict) -> Optional[Dict]:
        """Specific cleaning for sales"""
        # Check required fields
        if not record.get("sale_id") or not record.get("amount"):
            self.logger.debug(f"Record ignored (required fields): {record}")
            return None

        # Clean string
        if "client_name" in record:
            record["client_name"] = record["client_name"].strip().upper()

        # Convert types
        record["amount"] = float(record["amount"])
        record["quantity"] = int(record.get("quantity", 1))

        # Calculate derived field
        record["revenue"] = record["amount"] * record["quantity"]

        # Format date
        if "date" in record and isinstance(record["date"], str):
            record["date"] = datetime.strptime(record["date"], "%Y-%m-%d")

        return record


# ==========================================
# EXERCISES
# ===========================================

def exercise_1():
    """
    Implement a function that calculates the idempotency hash
    for a sales transaction.
    The hash must include: sale_id, date, amount, client_id
    """
    import hashlib
    import json

    def calculate_idempotency_hash(sale_id: str, date: str, amount: float, client_id: str) -> str:
        key_string = f"{sale_id}|{date}|{amount}|{client_id}"
        return hashlib.sha256(key_string.encode()).hexdigest()

    # Test
    hash1 = calculate_idempotency_hash("V001", "2024-01-01", 100.0, "C001")
    hash2 = calculate_idempotency_hash("V001", "2024-01-01", 100.0, "C001")
    hash3 = calculate_idempotency_hash("V002", "2024-01-01", 100.0, "C001")

    assert hash1 == hash2, "Hashes must be equal for same data"
    assert hash1 != hash3, "Hashes must be different for different data"

    return hash1


def exercise_2():
    """
    Implement schema validation
    """
    data = [
        {"id": 1, "name": "Ana", "age": "25"},  # age as string
        {"id": 2, "name": "Bruno"},  # missing age
        {"id": 3, "name": "Carlos", "age": 30},  # OK
    ]

    required_fields = ["id", "name", "age"]
    field_types = {"id": int, "name": str, "age": int}

    is_valid, errors = DataValidator.validate_schema(data, required_fields, field_types)

    return is_valid, errors


if __name__ == "__main__":
    print("=" * 50)
    print("MODULE 06: ETL Patterns")
    print("=" * 50)

    print(f"\nExercise 1 - Hash: {exercise_1()}")
    print(f"\nExercise 2 - Validation:")
    is_valid, errors = exercise_2()
    print(f"  Valid: {is_valid}")
    for err in errors:
        print(f"  - {err}")
