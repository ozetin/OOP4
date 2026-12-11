import pytest

from zadaniya.zadanie_1 import RightAngled, Triangle


def test_triangle_creation():
    triangle = Triangle(3, 4, 5)
    assert (triangle.side_a, triangle.side_b, triangle.side_c) == (3, 4, 5)


@pytest.mark.parametrize(
    "sides, error",
    [
        (("3", 4, 5), TypeError),
        ((0, 4, 5), ValueError),
        ((1, 2, 3), ValueError),
    ],
)
def test_invalid_sides(sides, error):
    with pytest.raises(error):
        Triangle(*sides)


def test_change_sides():
    triangle = Triangle(3, 4, 5)
    triangle.change_sides(5, 5, 6)
    assert (triangle.side_a, triangle.side_b, triangle.side_c) == (5, 5, 6)


def test_perimeter():
    triangle = Triangle(3, 4, 5)
    assert triangle.calculate_perimeter() == 12


def test_angles():
    triangle = Triangle(3, 4, 5)
    angles = triangle.calculate_angles()
    assert sum(angles) == pytest.approx(180)
    assert max(angles) == pytest.approx(90)


def test_right_angled_creation_and_area():
    triangle = RightAngled(3, 4, 5)
    assert isinstance(triangle, Triangle)
    assert triangle.area == 6
    assert triangle.calculate_area() == 6


def test_right_angled_rejects_other_triangle():
    with pytest.raises(ValueError, match="прямоугольным"):
        RightAngled(4, 5, 6)


def test_right_angled_change_sides_updates_area():
    triangle = RightAngled(3, 4, 5)
    triangle.change_sides(5, 12, 13)
    assert triangle.area == 30


def test_triangle_string():
    triangle = Triangle(3, 4, 5)
    assert str(triangle) == "Стороны: 3, 4, 5"
