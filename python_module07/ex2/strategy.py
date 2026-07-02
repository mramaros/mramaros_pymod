from abc import ABC, abstractmethod
from typing import TYPE_CHECKING
from ex0.Creature import creature
from ex1.capabilities import TransformCapability
from ex1.capabilities import HealCapability

if TYPE_CHECKING:
    pass


class InvalidException(Exception):
    pass


class BattleStrategy(ABC):
    @abstractmethod
    def is_valid(self, creature: 'creature') -> bool:
        pass

    @abstractmethod
    def act(self, creature: 'creature') -> str:
        pass


class NormalStrategy(BattleStrategy):
    def is_valid(self, creature: 'creature') -> bool:
        return True

    def act(self, creature: 'creature') -> str:
        return creature.attack()


class AgressiveStrategy(BattleStrategy):
    def is_valid(self, creature: 'creature') -> bool:
        return isinstance(creature, TransformCapability)

    def act(self, creature: "creature") -> str:
        if not self.is_valid(creature):
            raise InvalidException(
                f"Invalide creature '{creature.name}' for this agressive strategy"
            )

        result = []
        result.append(creature.transform())
        result.append(creature.attack())
        result.append(creature.revert())
        return '\n'.join(result)


class DefensiveStrategy(BattleStrategy):
    def is_valid(self, creature: 'creature') -> bool:
        return isinstance(creature, HealCapability)

    def act(self, creature: 'creature') -> str:
        if not self.is_valid(creature):
            raise InvalidException(
                f"Invalide creature '{creature.name}' for this defensive strategy"
            )

        result = []
        result.append(creature.attack())
        result.append(creature.heal())

        return '\n'.join(result)
