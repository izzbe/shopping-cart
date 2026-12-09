"""E-commerce shopping cart.

Prices are represented in cents (e.g. $19.99 -> 1999).
See CONTEXT.md for design decisions.
"""

from dataclasses import dataclass


def _is_int(value) -> bool:
    """True for real ints; bool is excluded because True/False are ints in Python."""
    return isinstance(value, int) and not isinstance(value, bool)


@dataclass
class Product:
    product_id: int
    name: str
    price_cents: int
    stock: int
    description: str = ""

    def __post_init__(self) -> None:
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("Product name must be a non-empty string")
        if not _is_int(self.price_cents) or self.price_cents <= 0:
            raise ValueError(
                f"Price must be a positive integer number of cents, got {self.price_cents!r}"
            )
        if not _is_int(self.stock) or self.stock < 0:
            raise ValueError(f"Stock must be a non-negative integer, got {self.stock!r}")


class Inventory:
    """The store's products, keyed by id."""

    def __init__(self) -> None:
        self._products: dict[int, Product] = {}
        self._next_id = 1

    def create(self, name: str, price_cents: int, stock: int, description: str = "") -> int:
        product = Product(self._next_id, name, price_cents, stock, description)
        self._products[product.product_id] = product
        self._next_id += 1
        return product.product_id

    def get(self, product_id: int) -> Product:
        if product_id not in self._products:
            raise ValueError(f"Unknown product id: {product_id!r}")
        return self._products[product_id]


class Cart:
    """Product ids mapped to quantities. Business rules live in CartService."""

    def __init__(self) -> None:
        self._lines: dict[int, int] = {}

    def quantity(self, product_id: int) -> int:
        return self._lines.get(product_id, 0)

    def contains(self, product_id: int) -> bool:
        return product_id in self._lines

    def set_quantity(self, product_id: int, quantity: int) -> None:
        if quantity == 0:
            self._lines.pop(product_id, None)
        else:
            self._lines[product_id] = quantity

    def remove(self, product_id: int) -> bool:
        return self._lines.pop(product_id, None) is not None

    def items(self) -> dict[int, int]:
        return dict(self._lines)


class CartService:
    def __init__(self) -> None:
        self._inventory = Inventory()
        self._cart = Cart()

    def create_product(self, name: str, price_cents: int, stock: int) -> int:
        """Create a product with the given price and stock quantity and return its id."""
        return self._inventory.create(name, price_cents, stock)

    def add_item(self, product_id: int, quantity: int) -> None:
        """Add quantity of a product to the cart (increments if already present)."""
        product = self._inventory.get(product_id)
        if not _is_int(quantity) or quantity < 1:
            raise ValueError(f"Quantity to add must be a positive integer, got {quantity!r}")
        new_quantity = self._cart.quantity(product_id) + quantity
        self._check_stock(product, new_quantity)
        self._cart.set_quantity(product_id, new_quantity)

    def remove_item(self, product_id: int) -> bool:
        """Remove a product from the cart. Return True if it was removed, False otherwise."""
        return self._cart.remove(product_id)

    def update_quantity(self, product_id: int, quantity: int) -> None:
        """Set the quantity of a product already in the cart. 0 removes it."""
        product = self._inventory.get(product_id)
        if not self._cart.contains(product_id):
            raise ValueError(f"Product '{product.name}' is not in the cart")
        if not _is_int(quantity) or quantity < 0:
            raise ValueError(f"Quantity must be a non-negative integer, got {quantity!r}")
        self._check_stock(product, quantity)
        self._cart.set_quantity(product_id, quantity)

    def get_items(self) -> dict[int, int]:
        """Return the cart contents as a mapping of product id to quantity."""
        return self._cart.items()

    def get_total(self) -> int:
        """Return the cart total in cents."""
        return sum(
            self._inventory.get(pid).price_cents * qty
            for pid, qty in self._cart.items().items()
        )

    @staticmethod
    def _check_stock(product: Product, quantity: int) -> None:
        if quantity > product.stock:
            raise ValueError(
                f"Insufficient stock for '{product.name}': "
                f"requested {quantity}, available {product.stock}"
            )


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
