from calculator.calculator import Calculator


def main() -> None:
    calc1 = Calculator()
    result = calc1.calculate("subtract", 10, 12, 0, 10)
    print(result)
