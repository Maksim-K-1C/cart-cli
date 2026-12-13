"""Дымовые тесты для класса ShoppingCart."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from cartcli.analyzers import ShoppingCart
from cartcli.factories import create_category_filter, create_discount_applier

PRODUCTS = [
    {"name": "Книга", "category": "book", "price": 500},
    {"name": "Журнал", "category": "magazine", "price": 1000},
]


class TestShoppingCart(unittest.TestCase):
    def test_len_and_str(self) -> None:
        cart = ShoppingCart(PRODUCTS)
        self.assertEqual(len(cart), 2)
        self.assertIn("Книга", str(cart))

    def test_call_and_history(self) -> None:
        cart = ShoppingCart(PRODUCTS)
        cart(create_category_filter("book"))
        cart(create_discount_applier(10))
        self.assertEqual(len(cart), 1)
        self.assertEqual(len(cart.history()), 2)


if __name__ == "__main__":
    unittest.main()
