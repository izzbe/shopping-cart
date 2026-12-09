"""E-commerce shopping cart - starter code.

Prices are represented in cents (e.g. $19.99 -> 1999).
"""


class CartService:
    def __init__(self) -> None:
        pass

    def create_product(self, name: str, price_cents: int, stock: int) -> int:
        """Create a product with the given price and stock quantity and return its id."""
        raise NotImplementedError

    def add_item(self, product_id: int, quantity: int) -> None:
        """Add quantity of a product to the cart."""
        raise NotImplementedError

    def remove_item(self, product_id: int) -> bool:
        """Remove a product from the cart. Return True if it was removed, False otherwise."""
        raise NotImplementedError

    def update_quantity(self, product_id: int, quantity: int) -> None:
        """Set the quantity of a product already in the cart."""
        raise NotImplementedError

    def get_items(self) -> dict[int, int]:
        """Return the cart contents as a mapping of product id to quantity."""
        raise NotImplementedError

    def get_total(self) -> int:
        """Return the cart total in cents."""
        raise NotImplementedError


if __name__ == "__main__":
    service = CartService()
    apple = service.create_product("Apple", 99, 10)
    book = service.create_product("Book", 1999, 3)
    service.add_item(apple, 4)
    service.add_item(book, 1)
    service.update_quantity(apple, 2)
    print(service.get_items())
    print(service.get_total())
    print(service.remove_item(book))
