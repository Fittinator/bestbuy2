import math

import promotions

class Product:
    """A product with a price, stock quantity and availability flag."""

    def __init__(self, name, price, quantity):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Product name must not be empty.")
        if (
            isinstance(price, bool)
            or not isinstance(price, (int, float))
            or not math.isfinite(price)
            or price < 0
        ):
            raise ValueError("Price must be a finite, non-negative number.")
        if (
            not isinstance(quantity, int)
            or isinstance(quantity, bool)
            or quantity < 0
        ):
            raise ValueError("Quantity must be a non-negative integer.")
        self.name = name
        self.price = float(price)
        self.quantity = quantity
        self.active = True
        self.promotion = None

    def get_promotion(self):
        """Return the current pricing strategy, if any."""
        return self.promotion

    def set_promotion(self, promotion):
        """Attach one promotion, or remove it by passing None."""
        if promotion is not None and not isinstance(
            promotion, promotions.Promotion
        ):
            raise ValueError("Expected a Promotion or None.")
        self.promotion = promotion

    def _promotion_text(self):
        """Describe the current promotion for product displays."""
        if self.promotion is None:
            return ""
        return f", Promotion: {self.promotion.name}"

    def get_quantity(self):
        """Return the number of items in stock."""
        return self.quantity

    def set_quantity(self, quantity):
        """Update stock and deactivate a product that runs out."""
        if (
            not isinstance(quantity, int)
            or isinstance(quantity, bool)
            or quantity < 0
        ):
            raise ValueError("Quantity must be a non-negative integer.")
        self.quantity = quantity
        if quantity == 0:
            self.deactivate()

    def is_active(self):
        """Return whether the product is available for sale."""
        return self.active

    def activate(self):
        """Make the product available for sale."""
        self.active = True

    def deactivate(self):
        """Make the product unavailable for sale."""
        self.active = False

    def show(self):
        """Print the product's name, price and stock."""
        print(
            f"{self.name}, Price: {self.price:g}, "
            f"Quantity: {self.quantity}{self._promotion_text()}"
        )

    def validate_purchase(self, quantity):
        """Reject invalid quantities or unavailable products before ordering."""
        if (
            not isinstance(quantity, int)
            or isinstance(quantity, bool)
            or quantity <= 0
        ):
            raise ValueError("Purchase quantity must be a positive integer.")
        if not self.active:
            raise ValueError("This product is inactive.")
        self._check_stock(quantity)

    def _check_stock(self, quantity):
        """Check stock constraints for this kind of product."""
        if quantity > self.quantity:
            raise ValueError(f"Not enough stock for {self.name}.")

    def buy(self, quantity):
        """Buy stock and return its price, rejecting invalid purchases."""
        self.validate_purchase(quantity)
        total_price = self.price * quantity
        if self.promotion is not None:
            total_price = self.promotion.apply_promotion(self, quantity)
        self.set_quantity(self.quantity - quantity)
        return total_price


class NonStockedProduct(Product):
    """A digital product with unlimited availability and zero stored stock."""

    def __init__(self, name, price):
        super().__init__(name, price, quantity=0)

    def _check_stock(self, quantity):
        """Digital products have no stock limit."""

    def set_quantity(self, quantity):
        """Keep the stored quantity at zero without deactivating the product."""
        self.quantity = 0

    def show(self):
        """Display unlimited availability."""
        print(
            f"{self.name}, Price: {self.price:g}, Unlimited quantity"
            f"{self._promotion_text()}"
        )


class LimitedProduct(Product):
    """A stocked product with a maximum quantity per complete order."""

    def __init__(self, name, price, quantity, maximum):
        if (
            not isinstance(maximum, int)
            or isinstance(maximum, bool)
            or maximum <= 0
        ):
            raise ValueError("Maximum must be a positive integer.")
        super().__init__(name, price, quantity)
        self.maximum = maximum

    def _check_stock(self, quantity):
        super()._check_stock(quantity)
        if quantity > self.maximum:
            raise ValueError(
                f"At most {self.maximum} of {self.name} allowed per order."
            )

    def show(self):
        """Display stock and the order limit."""
        print(
            f"{self.name}, Price: {self.price:g}, "
            f"Quantity: {self.quantity}, Maximum per order: {self.maximum}"
            f"{self._promotion_text()}"
        )


def main():
    """Run the product example from the assignment."""
    bose = Product("Bose QuietComfort Earbuds", price=250, quantity=500)
    mac = Product("MacBook Air M2", price=1450, quantity=100)
    print(bose.buy(50))
    print(mac.buy(100))
    print(mac.is_active())
    bose.show()
    mac.show()
    bose.set_quantity(1000)
    bose.show()


if __name__ == "__main__":
    main()
