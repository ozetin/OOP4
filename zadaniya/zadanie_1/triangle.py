"""Задание 1, вариант 8.

Создать класс Triangle с полями-сторонами и методами изменения сторон,
вычисления углов и периметра. Создать производный класс RightAngled,
имеющий поле площади и метод вычисления площади.
"""

from math import acos, degrees, isclose


class Triangle:
    def __init__(self, side_a, side_b, side_c):
        self.change_sides(side_a, side_b, side_c)

    @staticmethod
    def _check_sides(side_a, side_b, side_c):
        sides = (side_a, side_b, side_c)

        if not all(
            isinstance(side, (int, float)) and not isinstance(side, bool)
            for side in sides
        ):
            raise TypeError("Стороны должны быть числами")

        if not all(side > 0 for side in sides):
            raise ValueError("Стороны должны быть положительными")

        if (
            side_a + side_b <= side_c
            or side_a + side_c <= side_b
            or side_b + side_c <= side_a
        ):
            raise ValueError("Треугольник с такими сторонами не существует")

    def change_sides(self, side_a, side_b, side_c):
        self._check_sides(side_a, side_b, side_c)
        self.side_a = side_a
        self.side_b = side_b
        self.side_c = side_c

    def calculate_angles(self):
        angle_a = degrees(
            acos(
                (self.side_b**2 + self.side_c**2 - self.side_a**2)
                / (2 * self.side_b * self.side_c)
            )
        )
        angle_b = degrees(
            acos(
                (self.side_a**2 + self.side_c**2 - self.side_b**2)
                / (2 * self.side_a * self.side_c)
            )
        )
        angle_c = 180 - angle_a - angle_b
        return angle_a, angle_b, angle_c

    def calculate_perimeter(self):
        return self.side_a + self.side_b + self.side_c

    def __str__(self):
        return f"Стороны: {self.side_a}, {self.side_b}, {self.side_c}"


class RightAngled(Triangle):
    def __init__(self, side_a, side_b, side_c):
        super().__init__(side_a, side_b, side_c)
        self.area = self.calculate_area()

    def change_sides(self, side_a, side_b, side_c):
        self._check_sides(side_a, side_b, side_c)
        leg_a, leg_b, hypotenuse = sorted((side_a, side_b, side_c))

        if not isclose(leg_a**2 + leg_b**2, hypotenuse**2):
            raise ValueError("Треугольник должен быть прямоугольным")

        self.side_a = side_a
        self.side_b = side_b
        self.side_c = side_c
        self.area = leg_a * leg_b / 2

    def calculate_area(self):
        leg_a, leg_b, _ = sorted((self.side_a, self.side_b, self.side_c))
        self.area = leg_a * leg_b / 2
        return self.area
