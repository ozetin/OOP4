from unittest.mock import patch

import pytest

from zadaniya.zadanie_2 import Ellipse, Function, Hyperbola, Reader, show_function


def test_abstract_class_cannot_be_created():
    with pytest.raises(TypeError):
        Function(5, 3)


@pytest.mark.parametrize("parameters", [(0, 3), (5, -1)])
def test_parameters_must_be_positive(parameters):
    with pytest.raises(ValueError, match="положительными"):
        Ellipse(*parameters)


def test_parameters_must_be_numbers():
    with pytest.raises(TypeError, match="числами"):
        Ellipse("5", 3)


def test_ellipse_calculation():
    ellipse = Ellipse(5, 3)
    assert ellipse.calculate(4) == pytest.approx(1.8)


def test_ellipse_domain():
    ellipse = Ellipse(5, 3)
    with pytest.raises(ValueError, match=r"\|x\| <= a"):
        ellipse.calculate(6)


def test_hyperbola_calculation():
    hyperbola = Hyperbola(3, 2)
    assert hyperbola.calculate(5) == pytest.approx(8 / 3)


def test_hyperbola_domain():
    hyperbola = Hyperbola(3, 2)
    with pytest.raises(ValueError, match=r"\|x\| >= a"):
        hyperbola.calculate(2)


def test_names_and_strings():
    ellipse = Ellipse(5, 3)
    hyperbola = Hyperbola(5, 3)
    assert ellipse.name == "Эллипс"
    assert hyperbola.name == "Гипербола"
    assert str(ellipse) == "Эллипс: a = 5, b = 3"


def test_show_result(capsys):
    ellipse = Ellipse(5, 3)
    ellipse.show_result(4)
    assert capsys.readouterr().out == "Эллипс: x = 4, y = 1.8\n"


def test_polymorphic_output(capsys):
    ellipse = Ellipse(5, 3)
    hyperbola = Hyperbola(3, 2)
    show_function(ellipse, 4)
    show_function(hyperbola, 5)
    output = capsys.readouterr().out
    assert "Эллипс: x = 4, y = 1.8" in output
    assert "Гипербола: x = 5, y = 2.66667" in output


def test_reader_repeats_after_invalid_value(capsys):
    with patch("builtins.input", side_effect=["abc", "2.5"]):
        result = Reader.read_float("Введите число: ")
    assert result == 2.5
    assert "Нужно ввести число" in capsys.readouterr().out


def test_positive_reader_repeats(capsys):
    with patch("builtins.input", side_effect=["-1", "3"]):
        result = Reader.read_positive_float("Введите число: ")
    assert result == 3
    assert "Число должно быть положительным" in capsys.readouterr().out
