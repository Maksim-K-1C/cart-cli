"""Класс ShoppingCart для хранения товаров и применения операций."""

from typing import Any, Callable

Product = dict[str, Any]


class ShoppingCart:
    """Корзина покупок, поддерживающая применение операций и ведение истории."""

    def __init__(self, items: list[Product] | None = None) -> None:
        self._items: list[Product] = list(items) if items else []
        self._history: list[str] = []

    def history(self) -> list[str]:
        """Возвращает список имён применённых операций."""
        return list(self._history)

    @property
    def items(self) -> list[Product]:
        """Возвращает копию текущего списка товаров."""
        return list(self._items)

    def __len__(self) -> int:
        return len(self._items)

    def __str__(self) -> str:
        if not self._items:
            return "Корзина пуста (всего товаров: 0)"

        preview = ", ".join(
            f"{item['name']} ({item['price']:.2f} руб.)" for item in self._items[:3]
        )
        return f"Корзина: {preview} (всего товаров: {len(self._items)})"

    def __call__(self, operation: Callable[[list[Product]], list[Product]]) -> "ShoppingCart":
        """Применяет операцию к товарам и записывает её имя в историю."""
        self._items = operation(self._items)
        op_name = getattr(operation, "__name__", str(operation))
        self._history.append(op_name)
        return self
