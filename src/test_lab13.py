import unittest
from lab13 import Rectangle


class TestRectangleCreation(unittest.TestCase):
    """Тести для створення об'єкта Rectangle та валідації вхідних даних."""

    def test_valid_rectangle(self):
        """Перевірка коректного створення прямокутника."""
        rect = Rectangle(4, 6)
        self.assertEqual(rect.width, 4)
        self.assertEqual(rect.height, 6)

    def test_zero_sides(self):
        """Перевірка виклику ValueError при нульових сторонах."""
        with self.assertRaises(ValueError):
            Rectangle(0, 5)
        with self.assertRaises(ValueError):
            Rectangle(5, 0)

    def test_negative_sides(self):
        """Перевірка виклику ValueError при від'ємних сторонах."""
        with self.assertRaises(ValueError):
            Rectangle(-3, 5)
        with self.assertRaises(ValueError):
            Rectangle(3, -5)


class TestRectangleMethods(unittest.TestCase):
    """Тести для методів обчислення площі, периметра та перевірки на квадрат."""

    def test_get_area_integers(self):
        """Перевірка обчислення площі для цілих чисел."""
        rect = Rectangle(4, 5)
        self.assertEqual(rect.get_area(), 20)

    def test_get_area_floats(self):
        """Перевірка обчислення площі для дробових чисел."""
        rect = Rectangle(2.5, 4.2)
        self.assertAlmostEqual(rect.get_area(), 10.5)

    def test_get_perimeter_integers(self):
        """Перевірка обчислення периметра для цілих чисел."""
        rect = Rectangle(4, 5)
        self.assertEqual(rect.get_perimeter(), 18)

    def test_get_perimeter_floats(self):
        """Перевірка обчислення периметра для дробових чисел."""
        rect = Rectangle(2.5, 3.5)
        self.assertAlmostEqual(rect.get_perimeter(), 12.0)

    def test_is_square_true(self):
        """Перевірка, що прямокутник з однаковими сторонами є квадратом."""
        square = Rectangle(5, 5)
        self.assertTrue(square.is_square())

    def test_is_square_false(self):
        """Перевірка, що прямокутник з різними сторонами не є квадратом."""
        rect = Rectangle(4, 7)
        self.assertFalse(rect.is_square())


if __name__ == "__main__":
    unittest.main()