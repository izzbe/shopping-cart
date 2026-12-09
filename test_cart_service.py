"""Tests for CartService. Run with: python3 -m pytest -v

Each method is covered by three kinds of test:
- happy path: normal use
- boundary:   values at the edge of what is allowed
- failure:    invalid input raises ValueError and leaves state unchanged
"""

import pytest

from cart_service import CartService


@pytest.fixture
def service():
    return CartService()


@pytest.fixture
def apple(service):
    return service.create_product("Apple", 99, 10)


@pytest.fixture
def book(service):
    return service.create_product("Book", 1999, 3)


def assert_rejected(service, func, *args):
    """func(*args) must raise ValueError and leave the cart unchanged."""
    before = service.get_items()
    with pytest.raises(ValueError):
        func(*args)
    assert service.get_items() == before


class TestCreateProduct:
    def test_happy_path_returns_sequential_ids(self, service):
        assert service.create_product("Apple", 99, 10) == 1
        assert service.create_product("Book", 1999, 3) == 2

    def test_boundary_min_price_and_zero_stock(self, service):
        assert service.create_product("Sticker", 1, 0) == 1

    @pytest.mark.parametrize("name, price, stock", [
        ("Free", 0, 1),         # price must be > 0
        ("Neg", -100, 1),       # negative price
        ("Float", 9.99, 1),     # price must be integer cents
        ("Bool", True, 1),      # bool is not a valid price
        ("NegStock", 100, -1),  # stock must be >= 0
        ("", 100, 1),           # name must be non-empty
    ])
    def test_failure_invalid_values(self, service, name, price, stock):
        with pytest.raises(ValueError):
            service.create_product(name, price, stock)
        # The failed attempt did not consume an id.
        assert service.create_product("Pen", 150, 5) == 1


class TestAddItem:
    def test_happy_path_adds_new_line(self, service, apple):
        service.add_item(apple, 4)
        assert service.get_items() == {apple: 4}

    def test_happy_path_increments_existing_line(self, service, apple):
        service.add_item(apple, 4)
        service.add_item(apple, 3)
        assert service.get_items() == {apple: 7}

    def test_boundary_add_exactly_all_stock(self, service, book):
        service.add_item(book, 3)
        assert service.get_items() == {book: 3}

    def test_boundary_min_quantity_of_one(self, service, book):
        service.add_item(book, 1)
        assert service.get_items() == {book: 1}

    def test_failure_exceeds_stock(self, service, book):
        assert_rejected(service, service.add_item, book, 4)

    def test_failure_increment_exceeds_stock(self, service, book):
        service.add_item(book, 2)
        assert_rejected(service, service.add_item, book, 2)

    @pytest.mark.parametrize("qty", [0, -1, 1.5, True])
    def test_failure_invalid_quantity(self, service, apple, qty):
        assert_rejected(service, service.add_item, apple, qty)

    def test_failure_unknown_product(self, service):
        assert_rejected(service, service.add_item, 999, 1)


class TestRemoveItem:
    def test_happy_path_removes_line(self, service, apple, book):
        service.add_item(apple, 2)
        service.add_item(book, 1)
        assert service.remove_item(book) is True
        assert service.get_items() == {apple: 2}

    def test_boundary_remove_last_line_empties_cart(self, service, apple):
        service.add_item(apple, 1)
        assert service.remove_item(apple) is True
        assert service.get_items() == {}

    def test_failure_not_in_cart_returns_false(self, service, apple, book):
        # Per the starter docstring, this returns False instead of raising.
        service.add_item(apple, 2)
        assert service.remove_item(book) is False
        assert service.remove_item(999) is False
        assert service.get_items() == {apple: 2}


class TestUpdateQuantity:
    def test_happy_path_sets_quantity(self, service, apple):
        service.add_item(apple, 4)
        service.update_quantity(apple, 2)
        assert service.get_items() == {apple: 2}

    def test_boundary_zero_removes_line(self, service, apple):
        service.add_item(apple, 4)
        service.update_quantity(apple, 0)
        assert service.get_items() == {}

    def test_boundary_set_to_exact_stock(self, service, book):
        service.add_item(book, 1)
        service.update_quantity(book, 3)
        assert service.get_items() == {book: 3}

    def test_failure_exceeds_stock(self, service, book):
        service.add_item(book, 1)
        assert_rejected(service, service.update_quantity, book, 4)

    @pytest.mark.parametrize("qty", [-1, 1.5, True])
    def test_failure_invalid_quantity(self, service, apple, qty):
        service.add_item(apple, 2)
        assert_rejected(service, service.update_quantity, apple, qty)

    def test_failure_product_not_in_cart(self, service, apple, book):
        service.add_item(apple, 2)
        assert_rejected(service, service.update_quantity, book, 1)

    def test_failure_unknown_product(self, service):
        assert_rejected(service, service.update_quantity, 999, 1)


class TestGetItems:
    def test_happy_path_returns_contents(self, service, apple, book):
        service.add_item(apple, 2)
        service.add_item(book, 1)
        assert service.get_items() == {apple: 2, book: 1}

    def test_boundary_empty_cart(self, service):
        assert service.get_items() == {}

    def test_returned_dict_is_a_copy(self, service, apple):
        service.add_item(apple, 2)
        service.get_items()[apple] = 100
        assert service.get_items() == {apple: 2}


class TestGetTotal:
    def test_happy_path_sums_lines(self, service, apple, book):
        service.add_item(apple, 2)  # 2 * 99
        service.add_item(book, 1)   # 1 * 1999
        assert service.get_total() == 2197

    def test_boundary_empty_cart_is_zero(self, service):
        assert service.get_total() == 0

    def test_total_unchanged_after_failed_operation(self, service, book):
        service.add_item(book, 2)
        with pytest.raises(ValueError):
            service.add_item(book, 5)
        assert service.get_total() == 2 * 1999
