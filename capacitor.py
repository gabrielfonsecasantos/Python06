from ex3 import TransformCreatureFactory
from ex3.creature import Creature
from ex3.transform_capability import TransformCapability


def test_creature(creature: Creature) -> None:
  if not isinstance(creature, TransformCapability):
    raise TypeError("Creature does not support transformation")
  print(creature.describe())
  print(creature.attack())
  print(creature.transform())
  print(creature.attack())
  print(creature.revert())


if __name__ == "__main__":
  factory = TransformCreatureFactory()
  base = factory.create_base()
  evolved = factory.create_evolved()

  print("Testing Creature with transform capability")
  print(" base:")
  test_creature(base)
  print(" evolved:")
  test_creature(evolved)


