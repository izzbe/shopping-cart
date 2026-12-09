# Design Context

Decisions behind `cart_service.py`. Standard library only.

## Classes
- **Product** (dataclass): id, name, price_cents, stock, description (optional). Validates itself on creation.
- **Inventory**: stores products by id; ids auto-increment from 1. Unknown id -> `ValueError`.
- **Cart**: plain mapping of product id -> quantity. Holds no business rules.
- **CartService**: the public API from the starter code. Owns one Inventory and one Cart and enforces the rules below.

## Rules
- **Money**: prices are integer cents (no floats) and must be > 0. `bool` is rejected even though it is an `int` subclass.
- **Stock**: integer >= 0. Stock is *checked only*, never decremented — no checkout/reservation in scope. A cart line's quantity can never exceed the product's stock.
- **Errors**: every invalid operation raises `ValueError` with an explicit message. All validation happens before any mutation, so a failed call leaves state unchanged.
- **add_item**: quantity must be >= 1. If the product is already in the cart its quantity is incremented (one line per product); the *combined* quantity is stock-checked.
- **update_quantity**: product must already be in the cart; quantity must be >= 0; `0` removes the line; quantity must not exceed stock.
- **remove_item**: returns `True` if removed, `False` if it wasn't in the cart (no exception, per the starter docstring).
- **get_items**: returns a copy, so callers can't mutate the cart directly.
- **get_total**: sum of price_cents x quantity; empty cart -> 0.

## Out of scope (for now)
- Checkout, discounts/tax, persistence, multiple carts.

## Testing
`test_cart_service.py` uses pytest, the only dev dependency. Run it with `python3 -m pytest -v`. Fixtures provide a fresh service and products for each test, and `parametrize` covers the lists of invalid inputs. Each method has one test class, and the tests fall into three groups: happy path, boundary, and failure. Every failure test checks that the call raises `ValueError` and leaves the cart unchanged.
