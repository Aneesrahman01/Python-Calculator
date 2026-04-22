"""
calculator.py
A clean, extensible command-line calculator in Python.
Demonstrates: functions, error handling, loops, user input, and modular design.
"""


def add(a: float, b: float) -> float:
    """Return the sum of a and b."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Return the difference of a and b."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Return the product of a and b."""
    return a * b


def divide(a: float, b: float) -> float:
    """Return the quotient of a divided by b. Raises ValueError on division by zero."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


def power(a: float, b: float) -> float:
    """Return a raised to the power of b."""
    return a ** b


def modulo(a: float, b: float) -> float:
    """Return the remainder of a divided by b."""
    if b == 0:
        raise ValueError("Cannot modulo by zero.")
    return a % b


# Maps operator symbols to their functions
OPERATIONS: dict = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide,
    "**": power,
    "%": modulo,
}


def get_number(prompt: str) -> float:
    """Prompt the user for a number, retrying on invalid input."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  ⚠  Please enter a valid number.\n")


def get_operator() -> str:
    """Prompt the user for an operator, retrying on invalid input."""
    valid = ", ".join(OPERATIONS.keys())
    while True:
        op = input(f"  Operator ({valid}): ").strip()
        if op in OPERATIONS:
            return op
        print(f"  ⚠  Invalid operator. Choose from: {valid}\n")


def calculate(a: float, op: str, b: float) -> float:
    """Apply the chosen operation and return the result."""
    return OPERATIONS[op](a, b)


def format_result(a: float, op: str, b: float, result: float) -> str:
    """Return a nicely formatted result string."""
    # Display integers without decimals when possible
    def fmt(n):
        return int(n) if n == int(n) else round(n, 10)

    return f"\n  ✔  {fmt(a)} {op} {fmt(b)} = {fmt(result)}\n"


def main():
    print("=" * 40)
    print("       Python Calculator v1.0")
    print("=" * 40)
    print("  Operations: +  -  *  /  **  %")
    print("  Type 'q' at any prompt to quit.\n")

    history = []

    while True:
        try:
            # --- Get first number (allow quit) ---
            raw = input("  First number: ").strip()
            if raw.lower() == "q":
                break
            a = float(raw)

            # --- Get operator ---
            op = get_operator()

            # --- Get second number ---
            b = get_number("  Second number: ")

            # --- Compute ---
            result = calculate(a, op, b)
            output = format_result(a, op, b, result)
            print(output)
            history.append(output.strip())

        except ValueError as e:
            print(f"\n  ✖  Error: {e}\n")
        except KeyboardInterrupt:
            print("\n")
            break

    # Show session history
    if history:
        print("\n--- Session History ---")
        for i, entry in enumerate(history, 1):
            print(f"  {i}. {entry}")

    print("\nGoodbye! 👋\n")


if __name__ == "__main__":
    main()
