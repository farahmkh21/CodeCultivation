#!/usr/bin/env python3
from typing import Type, TypeVar

T = TypeVar("T", bound="Plant")


class Plant:

    class Stats:

        def __init__(self) -> None:
            self.grow_calls: int = 0
            self.age_calls: int = 0
            self.show_calls: int = 0

    def __init__(self, name: str, height: float, age: int) -> None:
        self._name: str = name
        self._height: float = 0.0
        self._age: int = 0
        self.stats: Plant.Stats = self.Stats()
        self.set_height(height)
        self.set_age(age)

    def show(self) -> None:
        self.stats.show_calls += 1
        print(f"{self._name}:  {self._height:.1f}cm, {self._age} days old")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def set_height(self, value: float) -> None:
        if value < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = float(value)

    def set_age(self, value: int) -> None:
        if value < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = int(value)

    def age_one_day(self) -> None:
        self.stats.age_calls += 1
        self._age += 1

    def grow(self, value: float) -> None:
        self.stats.grow_calls += 1
        self._height += value

    @staticmethod
    def is_older_than_year(age: int) -> bool:
        return age > 365

    @classmethod
    def create_anonymous(cls: Type[T]) -> T:
        return cls("Unknown plant", 0.0, 0)


class Flower(Plant):

    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color: str = color
        self._is_blooming: bool = False

    def show(self) -> None:
        super().show()
        print(f"Color:  {self.color}")
        if self._is_blooming:
            print(f"{self._name} is blooming beautifully!")
        else:
            print(f"{self._name} has not bloomed yet")

    def bloom(self) -> None:
        self._is_blooming = True


class Tree(Plant):

    def __init__(
        self, name: str, height: float, age: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter: float = float(trunk_diameter)
        self.shade_calls: int = 0

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter:  {self.trunk_diameter:.1f}cm")

    def produce_shade(self) -> None:
        self.shade_calls += 1
        print(
            f"Tree {self._name} now produces a shade of "
            f"{self._height:.1f}cm long and {self.trunk_diameter:.1f}cm wide."
        )


class Seed(Flower):

    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age, color)
        self.seeds_count: int = 0


def display_stats(plant_obj: Plant) -> None:
    print(f"[statistics for {plant_obj._name}]")
    print(
        f"Stats:  {plant_obj.stats.grow_calls} grow, "
        f"{plant_obj.stats.age_calls} age, "
        f"{plant_obj.stats.show_calls} show"
    )
    if hasattr(plant_obj, "shade_calls"):
        shade: int = getattr(plant_obj, "shade_calls")
        print(f"{shade} shade")


def main() -> None:
    print("=== Garden statistics ===")
    print("--- Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.is_older_than_year(30)}")
    print(f"Is 400 days more than a year? -> {Plant.is_older_than_year(400)}")
    print()

    print("=== Flower ===")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    display_stats(rose)

    print("[asking the rose to grow and bloom]")
    rose.grow(8.0)
    rose.bloom()
    rose.show()
    display_stats(rose)
    print()

    print("=== Tree ===")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    display_stats(oak)

    print("[asking the oak to produce shade]")
    oak.produce_shade()
    display_stats(oak)
    print()

    print("=== Seed ===")
    sunflower = Seed("Sunflower", 80.0, 45, "yellow")
    sunflower.show()
    print(f"Seeds:  {sunflower.seeds_count}")

    print("[make sunflower grow, age and bloom]")
    sunflower.grow(30.0)
    sunflower.age_one_day()
    sunflower.bloom()
    sunflower.seeds_count = 42
    sunflower.show()
    print(f"Seeds:  {sunflower.seeds_count}")
    display_stats(sunflower)
    print()

    print("=== Anonymous ===")
    anon_plant = Plant.create_anonymous()
    anon_plant.show()
    display_stats(anon_plant)


if __name__ == "__main__":
    main()
