"""Конвейер последовательной обработки товаров."""

from typing import Any, Callable, Iterator

Product = dict[str, Any]
Operation = Callable[[list[Product]], list[Product]]


class CheckoutPipeline:
    """Конвейер, последовательно применяющий операции к списку товаров."""

    def __init__(self, operations: list[Operation]) -> None:
        self._operations: list[Operation] = list(operations)

    def process(self, items: list[Product]) -> list[Product]:
        """Применяет все операции по очереди с выводом промежуточных результатов."""
        current_items = list(items)
        for op in self._operations:
            current_items = op(current_items)
            op_name = getattr(op, "__name__", str(op))
            print(f"[Шаг: {op_name}] -> {current_items}")
        return current_items

    def __len__(self) -> int:
        return len(self._operations)

    def __iter__(self) -> Iterator[Operation]:
        return iter(self._operations)
