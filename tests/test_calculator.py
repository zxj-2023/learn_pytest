from pytest_demo.calculator import Calculator
import pytest

#工厂函数
@pytest.fixture
def calc() -> Calculator:
    return Calculator()

def test_add(calc: Calculator) -> None:
    assert calc.add(2, 1) == 3

def test_div(calc: Calculator) -> None:
    assert calc.divide(2, 1) == 2
    
def test_divide_by_zero(calc: Calculator) -> None:
    with pytest.raises(ZeroDivisionError):
        calc.divide(2, 0)