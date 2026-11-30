from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):

    def __init__(self) -> None:
        """Initializes internal storage and rank counter"""
        self.storage: list[str] = []
        self.rank: int = 0

    def rank_counter(self) -> int:
        rank: int = self.rank
        self.rank += 1
        return rank

    @abstractmethod
    def validate(self, data: Any) -> bool:
        """Check if the data is valid for this processor"""

    @abstractmethod
    def ingest(self, data: Any) -> None:
        """Ingest valid data into internal storage"""

    def output(self) -> tuple[int, str]:
        """Extract the oldest piece of data store in the processor and its rank

        The data is later removed.
        """
        if not self.storage:
            raise IndexError("No data available")
        data = self.storage.pop(0)
        rank = self.rank_counter()
        return (rank, data)


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        """Checks if data is an int/float (not bool) or a list of them."""

        if isinstance(data, (int, float)) and not isinstance(data, bool):
            return True

        if isinstance(data, list) and all(
            isinstance(item, (int, float)) and not isinstance(item, bool)
            for item in data
        ):
            return True
        return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        """Converts and stores int, float, or list of int/float as str"""

        if not self.validate(data):
            raise ValueError("Got exception: Improper numeric data")
        items: list[int | float] = data if isinstance(data, list) else [data]
        for item in items:
            self.storage.append(str(item))


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        """Check if data is a str or a list containing only str items."""

        if isinstance(data, str):
            return True

        if isinstance(data, list) and all(
            isinstance(item, str) for item in data
        ):
            return True
        return False

    def ingest(self, data: str | list[str]) -> None:
        """Store a single str or each element from a list of str."""

        if not self.validate(data):
            raise ValueError("Got an exception: Improper str data")
        items: list[str] = data if isinstance(data, list) else [data]
        for item in items:
            self.storage.append(item)


class LogProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        """Check if data is a dict with str keys/values or a list of them."""

        if isinstance(data, dict) and all(
            isinstance(key, str) for key in data.keys()) and all(
                isinstance(value, str) for value in data.values()
        ):
            return True

        if isinstance(data, list) and all(
            isinstance(item, dict) and all(
                isinstance(key, str) for key in item.keys()
            ) and all(
                isinstance(value, str) for value in item.values()
            )
            for item in data
        ):
            return True
        return False

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        """Format valid log entries as 'LEVEL: message' and store them."""

        if not self.validate(data):
            raise ValueError("Got an exception: Improper log data")
        entries: list[dict[str, str]] = (
            data if isinstance(data, list) else [data]
        )
        for entry in entries:
            level = entry.get("log_level", "INFO")
            message = entry.get("log_message", "")
            self.storage.append(f"{level}: {message}")


if __name__ == "__main__":
    print("=== Code Nexus - Data Processor ===\n")
    print("Testing Numeric Processor...")
    numeric_processor = NumericProcessor()
    input_num: int = 42
    input_text: str = "Hello"
    val_number = numeric_processor.validate(42)
    val_text = numeric_processor.validate(input_text)
    print(f"Trying to validate input '{input_num}': {val_number}")
    print(f"Trying to validate input '{input_text}': {val_text}")
    try:
        foo: str = "foo"
        print(f"Test invalid ingestion of string '{foo}' without prior "
              "validation:")
        numeric_processor.ingest(foo)
    except ValueError as e:
        print(e)
    num_list: list[int | float] = [1, 2, 3, 4, 5]
    print(f"Processing data: {num_list}")
    numeric_processor.ingest(num_list)
    print("Extracting 3 values...")
    for _ in range(3):
        result = numeric_processor.output()
        rank, value = result
        print(f"Numeric value {rank}: {value}")

    print("\nTesting Text Processor...")
    text_processor = TextProcessor()
    val_num2 = text_processor.validate(input_num)
    print(f"Trying to validate input {input_num}: {val_num2}")
    string_list: list[str] = ["Hello", "Nexus", "World"]
    print(f"Processing data: {string_list}")
    print("Extracting 1 value...")
    text_processor.ingest(string_list)
    extraction: tuple[int, str] = text_processor.output()
    rank_str, value_str = extraction
    print(f"Text value {rank_str}: {value_str}")

    print("\nTesting Log Processor...")
    log_processor = LogProcessor()
    log_input_test = "Hello"
    log_processor_validate = log_processor.validate(log_input_test)
    print(f"Trying to validate input '{log_input_test}': "
          f"{log_processor_validate}")
    log: list[dict[str, str]] = [
        {'log_level': 'NOTICE', 'log_message': 'Connection to server'},
        {'log_level': 'ERROR', 'log_message': 'Unauthorized access!!'}
    ]
    print(f"Processing data: {log}")
    log_processor.ingest(log)
    print("Extracting 2 values...")
    for _ in range(2):
        log_output = log_processor.output()
        number, content = log_output
        print(f"Log entry {number}: {content}")