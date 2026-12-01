class Rectangle:
    """Клас, що представляє прямокутник."""

    def __init__(self, width, height):
        """
        Конструктор класу Rectangle.

        Args:
            width (int | float): Ширина прямокутника (має бути > 0).
            height (int | float): Висота прямокутника (має бути > 0).

        Raises:
            ValueError: Якщо ширина або висота менші або дорівнюють нулю.
        """
        if width <= 0 or height <= 0:
            raise ValueError("Ширина та висота прямокутника мають бути додатними числами.")
        self.width = width
        self.height = height

    def get_area(self):
        """Повертає площу прямокутника."""
        return self.width * self.height

    def get_perimeter(self):
        """Повертає периметр прямокутника."""
        return 2 * (self.width + self.height)

    def is_square(self):
        """Перевіряє, чи є прямокутник квадратом."""
        return self.width == self.height