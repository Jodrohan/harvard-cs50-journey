"""
Battery class modeling a rechargeable device battery.

Class:
    Battery:
        Attributes:
            device (str): Non-empty name of the device (e.g., "Phone").
            charge (int): Current battery percentage from 0 to 100 (default 100).

        Methods:
            __init__(self, device: str, charge: int = 100) -> None:
                Validates that `device` is not empty/whitespace-only and
                that `charge` is between 0 and 100 inclusive.
                Raises ValueError otherwise.

            __str__(self) -> str:
                Returns "<device>: <charge>%" (e.g., "Phone: 85%").

            use(self, amount: int) -> None:
                Subtracts `amount` from `self.charge`.
                Raises ValueError (leaving `self.charge` unchanged) if
                `amount <= 0` or if subtracting `amount` would drop
                `self.charge` below 0.
"""


class Battery:
    def __init__(self, device: str, charge: int = 100) -> None:
        if not 0 <= charge <= 100:
            raise ValueError("Error: Invalid battery percentage. ")
        if device.strip() == "":
            raise ValueError("Error: Device not found. ")
        self.device = device
        self.charge = charge

    def __str__(self) -> str:
        return f"{self.device}: {self.charge}%"

    def use(self, amount: int) -> None:

        if amount <= 0:
            raise ValueError("Error: can't subtract 0 or -ve amount. ")
        test_battery = self.charge - amount
        if test_battery < 0:
            raise ValueError("Error: Undefined battery range. ")
        self.charge = test_battery
