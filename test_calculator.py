import pytest
from calculator import add, subtract, multiply, divide, calculate


# ---------- 加法 ----------
def test_add_positive():
    assert add(3, 5) == 8

def test_add_negative():
    assert add(-3, -5) == -8
    assert add(-3, 5) == 2


# ---------- 減法 ----------
def test_subtract_positive():
    assert subtract(10, 4) == 6

def test_subtract_negative():
    assert subtract(-10, -4) == -6
    assert subtract(-10, 4) == -14


# ---------- 乘法 ----------
def test_multiply_positive():
    assert multiply(6, 7) == 42

def test_multiply_negative():
    assert multiply(-6, 7) == -42
    assert multiply(-6, -7) == 42


# ---------- 除法 ----------
def test_divide_positive():
    assert divide(20, 4) == 5

def test_divide_negative():
    assert divide(-20, 4) == -5
    assert divide(-20, -4) == 5

def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)


# ---------- 整合 ----------
def test_calculate_dispatch():
    assert calculate(2, "+", 3) == 5
    assert calculate(2, "-", 3) == -1
    assert calculate(2, "*", 3) == 6
    assert calculate(6, "/", 3) == 2

def test_calculate_invalid_operator():
    with pytest.raises(ValueError):
        calculate(1, "%", 2)

# ---------- calculate 整合負數與除以 0 ----------
@pytest.mark.parametrize(
    ("a", "op", "b", "expected"),
    [
        (-3, "+", -5, -8),
        (-3, "-", -5, 2),
        (-3, "*", -5, 15),
        (-15, "/", -3, 5),
    ],
)
def test_calculate_negative_values(a, op, b, expected):
    assert calculate(a, op, b) == expected

def test_calculate_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        calculate(10, "/", 0)

