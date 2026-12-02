"""Tests for inventory validation and purchases."""

import pytest

import promotions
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


@pytest.mark.parametrize("promotion, quantity, total", [
    (promotions.SecondHalfPrice("Half"), 1, 100),
    (promotions.SecondHalfPrice("Half"), 2, 150),
    (promotions.SecondHalfPrice("Half"), 5, 400),
    (promotions.ThirdOneFree("Free"), 2, 200),
    (promotions.ThirdOneFree("Free"), 3, 200),
    (promotions.ThirdOneFree("Free"), 7, 500),
    (promotions.PercentDiscount("Discount", 30), 2, 140),
])
def test_promotion_prices(promotion, quantity, total):
    """Discounts handle both complete bundles and remaining items."""
    product = Product("Item", 100, 10)
    product.set_promotion(promotion)
    assert product.buy(quantity) == pytest.approx(total)
    assert product.get_quantity() == 10 - quantity


def test_promotion_can_be_removed_and_shared():
    """A promotion is reusable and removable without changing base prices."""
    promotion = promotions.PercentDiscount("Discount", 30)
    first = Product("Item", 100, 10)
    second = NonStockedProduct("License", 100)
    for product in (first, second):
        product.set_promotion(promotion)
        assert product.get_promotion() is promotion
        assert product.buy(1) == pytest.approx(70)
        product.set_promotion(None)
        assert product.buy(1) == 100


def test_promotion_applies_to_aggregated_order_lines():
    """Two lines for the same product form one promotion bundle."""
    product = Product("Item", 100, 10)
    product.set_promotion(promotions.SecondHalfPrice("Half"))
    assert Store([product]).order([(product, 1), (product, 1)]) == 150


def test_abstract_and_invalid_promotions():
    """Reject unnamed strategies, invalid rates and non-promotions."""
    with pytest.raises(TypeError):
        promotions.Promotion("Abstract")
    for percent in (-1, 101, float("nan"), True):
        with pytest.raises(ValueError):
            promotions.PercentDiscount("Invalid", percent)
    with pytest.raises(ValueError):
        Product("Item", 100, 10).set_promotion("Invalid")
