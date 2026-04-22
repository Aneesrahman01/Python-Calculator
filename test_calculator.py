"""
test_calculator.py
Unit tests for calculator.py — demonstrates pytest usage for interviews.
Run with:  pytest test_calculator.py -v
"""

import pytest
from calculator import add, subtract, multiply, divide, power, modulo, calculate


# ── Basic operations ──────────────────────────────────────────────────────────

class TestAdd:
    def test_positive_numbers(self):
        assert add(3, 4) == 7

    def test_negative_numbers(self):
        assert add(-1, -9) == -10

    def test_floats(self):
        assert add(0.1, 0.2) == pytest.approx(0.3)

    def test_zero(self):
        assert add(0, 5) == 5


class TestSubtract:
    def test_basic(self):
        assert subtract(10, 4) == 6

    def test_negative_result(self):
        assert subtract(2, 10) == -8


class TestMultiply:
    def test_basic(self):
        assert multiply(3, 5) == 15

    def test_by_zero(self):
        assert multiply(99, 0) == 0

    def test_floats(self):
        assert multiply(2.5, 4) == pytest.approx(10.0)


class TestDivide:
    def test_basic(self):
        assert divide(10, 2) == 5

    def test_float_result(self):
        assert divide(7, 2) == pytest.approx(3.5)

    def test_divide_by_zero_raises(self):
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            divide(5, 0)


class TestPower:
    def test_square(self):
        assert power(3, 2) == 9

    def test_zero_exponent(self):
        assert power(100, 0) == 1

    def test_fractional_exponent(self):
        assert power(9, 0.5) == pytest.approx(3.0)


class TestModulo:
    def test_basic(self):
        assert modulo(10, 3) == 1

    def test_even_division(self):
        assert modulo(9, 3) == 0

    def test_modulo_by_zero_raises(self):
        with pytest.raises(ValueError, match="Cannot modulo by zero"):
            modulo(5, 0)


# ── calculate() dispatcher ────────────────────────────────────────────────────

class TestCalculate:
    @pytest.mark.parametrize("a, op, b, expected", [
        (4,   "+",  6,   10),
        (10,  "-",  3,   7),
        (3,   "*",  4,   12),
        (8,   "/",  2,   4),
        (2,   "**", 10,  1024),
        (17,  "%",  5,   2),
    ])
    def test_all_operations(self, a, op, b, expected):
        assert calculate(a, op, b) == pytest.approx(expected)
