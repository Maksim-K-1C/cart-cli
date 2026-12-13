#!/usr/bin/env python3
"""CLI-утилита для обработки товаров и расчёта корзины покупок."""

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).parent / "src"))

from cartcli import __version__
from cartcli.analyzers import ShoppingCart
from cartcli.decorators import log_calls
from cartcli.factories import (
    create_category_filter,
    create_discount_applier,
    create_tax_calculator,
)
from cartcli.pipeline import CheckoutPipeline

LOG_FILE = Path("data/app.log")


def write_log(message: str, level: str = "INFO") -> None:
    """Дописывает сообщение с временной меткой в журнал data/app.log."""
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{stamp}] [{level}] {message}\n")


def parse_args() -> argparse.Namespace:
    """Разбирает аргументы командной строки."""
    parser = argparse.ArgumentParser(
        prog="cart-cli",
        description="CLI-утилита для обработки корзины покупок",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Примеры запуска:
  py main.py -i data/products.json -o data/output.json --category book --discount 10
  py main.py -i data/products.json --discount 15 --tax 0.2 --mode process -v
  py main.py -i data/products.json --category book --mode analyze
  py main.py -i data/products.json --mode stats
        """,
    )

    parser.add_argument(
        "--input", "-i",
        required=True,
        help="Путь к входному JSON-файлу со списком товаров",
    )
    parser.add_argument(
        "--output", "-o",
        default="data/output.json",
        help="Путь к выходному JSON-файлу (по умолчанию: data/output.json)",
    )
    parser.add_argument(
        "--mode", "-m",
        choices=["process", "analyze", "stats"],
        default="process",
        help="Режим работы утилиты: process, analyze или stats (по умолчанию: process)",
    )
    parser.add_argument(
        "--category",
        type=str,
        default=None,
        help="Фильтр товаров по категории (например: book, magazine)",
    )
    parser.add_argument(
        "--discount",
        type=float,
        default=None,
        help="Размер скидки в процентах (например: 10)",
    )
    parser.add_argument(
        "--tax",
        type=float,
        default=None,
        help="Налоговая ставка в долях (например: 0.2 для 20%%)",
    )
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Подробный вывод шагов обработки с использованием декоратора @log_calls",
    )

    return parser.parse_args()


def load_products(filepath: str) -> list[dict[str, Any]]:
    """Читает и валидирует список товаров из JSON-файла."""
    path = Path(filepath)

    if not path.exists():
        print(f"Ошибка: файл '{filepath}' не найден.")
        write_log(f"Файл не найден: {filepath}", "ERROR")
        sys.exit(1)

    if not path.is_file():
        print(f"Ошибка: путь '{filepath}' указывает на директорию, а не на файл.")
        write_log(f"Указана директория вместо файла: {filepath}", "ERROR")
        sys.exit(1)

    try:
        if path.stat().st_size == 0:
            print(f"Предупреждение: файл '{filepath}' пуст. Продолжаем с пустым списком.")
            write_log(f"Файл пуст: {filepath}", "WARNING")
            return []

        raw_text = path.read_text(encoding="utf-8")
        if not raw_text.strip():
            print(f"Предупреждение: файл '{filepath}' пуст. Продолжаем с пустым списком.")
            write_log(f"Файл содержит только пробельные символы: {filepath}", "WARNING")
            return []

        data = json.loads(raw_text)
        if not isinstance(data, list) or not all(isinstance(el, dict) for el in data):
            raise ValueError("Корневой элемент JSON должен быть списком объектов-товаров.")
        for item in data:
            if "name" not in item or "category" not in item or "price" not in item:
                raise ValueError("Каждый товар должен содержать поля 'name', 'category', 'price'.")
        return data

    except PermissionError:
        print(f"Ошибка: нет прав на чтение файла '{filepath}'.")
        write_log(f"Нет прав на чтение: {filepath}", "ERROR")
        sys.exit(1)
    except (json.JSONDecodeError, ValueError) as exc:
        print(f"Ошибка формата данных в '{filepath}': {exc}")
        write_log(f"Битый JSON или неверная структура в {filepath}: {exc}", "ERROR")
        sys.exit(3)


def save_products(filepath: str, products: list[dict[str, Any]]) -> None:
    """Сохраняет результат обработки в JSON-файл."""
    path = Path(filepath)
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(
            json.dumps(products, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
    except PermissionError:
        print(f"Ошибка: нет прав на запись в '{filepath}'.")
        write_log(f"Нет прав на запись: {filepath}", "ERROR")
        sys.exit(2)


def build_operations(args: argparse.Namespace) -> list[Any]:
    """Собирает список операций из аргументов командной строки."""
    operations = []
    if args.category is not None:
        operations.append(create_category_filter(args.category))
    if args.discount is not None:
        operations.append(create_discount_applier(args.discount))
    if args.tax is not None:
        operations.append(create_tax_calculator(args.tax))

    if args.verbose:
        operations = [log_calls(op) for op in operations]

    return operations


def mode_process(products: list[dict[str, Any]], args: argparse.Namespace) -> list[dict[str, Any]]:
    """Режим конвейерной обработки через CheckoutPipeline."""
    operations = build_operations(args)
    if not operations:
        print("Предупреждение: операции не заданы — возвращаю исходные товары без изменений.")
        write_log("Операции не заданы в режиме process", "WARNING")
        return products

    pipeline = CheckoutPipeline(operations)
    result = pipeline.process(products)
    for op in pipeline:
        op_name = getattr(op, "__name__", str(op))
        write_log(f"Применена операция: {op_name}")
    write_log(f"После конвейера осталось товаров: {len(result)}")
    return result


def mode_analyze(products: list[dict[str, Any]], args: argparse.Namespace) -> list[dict[str, Any]]:
    """Режим анализа через класс ShoppingCart."""
    cart = ShoppingCart(products)
    print(f"Начальное состояние: {cart}")
    print(f"Товаров в корзине: {len(cart)}")

    operations = build_operations(args)
    if not operations:
        print("Предупреждение: операции не заданы — история операций пуста.")
        write_log("Операции не заданы в режиме analyze", "WARNING")

    for op in operations:
        cart(op)
        op_name = getattr(op, "__name__", str(op))
        write_log(f"ShoppingCart применил {op_name}, товаров: {len(cart)}")

    print(f"После обработки: {cart}")
    print(f"История операций: {cart.history()}")
    return cart.items


def mode_stats(products: list[dict[str, Any]], args: argparse.Namespace) -> list[dict[str, Any]]:
    """Режим сводной статистики по корзине товаров."""
    cart = ShoppingCart(products)
    total = len(cart)
    if total == 0:
        print("Статистика: корзина пуста (0 товаров).")
        write_log("Статистика запрошена для пустого списка", "INFO")
        return products

    categories = sorted({str(p["category"]) for p in products})
    prices = [float(p["price"]) for p in products]
    total_sum = sum(prices)

    print("Сводная статистика корзины:")
    print(f"  Всего товаров:        {total}")
    print(f"  Уникальных категорий: {len(categories)} ({', '.join(categories)})")
    print(f"  Диапазон цен:         {min(prices):.2f} — {max(prices):.2f} руб.")
    print(f"  Общая стоимость:      {total_sum:.2f} руб. (средняя: {total_sum / total:.2f} руб.)")
    write_log(f"Сформирована статистика по {total} товарам, сумма={total_sum:.2f}")
    return products


def main() -> int:
    """Точка входа CLI-утилиты."""
    args = parse_args()

    write_log(f"Запуск cart-cli v{__version__}")
    write_log(
        f"Аргументы: input={args.input}, output={args.output}, mode={args.mode}, "
        f"category={args.category}, discount={args.discount}, tax={args.tax}, verbose={args.verbose}"
    )

    if args.verbose:
        print(f"=== cart-cli v{__version__} (режим: {args.mode}) ===")

    products = load_products(args.input)
    write_log(f"Загружено товаров из {args.input}: {len(products)}")

    handlers = {
        "process": mode_process,
        "analyze": mode_analyze,
        "stats": mode_stats,
    }
    result = handlers[args.mode](products, args)

    save_products(args.output, result)
    write_log(f"Результат сохранён в {args.output} ({len(result)} товаров)")
    print(f"Результат сохранён в: {args.output}")

    write_log("Работа завершена успешно")
    return 0


if __name__ == "__main__":
    sys.exit(main())
