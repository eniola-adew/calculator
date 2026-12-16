Number = float | int


class Calculator:
    def __init__(self) -> None:
        pass

    def calculate(self, operation: str, *numbers: Number) -> Number:
        total = 0
        match operation:
            case "add":
                for number in numbers:
                    total += number
            case "subtract":
                for number in numbers:
                    total -= number
            case "divide":
                total = 1
                for number in numbers:
                    if number == 0:
                        raise ZeroDivisionError("You cannot divide number by 0")
                    total /= number
            case "multiply":
                total = 1
                for number in numbers:
                    if number == 0:
                        raise ZeroDivisionError("You cannot multiply number by 0")
                    total *= number
            case _:
                raise ValueError(f"Unknown operation: {operation}")

        return total
