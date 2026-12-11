from zadaniya.zadanie_1 import RightAngled, Triangle
from zadaniya.zadanie_2 import Ellipse, Hyperbola, Reader, show_function


def zadanie_1():
    print("Задание 1")

    triangle = Triangle(4, 5, 6)
    print(f"Треугольник: {triangle}")
    print(f"Периметр: {triangle.calculate_perimeter():g}")

    angles = triangle.calculate_angles()
    print("Углы:", *(f"{angle:.2f}" for angle in angles))

    triangle.change_sides(5, 5, 6)
    print(f"После изменения сторон: {triangle}")

    right_triangle = RightAngled(3, 4, 5)
    print(f"Прямоугольный треугольник: {right_triangle}")
    print(f"Площадь: {right_triangle.calculate_area():g}")


def zadanie_2():
    print("\nЗадание 2")

    a = Reader.read_positive_float("Введите параметр a: ")
    b = Reader.read_positive_float("Введите параметр b: ")

    ellipse = Ellipse(a, b)
    hyperbola = Hyperbola(a, b)

    while True:
        x_ellipse = Reader.read_float("Введите x для эллипса: ")
        try:
            ellipse.calculate(x_ellipse)
            break
        except ValueError as error:
            print(f"Ошибка: {error}")

    while True:
        x_hyperbola = Reader.read_float("Введите x для гиперболы: ")
        try:
            hyperbola.calculate(x_hyperbola)
            break
        except ValueError as error:
            print(f"Ошибка: {error}")

    print(f"Значение функции эллипса: {ellipse.calculate(x_ellipse):g}")
    print(f"Значение функции гиперболы: {hyperbola.calculate(x_hyperbola):g}")

    ellipse.show_result(x_ellipse)
    hyperbola.show_result(x_hyperbola)

    print("Полиморфный вызов:")
    show_function(ellipse, x_ellipse)
    show_function(hyperbola, x_hyperbola)


if __name__ == "__main__":
    zadanie_1()
    zadanie_2()
