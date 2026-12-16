# Calculator

A modern, extensible calculator implemented in Python, designed for clarity, flexibility, and easy integration into other projects.

## Overview

This project provides a simple yet powerful calculator class that supports basic arithmetic operations—addition, subtraction, multiplication, and division—using Python’s latest features. The codebase is structured for readability and maintainability, making it ideal for learning, extension, or embedding in larger systems.

## What Makes This Calculator Different?

- **Type Safety & Modern Python**: Utilizes Python 3.10+ features such as structural pattern matching (`match`/`case`) and type annotations for safer, more readable code.
- **Extensible Design**: The core logic is encapsulated in a `Calculator` class, making it easy to add new operations or integrate with other applications.
- **Flexible Input**: Supports variadic arguments for operations, allowing calculations with any number of operands.
- **Educational Value**: The code is intentionally clear and concise, serving as a great reference for Python best practices.

## Project Goal

The goal of this project is to provide a clean, modern, and easily extensible calculator implementation that can serve as:

- A learning resource for Python developers.
- A foundation for more advanced calculators (scientific, financial, etc.).
- A utility module for other Python projects.

## Project Structure

This project uses the [uv](https://github.com/astral-sh/uv) tool for modern Python project management, which encourages a clean and reproducible structure. The layout below follows uv conventions, but you can run the project with standard Python commands as well.

```text
calculator/
├── src/
│   └── calculator/
│       ├── __init__.py
│       └── calculator.py
└── README.md
```

- `calculator/calculator.py`: Contains the `Calculator` class and core logic.
- `calculator/__init__.py`: Entry point for running the calculator as a script.

## How to Run

### Prerequisites

- Python 3.10 or higher
- [uv](https://github.com/astral-sh/uv) (optional, for advanced/fast workflows)

### Getting Started

First, clone the repository:

```sh
git clone <repo-url>
cd calculator
```

### Running with uv

If you have uv installed, you can run the project using:

```sh
uv venv
uv run calculator
```

### Running with Standard Python

You can also run the calculator using regular Python commands:

```sh
python -m src.calculator
```

This will execute the `main()` function in `src/calculator/__init__.py`, which demonstrates basic usage.

### Example Output

```
5
```

(The above is the result of adding 2 and 3 using the calculator.)

### Using the Calculator in Your Code

You can import and use the `Calculator` class in your own Python scripts:

```python
from calculator.calculator import Calculator

calc = Calculator()
result = calc.calculate("multiply", 2, 3, 4)
print(result)  # Output: 24
```

## Extending the Calculator

To add new operations, simply extend the `calculate` method in `calculator.py` with additional `case` statements.

## License

MIT License

---

If you have any questions or suggestions, feel free to open an issue or submit a pull request!
