"""Order and menu integration tests."""

import pytest

import main
from products import LimitedProduct, NonStockedProduct, Product
from promotions import PercentDiscount, SecondHalfPrice
from store import Store


def test_mixed_order_uses_promotions_and_limits():
    """Regular stock, licenses and shipping participate in the same order."""
    mac = Product("MacBook", 1450, 100)
    license_product = NonStockedProduct("License", 125)
    shipping = LimitedProduct("Shipping", 10, 250, maximum=1)
    mac.promotion = SecondHalfPrice("Half")
    license_product.promotion = PercentDiscount("30% off", 30)
    shop = Store([mac, license_product, shipping])
    total = shop.order([(mac, 2), (license_product, 2), (shipping, 1)])
    assert total == pytest.approx(2360)
    assert mac.quantity == 98
    assert license_product.quantity == 0
    assert license_product.active
    assert shipping.quantity == 249


def test_menu_handles_invalid_order_and_success(monkeypatch, capsys):
    """Menu actions recover from invalid input and failed orders."""
    product = Product("Item", 100, 2)
    shop = Store([product])
    answers = iter([
        "bad", "1", "2", "3", "1", "3", "",
        "3", "1", "2", "", "1", "4",
    ])
    monkeypatch.setattr("builtins.input", lambda _prompt: next(answers))
    main.start(shop)
    output = capsys.readouterr().out
    assert "Not enough stock" in output
    assert "Order cost: $200.00" in output
    assert "No active products" in output
    assert not product.active


def test_failed_order_does_not_change_any_stock():
    """Validation of all lines happens before any stock is purchased."""
    first = Product("First", 100, 10)
    second = Product("Second", 50, 1)
    shop = Store([first, second])
    with pytest.raises(ValueError):
        shop.order([(first, 1), (second, 2)])
    assert first.quantity == 10
    assert second.quantity == 1
