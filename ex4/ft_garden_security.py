#!/usr/bin/env python3
class Plant:

    def __init__(self, name: str, height: float, age: int) -> None:
        self._name: str = name
        self._height: float = 0.0
        self._age: int = 0
        self.set_height(height)
        self.set_age(age)

    def show(self) -> None:
        print(f"{self._name}:  {self._height:.1f}cm, {self._age} days old")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def set_height(self, value: float) -> None:
        if value < 0:
            print(f"{self._name}:  Error, height can’t be negative")
            print("Height update rejected")
        else:
            self._height = float(value)

    def set_age(self, value: int) -> None:
        if value < 0:
            print(f"{self._name}:  Error, age can’t be negative")
            print("Age update rejected")
        else:
            self._age = int(value)


def main() -> None:
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 10)
    print("Plant created: ", end="")
    rose.show()
    print()

    rose.set_height(25)
    print(f"Height updated:  {int(rose.get_height())}cm")
    rose.set_age(30)
    print(f"Age updated:   {int(rose.get_age())} days")
    print()

    rose.set_height(-5)
    rose.set_age(-1)
    print()

    print("Current state: ", end="")
    rose.show()


if __name__ == "__main__":
    main()
