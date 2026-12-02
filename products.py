import math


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
            f"Quantity: {self.quantity}"
        )

    def buy(self, quantity):
        """Buy stock and return its price, rejecting invalid purchases."""
        if (
            not isinstance(quantity, int)
            or isinstance(quantity, bool)
            or quantity <= 0
        ):
            raise ValueError("Purchase quantity must be a positive integer.")
        if not self.active:
            raise ValueError("This product is inactive.")
        if quantity > self.quantity:
            raise ValueError(f"Not enough stock for {self.name}.")
        total_price = self.price * quantity
        self.set_quantity(self.quantity - quantity)
        return total_price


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
