import products


class Store:
    """Manage a collection of products and purchases."""

    def __init__(self, product_list):
        self.products = list(product_list)

    def add_product(self, product):
        """Add a product to the store."""
        if product not in self.products:
            self.products.append(product)

    def remove_product(self, product):
        """Remove a product from the store."""
        self.products.remove(product)

    def __contains__(self, product):
        return product in self.products

    def __add__(self, other):
        if not isinstance(other, Store):
            return NotImplemented
        combined = Store(self.products)
        for product in other.products:
            combined.add_product(product)
        return combined

    def get_total_quantity(self):
        """Return the total stock, including inactive products."""
        return sum(product.quantity for product in self.products)

    def get_all_products(self):
        """Return a new list containing only active products."""
        return [product for product in self.products if product.active]

    def order(self, shopping_list):
        """Validate the whole order before buying any stock."""
        quantities = {}
        for product, quantity in shopping_list:
            if product not in self.products:
                raise ValueError("The product does not belong to this store.")
            if not product.is_active():
                raise ValueError(f"{product.name} is inactive.")
            if (
                not isinstance(quantity, int)
                or isinstance(quantity, bool)
                or quantity <= 0
            ):
                raise ValueError(
                    "Purchase quantity must be a positive integer."
                )
            quantities[product] = quantities.get(product, 0) + quantity

        for product, quantity in quantities.items():
            product.validate_purchase(quantity)

        return sum(
            (
                product.buy(quantity)
                for product, quantity in quantities.items()
            ),
            0.0,
        )


def main():
    """Run the store example from the assignment."""
    mac = products.Product("MacBook Air M2", price=1450, quantity=100)
    bose = products.Product(
        "Bose QuietComfort Earbuds", price=250, quantity=500
    )
    pixel = products.Product("Google Pixel 7", price=500, quantity=250)
    best_buy = Store([mac, bose, pixel])
    available_products = best_buy.get_all_products()
    print(best_buy.get_total_quantity())
    print(best_buy.order([
        (available_products[0], 1),
        (available_products[1], 2),
    ]))


if __name__ == "__main__":
    main()
