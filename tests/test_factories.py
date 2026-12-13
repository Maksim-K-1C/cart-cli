"""Дымовые тесты для фабрик операций."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from cartcli.factories import (
    create_category_filter,
    create_discount_applier,
    create_pipeline,
    create_tax_calculator,
)

PRODUCTS = [
    {"name": "Книга", "category": "book", "price": 500},
    {"name": "Журнал", "category": "magazine", "price": 1000},
]


class TestFactories(unittest.TestCase):
    def test_discount_applier(self) -> None:
        op = create_discount_applier(10)
        res = op(PRODUCTS)
        self.assertEqual(res[0]["price"], 450.0)
        self.assertEqual(res[1]["price"], 900.0)

    def test_category_filter(self) -> None:
        op = create_category_filter("book")
        res = op(PRODUCTS)
        self.assertEqual(len(res), 1)
        self.assertEqual(res[0]["name"], "Книга")

    def test_tax_calculator(self) -> None:
        op = create_tax_calculator(0.2)
        res = op(PRODUCTS)
        self.assertAlmostEqual(res[0]["price"], 600.0)

    def test_create_pipeline(self) -> None:
        pipe = create_pipeline([create_category_filter("book"), create_discount_applier(10)])
        res = pipe(PRODUCTS)
        self.assertEqual(len(res), 1)
        self.assertEqual(res[0]["price"], 450.0)


if __name__ == "__main__":
    unittest.main()
