"""Reusable pricing strategies for individual products."""

from abc import ABC, abstractmethod
import math


class Promotion(ABC):
    """A named discount that calculates the price for a complete quantity."""

    def __init__(self, name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Promotion name must not be empty.")
        self.name = name

    @abstractmethod
    def apply_promotion(self, product, quantity):
        """Return the discounted total without changing stock."""


class SecondHalfPrice(Promotion):
    """Discount every second item by fifty percent."""

    def apply_promotion(self, product, quantity):
        return product.price * (quantity - (quantity // 2) * 0.5)


class ThirdOneFree(Promotion):
    """Make every third item free."""

    def apply_promotion(self, product, quantity):
        return product.price * (quantity - quantity // 3)


class PercentDiscount(Promotion):
    """Apply a percentage discount between zero and one hundred."""

    def __init__(self, name, percent):
        super().__init__(name)
        if (
            isinstance(percent, bool)
            or not isinstance(percent, (int, float))
            or not math.isfinite(percent)
            or not 0 <= percent <= 100
        ):
            raise ValueError("Percent must be a number from 0 to 100.")
        self.percent = percent

    def apply_promotion(self, product, quantity):
        return product.price * quantity * (1 - self.percent / 100)
