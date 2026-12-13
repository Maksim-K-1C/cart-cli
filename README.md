# cart-cli

CLI-утилита для фильтрации, расчёта скидок и налогов, а также анализа корзины покупок.

- **Репозиторий:** https://github.com/Maksim-K-1C/cart-cli.git
- **Вариант ЛР № 8:** `Closure_6` («Корзина покупок / Shopping Cart»)
- **Предметная область:** электронная коммерция — обработка списка товаров и оформление заказа.

## Обоснование формата входных данных

Выбран формат **JSON**, так как каждый товар представляет собой структурированную запись с разнотипными полями (`name` — строка, `category` — строка, `price` — число).

## Структура проекта

```text
cart-cli/
├── README.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── main.py
├── data/
│   └── products.json
├── examples/
│   └── demo_usage.sh
├── src/
│   └── cartcli/
│       ├── __init__.py
│       ├── factories/
│       │   ├── __init__.py
│       │   └── operations.py
│       ├── decorators/
│       │   ├── __init__.py
│       │   └── tools.py
│       ├── analyzers/
│       │   ├── __init__.py
│       │   └── cart.py
│       └── pipeline/
│           ├── __init__.py
│           └── processor.py
└── tests/
    ├── __init__.py
    ├── test_factories.py
    ├── test_decorators.py
    ├── test_analyzers.py
    └── test_pipeline.py
```

## Установка и требования

Требуется **Python 3.10+**. Внешние библиотеки не используются (только стандартная библиотека).

```bash
git clone https://github.com/Maksim-K-1C/cart-cli.git
cd cart-cli
```

## Примеры запуска

```bash
# 1. Фильтрация по категории и применение скидки 10%
py main.py -i data/products.json -o data/output.json --category book --discount 10

# 2. Конвейер со скидкой 15%, налогом 20% и подробным логированием
py main.py -i data/products.json --discount 15 --tax 0.2 --mode process -v

# 3. Режим анализатора с выводом истории операций
py main.py -i data/products.json --category book --mode analyze

# 4. Сводная статистика по товарам
py main.py -i data/products.json --mode stats
```

## Формат входного файла

```json
[
  {"name": "Книга", "category": "book", "price": 500},
  {"name": "Журнал", "category": "magazine", "price": 1000}
]
```

## Аргументы CLI

| Аргумент | Короткий | Тип | Обязательный | По умолчанию | Описание |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `--input` | `-i` | `str` | Да | — | Путь к входному JSON-файлу |
| `--output` | `-o` | `str` | Нет | `data/output.json` | Путь к выходному JSON-файлу |
| `--mode` | `-m` | `str` | Нет | `process` | Режим работы: `process`, `analyze`, `stats` |
| `--category` | — | `str` | Нет | `None` | Фильтрация товаров по категории |
| `--discount` | — | `float` | Нет | `None` | Применение скидки в процентах |
| `--tax` | — | `float` | Нет | `None` | Начисление налога в долях (`0.2` = 20%) |
| `--verbose` | `-v` | флаг | Нет | `False` | Подробный вывод с декоратором `@log_calls` |
| `--help` | `-h` | — | Нет | — | Вывод справки |

## Запуск тестов

```bash
py -m unittest discover tests -v
```

## Автор

Студент группы ИТ-5 Кудряшов Максим, курс «Программирование на Python», ЛР № 10.
