"""Tests for the arithmetic module."""

import pytest

from src.mathlib.arithmetic import add, divide, modulo, multiply, power, subtract


class TestAdd:
    def test_positive(self):
        assert add(2, 3) == 5

    def test_negative(self):
        assert add(-1, -1) == -2

    def test_zero(self):
        assert add(0, 0) == 0


class TestSubtract:
    def test_basic(self):
        assert subtract(5, 3) == 2

    def test_negative_result(self):
        assert subtract(3, 5) == -2


class TestMultiply:
    def test_basic(self):
        assert multiply(3, 4) == 12

    def test_by_zero(self):
        assert multiply(5, 0) == 0


class TestDivide:
    def test_basic(self):
        assert divide(10, 2) == 5

    def test_float_result(self):
        assert divide(7, 2) == 3.5

    def test_divide_by_zero_raises(self):
        with pytest.raises(ZeroDivisionError, match="zero"):
            divide(1, 0)


class TestPower:
    def test_basic(self):
        assert power(2, 3) == 8

    def test_zero_exponent(self):
        assert power(5, 0) == 1

    def test_negative_exponent(self):
        assert power(2, -1) == 0.5


class TestModulo:
    def test_basic(self):
        assert modulo(10, 3) == 1

    def test_exact_division(self):
        assert modulo(9, 3) == 0

    def test_modulo_by_zero_raises(self):
        with pytest.raises(ZeroDivisionError, match="zero"):
            modulo(5, 0)
