from abc import ABC, abstractmethod


class TransformCapability(ABC):
    def __init__(self) -> None:
        self.transformed: bool = False

    @abstractmethod
    def transform(self) -> str:
        """Transforms a creature"""

    @abstractmethod
    def revert(self) -> str:
        """Reverts the transformation of a creature"""