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
        if len(self.storage) == 0:
            data = self.storage.pop(0)
        else:
            raise IndexError("No data available")
        rank = self.rank_counter()
        print(f"{data}, {rank}")
        return (rank, data)


class NumericProcessor(DataProcessor):
    def validate(self, data: int | float | list[int | float]) -> bool:

        if isinstance(data, int):
            return True

        if isinstance(data, float):
            return True

        if isinstance(data, list) and all(
            isinstance(item, (int, float)) and not isinstance(item, bool)
            for item in data
        ):
            return True
        return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Got exception: Improper numeric data")
        items: list[int | float] = data if isinstance(data, list) else [data]
        for item in items:
            self.storage.append(str(item))


class TextProcessor(DataProcessor):
    def validate(self, data: str | list[str]) -> bool:
        if isinstance(data, str):
            return True

        if isinstance(data, list) and all(
            isinstance(item, str) for item in data
        ):
            return True
        return False

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Got an exception: Improper str data")
        items: list[str] = data if isinstance(data, list) else [data]
        for item in items:
            self.storage.append(item)


class LogProcessor(DataProcessor):
    def validate(self, data: dict[str:str] | list[dict[str:str]]):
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

    def ingest(
        self, data: dict[str, str] | list[dict[str, str]]
    ) -> None:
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
    log_processor = LogProcessor()

    valid_log = {"log_level": "INFO", "log_message": "System ready"}
    invalid_log = "not a dict"

    print("Valid log:", log_processor.validate(valid_log))
    print("Invalid log:", log_processor.validate(invalid_log))
