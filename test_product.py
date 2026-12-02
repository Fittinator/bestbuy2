"""Tests for inventory validation and purchases."""

import pytest

from products import LimitedProduct, NonStockedProduct, Product
from store import Store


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


def test_nonstocked_purchase_never_depletes():
    """Digital items remain available and their stored quantity stays zero."""
    product = NonStockedProduct("License", 125)
    assert product.buy(100) == 12500.0
    assert product.get_quantity() == 0
    assert product.is_active()
    product.set_quantity(25)
    assert product.get_quantity() == 0
    assert Store([product]).order([(product, 2)]) == 250.0


def test_limited_product_rejects_excess_quantity():
    """The per-order limit is independent of available stock."""
    product = LimitedProduct("Shipping", 10, 250, maximum=1)
    with pytest.raises(ValueError):
        product.buy(2)
    assert product.buy(1) == 10.0
    assert product.get_quantity() == 249


def test_order_checks_repeated_limited_products_before_buying():
    """Splitting lines cannot bypass a limit or cause partial purchases."""
    item = Product("Item", 100, 5)
    shipping = LimitedProduct("Shipping", 10, 250, maximum=1)
    shop = Store([item, shipping])
    with pytest.raises(ValueError):
        shop.order([(item, 1), (shipping, 1), (shipping, 1)])
    assert item.get_quantity() == 5
    assert shipping.get_quantity() == 250
