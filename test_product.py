"""Tests for inventory validation and purchases."""

import pytest

from products import Product


def test_create_product():
    """A normal product starts with its supplied details."""
    product = Product("MacBook", price=1450, quantity=100)
    assert product.name == "MacBook"
    assert product.price == 1450
    assert product.get_quantity() == 100
    assert product.is_active()


@pytest.mark.parametrize("name, price, quantity", [
    ("", 1450, 100),
    ("MacBook", -10, 100),
    ("MacBook", 1450, -1),
])
def test_invalid_product(name, price, quantity):
    """Invalid constructor values raise an exception."""
    with pytest.raises(ValueError):
        Product(name, price, quantity)


def test_zero_stock_deactivates():
    """Setting the remaining stock to zero deactivates the product."""
    product = Product("MacBook", 1450, 100)
    product.set_quantity(0)
    assert not product.is_active()


def test_purchase_updates_stock_and_price():
    """A purchase charges the right total and reduces stock."""
    product = Product("Earbuds", 250, 5)
    assert product.buy(2) == 500.0
    assert product.get_quantity() == 3


def test_purchase_all_deactivates():
    """Purchasing the last item deactivates its product."""
    product = Product("Earbuds", 250, 1)
    assert product.buy(1) == 250.0
    assert not product.is_active()


def test_excess_purchase_keeps_stock():
    """A failed purchase must not change inventory."""
    product = Product("Earbuds", 250, 5)
    with pytest.raises(ValueError):
        product.buy(6)
    assert product.get_quantity() == 5
