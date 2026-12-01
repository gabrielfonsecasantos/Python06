from ex3 import CreatureFactory, FlameFactory, TransformCreatureFactory
from ex4 import AggressiveStrategy, BattleStrategy, NormalStrategy


def run_tournament(
    opponents: list[tuple[CreatureFactory, BattleStrategy]],
) -> None:
    """Make every opponent face every other opponent once."""
    print("Tournament ***")
    print(f"{len(opponents)} opponents involved")

    for i in range(len(opponents)):
        for j in range(i + 1, len(opponents)):
            factory_a, strategy_a = opponents[i]
            factory_b, strategy_b = opponents[j]
            creature_a = factory_a.create_base()
            creature_b = factory_b.create_base()

            print("\nBattle")
            print(creature_a.describe())
            print("vs.")
            print(creature_b.describe())
            print("now fight!")

            try:
                strategy_a.act(creature_a)
                strategy_b.act(creature_b)
            except ValueError as err:
                print(f"Battle error, aborting tournament: {err}")
                return


if __name__ == "__main__":
    flame_factory = FlameFactory()
    transform_factory = TransformCreatureFactory()
    normal = NormalStrategy()
    aggressive = AggressiveStrategy()

    print("Tournament 0 (basic)")
    print("[ (Flameling+Normal), (Shiftling+Aggressive) ]")
    run_tournament(
        [
            (flame_factory, normal),
            (transform_factory, aggressive),
        ]
    )

    print("\nTournament 1 (error)")
    print("[ (Shiftling+Aggressive), (Flameling+Aggressive) ]")
    run_tournament(
        [
            (transform_factory, aggressive),
            (flame_factory, aggressive),
        ]
    )