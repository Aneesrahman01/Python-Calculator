# 🧮 Python Calculator

A clean, well-tested command-line calculator built in Python — designed to demonstrate
core Python skills including functions, error handling, type hints, unit testing, and
modular code design.

---

## ✨ Features

| Feature | Details |
|---|---|
| **6 operations** | `+` `-` `*` `/` `**` `%` |
| **Input validation** | Handles bad input and division-by-zero gracefully |
| **Session history** | Prints all calculations at the end of the session |
| **Type hints** | All functions are annotated for clarity |
| **Unit tests** | Full pytest suite with parametrized tests |

---

## 🚀 Quick Start

**Requirements:** Python 3.8+

```bash
# Clone the repo
git clone https://github.com/YOUR_USERNAME/python-calculator.git
cd python-calculator

# Run the calculator
python calculator.py
```

**Example session:**
```
========================================
       Python Calculator v1.0
========================================
  Operations: +  -  *  /  **  %
  Type 'q' at any prompt to quit.

  First number: 12
  Operator (+, -, *, /, **, %): **
  Second number: 3

  ✔  12 ** 3 = 1728
```

---

## 🧪 Running Tests

```bash
# Install pytest (once)
pip install pytest

# Run all tests with verbose output
pytest test_calculator.py -v
```

Expected output:
```
test_calculator.py::TestAdd::test_positive_numbers     PASSED
test_calculator.py::TestDivide::test_divide_by_zero_raises PASSED
test_calculator.py::TestCalculate::test_all_operations[...] PASSED
... (all tests pass)
```

---

## 📁 Project Structure

```
python-calculator/
│
├── calculator.py        # Core logic + CLI entry point
├── test_calculator.py   # pytest unit tests
└── README.md            # This file
```

---

## 🏗️ Design Decisions

### Why separate functions per operation?
Each operation (`add`, `subtract`, etc.) is a pure function — easy to test, reuse,
and extend without touching unrelated code.

### Why a dictionary dispatch table?
```python
OPERATIONS = { "+": add, "-": subtract, ... }
```
Instead of a chain of `if/elif`, the dictionary maps symbols to functions directly.
This is more Pythonic, easier to extend (just add a new key), and avoids repetition.

### Why raise `ValueError` instead of returning `None`?
Exceptions let the *caller* decide how to handle errors. In the CLI, we catch and
display them. In a web API, you'd return a 400 response. Same core logic, different
error-handling strategy at the boundary.

---

## 💡 Possible Extensions

- [ ] Square root and logarithm support
- [ ] Expression parser (e.g. `3 + 4 * 2`)
- [ ] Flask/FastAPI web interface
- [ ] History saved to a file

---

## 🤝 Interview Talking Points

> **"Walk me through your code."**
Start with the entry point (`main`), explain the dispatch table, then cover error handling.

> **"How would you add a new operation?"**
Add one line to `OPERATIONS` dict — no other changes needed.

> **"How did you test this?"**
Show `test_calculator.py` — unit tests for each function, edge cases (zero, floats,
exceptions), and parametrized tests for the dispatcher.

---

## 📄 License

MIT — free to use, modify, and share.
