#!/usr/bin/env python3
class Plant:

    def __init__(self) -> None:
        self.name: str = " "
        self.height: float = 0.0
        self.age: int = 0

    def show(self) -> None:
        print(f"{self.name}:  {self.height:.1f}cm, {self.age} days old")

    def age_one_day(self) -> None:
        self.age += 1

    def grow(self, value: float) -> None:
        self.height += value


def main() -> None:
    print("=== Garden Plant Growth ===")
    rose = Plant()
    rose.name = "Rose"
    rose.height = 25.0
    rose.age = 30

    initial_length: float = rose.height
    rose.show()

    for day in range(1, 8):
        print(f"=== Day {day} ===")
        rose.grow(0.8)
        rose.age_one_day()
        rose.show()

    total_growth: float = round(rose.height - initial_length, 1)
    print(f"Growth this week: {total_growth}cm")


if __name__ == "__main__":
    main()
