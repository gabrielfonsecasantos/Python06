from abc import ABC, abstractmethod
from ex3.creature import Creature
from ex3.transform_capability import TransformCapability


class BattleStrategy(ABC):
    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        """Return whether the creature is valid for this strategy."""

    @abstractmethod
    def act(self, creature: Creature) -> None:
        """Execute the strategy action on the given creature."""


class NormalStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        """Accept any creature."""
        return True

    def act(self, creature: Creature) -> None:
        """Perform a standard attack with the creature."""
        print(creature.attack())


class AggressiveStrategy(BattleStrategy):
    def is_valid(self, creature: Creature) -> bool:
        """Accept only creatures with transform capability."""
        return isinstance(creature, TransformCapability)

    def act(self, creature: Creature) -> None:
        """Transform, attack, and revert if the creature supports it."""
        if not isinstance(creature, TransformCapability):
            raise ValueError(
                f"Invalid Creature '{creature.name}' for this "
                f"aggressive strategy"
            )
        capable: TransformCapability = creature
        print(capable.transform())
        print(creature.attack())
        print(capable.revert())