import products
import promotions
import store


def list_products(available_products):
    """Print numbered products for browsing and ordering."""
    print("------")
    for number, product in enumerate(available_products, start=1):
        print(f"{number}. ", end="")
        product.show()
    if not available_products:
        print("No active products available.")
    print("------")


def make_order(shop):
    """Collect an order and report its total or a validation error."""
    available_products = shop.get_all_products()
    list_products(available_products)
    if not available_products:
        return

    shopping_list = []
    print("Enter an empty product number to finish the order.")
    while True:
        product_number = input("Which product would you like? ").strip()
        if not product_number:
            break
        try:
            product_index = int(product_number) - 1
            if not 0 <= product_index < len(available_products):
                raise ValueError("Please choose a product from the list.")
            quantity = int(input("What amount do you want? "))
            if quantity <= 0:
                raise ValueError("Quantity must be a positive integer.")
            shopping_list.append((available_products[product_index], quantity))
            print("Product added to order.")
        except ValueError as error:
            print(f"Invalid selection: {error}")

    if not shopping_list:
        print("No order placed.")
        return
    try:
        total_price = shop.order(shopping_list)
    except ValueError as error:
        print(f"Order failed: {error}")
        return
    print(f"Order cost: ${total_price:.2f}")


def start(shop):
    """Display the store menu until the user quits."""
    while True:
        print("\nStore Menu\n----------")
        print("1. List all products in store")
        print("2. Show total amount in store")
        print("3. Make an order")
        print("4. Quit")
        try:
            choice = input("Please choose a number: ").strip()
            if choice == "1":
                list_products(shop.get_all_products())
            elif choice == "2":
                print(f"Total of {shop.get_total_quantity()} items in store")
            elif choice == "3":
                make_order(shop)
            elif choice == "4":
                print("Goodbye!")
                return
            else:
                print("Please choose a number between 1 and 4.")
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            return


def main():
    """Create the initial inventory and start the store."""
    product_list = [
        products.Product("MacBook Air M2", price=1450, quantity=100),
        products.Product("Bose QuietComfort Earbuds", price=250, quantity=500),
        products.Product("Google Pixel 7", price=500, quantity=250),
        products.NonStockedProduct("Windows License", price=125),
        products.LimitedProduct("Shipping", price=10, quantity=250, maximum=1),
    ]
    best_buy = store.Store(product_list)
    second_half_price = promotions.SecondHalfPrice("Second Half price!")
    third_one_free = promotions.ThirdOneFree("Third One Free!")
    thirty_percent = promotions.PercentDiscount("30% off!", percent=30)
    product_list[0].set_promotion(second_half_price)
    product_list[1].set_promotion(third_one_free)
    product_list[3].set_promotion(thirty_percent)
    start(best_buy)


if __name__ == "__main__":
    main()
