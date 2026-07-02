from ex0.factories import CreatureFactory
from ex0.Creature import creature
from ex1.creatures import Sprouting, Bloomelle, Shiftling, Morphagon


class HealingCreatureFactory(CreatureFactory):
    def create_base(self) -> creature:
        return Sprouting()

    def create_evolved(self) -> creature:
        return Bloomelle()


class TransformCreatureFactory(CreatureFactory):
    def create_base(self) -> creature:
        return Shiftling()

    def create_evolved(self) -> creature:
        return Morphagon()
