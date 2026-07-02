from ex0 import FlameFactory, AquaFactory
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex2 import NormalStrategy, AgressiveStrategy, DefensiveStrategy, BattleStrategy, InvalidException

def battle_opponents(opponents: list[tuple[BattleStrategy, BattleStrategy]]) -> None:
    print(f"** Tournament **\n {len(opponents)} opponents involved")
    for i in range(len(opponents)):
        for j in range(i + 1, len(opponents)):
            creature1, strategy1 = opponents[i]
            creature2, strategy2 = opponents[j]

            print(f"* battle * {creature1.name} vs {creature2.name} now fight!")

            try:
                if not strategy1.is_valid(creature1) or not strategy2.is_valid(creature2):
                    raise InvalidException("Invalid strategy for one of the creatures")
                print(strategy1.act(creature1))
                print(strategy2.act(creature2))
            except InvalidException as e:
                print(f"Battle error, aborting tournament: {e}")
                return
            

if __name__ == "__main__":
    flame_factory = FlameFactory()
    aqua_factory = AquaFactory()
    heal_factory = HealingCreatureFactory()
    transform_factory = TransformCreatureFactory()

    normal = NormalStrategy()
    aggressive = AgressiveStrategy()
    defensive = DefensiveStrategy()

    print("Tournament 0 (basic)")
    print("[ (Flameling+Normal), (Healing+Defensive) ]")
    opponent_0 = [
        (flame_factory.create_base(), normal),
        (heal_factory.create_base(), defensive)
    ]
    battle_opponents(opponent_0)

    print("\nTournament 1 (error)")
    print("[ (Flameling+Aggressive), (Healing+Defensive) ]")
    opponent_1 = [
        (flame_factory.create_base(), aggressive),
        (heal_factory.create_base(), defensive)
    ]
    battle_opponents(opponent_1)

    print("\nTournament 2 (multiple)")
    print("[ (Aquabub+Normal), (Healing+Defensive), (Transform+Aggressive) ]")
    opponent_2 = [
        (aqua_factory.create_base(), normal),
        (heal_factory.create_base(), defensive),
        (transform_factory.create_base(), aggressive)
    ]
    battle_opponents(opponent_2)