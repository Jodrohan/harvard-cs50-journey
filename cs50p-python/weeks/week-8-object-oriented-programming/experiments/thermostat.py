"""
Room Thermostat (experiments/thermostat.py)

Design a `Thermostat` class representing a single room's temperature controller.

Class: Thermostat
    Attributes:
        room (str): Name of the room.
        temp (int): Current temperature in Celsius (default: 22).

    Methods:
        __init__(self, room: str, temp: int = 22) -> None:
            - Raises ValueError if `room` is empty or whitespace-only (e.g. "", "   ").
            - Raises ValueError if `temp` is below 10 or above 35.

        __str__(self) -> str:
            - Returns "<room>: <temp>C" (e.g. "Bedroom: 22C").

        adjust(self, delta: int) -> None:
            - Changes `self.temp` by `delta` (positive raises temp, negative lowers it).
            - Raises ValueError if the resulting temperature would be < 10 or > 35,
              leaving `self.temp` unchanged.

        is_comfortable(self) -> bool:
            - Returns True if `self.temp` is between 18 and 25 (inclusive), else False.
"""


class Thermostat:
    def __init__(self, room: str, temp: int = 22) -> None:

        if room.strip() == "":
            raise ValueError("Error: No room provided. ")
        if not 10 <= temp <= 35:
            raise ValueError("Error: Temperature out of range. ")
        self.room = room
        self.temp = temp

    def __str__(self) -> str:
        return f"{self.room}: {self.temp}C"

    def adjust(self, delta: int) -> None:

        tmp = delta + self.temp
        if not 10 <= tmp <= 35:
            raise ValueError("Error: Range is not defined. ")

        self.temp = tmp

    def is_comfortable(self) -> bool:
        return 18 <= self.temp <= 25


def main():
    pass


if __name__ == "__main__":
    main()
