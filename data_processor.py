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
    return(rank, data)

class NumericProcessor(DataProcessor):

class TextProcessor(DataProcessor):

class LogProcessor(DataProcessor):