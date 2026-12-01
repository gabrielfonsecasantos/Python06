from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):

    def __init__(self) -> None:
        """Initializes internal storage, rank counter, and processed counter"""
        self.storage: list[str] = []
        self.rank: int = 0
        self.total_processed: int = 0
        self.name: str = "Data Processor"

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
    def __init__(self) -> None:
        super().__init__()
        self.name: str = "Numeric Processor"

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
            self.total_processed += 1


class TextProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()
        self.name: str = "Text Processor"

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
            self.total_processed += 1


class LogProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()
        self.name: str = "Log Processor"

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
            self.total_processed += 1


class DataStream:
    """Receives a stream of data containing different types

    and routes each element to the appropriate data processor
    using polymorphic behavior."""

    def __init__(self) -> None:
        self.processors: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        """Registers a new data processor to process the data stream"""
        if isinstance(proc, DataProcessor):
            self.processors.append(proc)

    def process_stream(self, stream: list[Any]) -> None:
        """Routes each stream element to a matching registered processor"""
        for item in stream:
            for proc in self.processors:
                if proc.validate(item):
                    proc.ingest(item)  # type: ignore[arg-type]
                    break
            else:
                print(
                    f"DataStream error - Can't process "
                    f"element in stream: {item}"
                )

    def print_processors_stats(self) -> None:
        """Prints statistics for all registered processors"""
        if not self.processors:
            print("No processor found, no data")
            return
        for proc in self.processors:
            total = proc.total_processed
            remaining = len(proc.storage)
            print(
                f"{proc.name}: total {total} items processed, "
                f"remaining {remaining} on processor"
            )


if __name__ == "__main__":
    print("=== Code Nexus - Data Stream ===\n")
    data_stream = DataStream()
    print("DataStream statistics")
    data_stream.print_processors_stats()

    numeric_processor = NumericProcessor()
    print("\nRegistering Numeric Processor")
    data_stream.register_processor(numeric_processor)

    data: list[Any] = [
        "Hello world",
        [3.14, -1, 2.71],
        [
            {
                "log_level": "WARNING",
                "log_message": "Telnet access! Use ssh instead",
            },
            {
                "log_level": "INFO",
                "log_message": "User wil is connected",
            },
        ],
        42,
        ["Hi", "five"],
    ]
    data_stream.process_stream(data)
    print("\nDataStream statistics")
    data_stream.print_processors_stats()