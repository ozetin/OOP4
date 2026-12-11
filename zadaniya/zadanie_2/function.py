"""Задание 2, вариант 8.

Создать абстрактный класс Function с виртуальными методами вычисления
y = f(x) и вывода результата. Создать производные классы Ellipse и
Hyperbola. Для ввода использовать вспомогательный класс Reader.
"""

from abc import ABC, abstractmethod
from math import sqrt


class Reader:
    @staticmethod
    def read_float(prompt):
        while True:
            try:
                return float(input(prompt))
            except ValueError:
                print("Нужно ввести число")

    @staticmethod
    def read_positive_float(prompt):
        while True:
            value = Reader.read_float(prompt)
            if value > 0:
                return value
            print("Число должно быть положительным")


class Function(ABC):
    def __init__(self, a, b):
        if not all(
            isinstance(value, (int, float)) and not isinstance(value, bool)
            for value in (a, b)
        ):
            raise TypeError("Параметры a и b должны быть числами")

        if a <= 0 or b <= 0:
            raise ValueError("Параметры a и b должны быть положительными")

        self.a = a
        self.b = b

    @property
    @abstractmethod
    def name(self):
        pass

    @abstractmethod
    def calculate(self, x):
        pass

    @abstractmethod
    def show_result(self, x):
        pass

    def __str__(self):
        return f"{self.name}: a = {self.a}, b = {self.b}"


class Ellipse(Function):
    @property
    def name(self):
        return "Эллипс"

    def calculate(self, x):
        value = 1 - x**2 / self.a**2
        if value < 0:
            raise ValueError("Для эллипса должно выполняться |x| <= a")
        return self.b * sqrt(value)

    def show_result(self, x):
        result = self.calculate(x)
        print(f"{self.name}: x = {x:g}, y = {result:g}")


class Hyperbola(Function):
    @property
    def name(self):
        return "Гипербола"

    def calculate(self, x):
        value = x**2 / self.a**2 - 1
        if value < 0:
            raise ValueError("Для гиперболы должно выполняться |x| >= a")
        return self.b * sqrt(value)

    def show_result(self, x):
        result = self.calculate(x)
        print(f"{self.name}: x = {x:g}, y = {result:g}")


def show_function(function: Function, x):
    function.show_result(x)
