import pytest

from app.calc import Calculator

class TestCalc:
    def setup_method(self):
        self.calc = Calculator

    def test_multiply_success_1(self):
        assert self.calc.multiply(self, 2, 5) == 10

    def test_division_success_1(self):
        assert self.calc.division(self, 18, 3) == 6

    def test_subtraction_success_1(self):
        assert self.calc.subtraction(self, 2, 1) == 1

    def test_adding_success_1(self):
        assert self.calc.adding(self, 3, 4) == 7

    def teardown(self):
        print("None")