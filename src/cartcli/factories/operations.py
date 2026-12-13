"""Фабрики операций с товарами на основе замыканий."""

from typing import Any, Callable

Product = dict[str, Any]
Operation = Callable[[list[Product]], list[Product]]


def create_discount_applier(percent: float) -> Operation:
    """Возвращает функцию, применяющую скидку percent% к цене каждого товара."""

    def price_recalculation(items: list[Product]) -> list[Product]:
        result = []
        for el in items:
            new_price = el["price"] * (1 - percent / 100)
            result.append({**el, "price": new_price})
        return result

    price_recalculation.__name__ = f"discount_applier({percent}%)"
    return price_recalculation


def create_category_filter(category: str) -> Operation:
    """Возвращает функцию, оставляющую только товары заданной категории."""

    def category_search(items: list[Product]) -> list[Product]:
        result = []
        for el in items:
            if el["category"] == category:
                result.append({**el})
        return result

    category_search.__name__ = f"category_filter({category})"
    return category_search


def create_tax_calculator(rate: float) -> Operation:
    """Возвращает функцию, прибавляющую налог rate (в долях) к цене каждого товара."""

    def tax_recalculation(items: list[Product]) -> list[Product]:
        result = []
        for el in items:
            new_price = el["price"] * (1 + rate)
            result.append({**el, "price": new_price})
        return result

    tax_recalculation.__name__ = f"tax_calculator({rate})"
    return tax_recalculation


def create_pipeline(operations: list[Operation]) -> Operation:
    """Возвращает функцию, применяющую список операций последовательно."""

    def run_all(items: list[Product]) -> list[Product]:
        current = items
        for op in operations:
            current = op(current)
        return current

    run_all.__name__ = "pipeline"
    return run_all
