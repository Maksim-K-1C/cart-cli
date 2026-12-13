"""Дымовые тесты для класса CheckoutPipeline."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from cartcli.factories import create_category_filter, create_discount_applier
from cartcli.pipeline import CheckoutPipeline

PRODUCTS = [
    {"name": "Книга", "category": "book", "price": 500},
    {"name": "Журнал", "category": "magazine", "price": 1000},
]


class TestCheckoutPipeline(unittest.TestCase):
    def test_process(self) -> None:
        pipeline = CheckoutPipeline([create_category_filter("book"), create_discount_applier(20)])
        result = pipeline.process(PRODUCTS)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["price"], 400.0)

    def test_len_and_iter(self) -> None:
        ops = [create_category_filter("book"), create_discount_applier(20)]
        pipeline = CheckoutPipeline(ops)
        self.assertEqual(len(pipeline), 2)
        self.assertEqual(list(pipeline), ops)


if __name__ == "__main__":
    unittest.main()
