from abc import ABC, abstractmethod
import typing


class DataProcessor(ABC):
  @abstractmethod
  def validate(self, data: typing.Any) -> bool:

    
  @abstractmethod
  def ingest(self, data: typing.Any) -> None:
  
  
  def output(self) -> tuple[int, str]:


class NumericProcessor(DataProcessor):

class TextProcessor(DataProcessor):

class LogProcessor(DataProcessor):