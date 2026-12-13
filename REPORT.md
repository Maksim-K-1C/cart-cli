# Отчёт по лабораторной работе № 10

- **Репозиторий:** https://github.com/Maksim-K-1C/cart-cli.git
- **Вариант ЛР № 8:** `Closure_6` («Корзина покупок / Shopping Cart»)
- **Предметная область:** электронная коммерция — фильтрация товаров, расчёт скидок и налогов, анализ корзины покупок.

## 1. Обоснование формата входных данных

Выбран формат **JSON** (`.json`), так как каждый товар представляет собой структурированный объект с разнотипными полями (`name` — строка, `category` — строка, `price` — число), а стандартный модуль `json` обеспечивает строгую проверку синтаксиса и типов.

## 2. Таблица аргументов CLI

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

## 3. Проверка негативных сценариев и кодов выхода

| Сценарий | Команда | Вывод программы | Код выхода |
| :--- | :--- | :--- | :--- |
| Несуществующий файл | `py main.py -i data/no_such_file.json` | `Ошибка: файл 'data/no_such_file.json' не найден.` | `1` |
| Папка вместо файла | `py main.py -i data/` | `Ошибка: путь 'data/' указывает на директорию, а не на файл.` | `1` |
| Пустой файл | `py main.py -i data/empty.json` | `Предупреждение: файл 'data/empty.json' пуст. Продолжаем с пустым списком.` | `0` |
| Битый JSON | `py main.py -i data/broken.json` | `Ошибка формата данных в 'data/broken.json': Expecting property name enclosed in double quotes...` | `3` |
| Неверный аргумент `--mode` | `py main.py -i data/products.json --mode wrong_mode` | `cart-cli: error: argument --mode/-m: invalid choice: 'wrong_mode'` | `2` |

## 4. Запуск модульных (дымовых) тестов

```text
$ py -m unittest discover tests -v
test_call_and_history (test_analyzers.TestShoppingCart.test_call_and_history) ... ok
test_len_and_str (test_analyzers.TestShoppingCart.test_len_and_str) ... ok
test_count_calls (test_decorators.TestDecorators.test_count_calls) ... ok
test_log_calls_preserves_name (test_decorators.TestDecorators.test_log_calls_preserves_name) ... [LOG] my_func args=(3,) kwargs={}
[LOG] my_func -> 6
ok
test_retry_succeeds (test_decorators.TestDecorators.test_retry_succeeds) ... ok
test_category_filter (test_factories.TestFactories.test_category_filter) ... ok
test_create_pipeline (test_factories.TestFactories.test_create_pipeline) ... ok
test_discount_applier (test_factories.TestFactories.test_discount_applier) ... ok
test_tax_calculator (test_factories.TestFactories.test_tax_calculator) ... ok
test_len_and_iter (test_pipeline.TestCheckoutPipeline.test_len_and_iter) ... ok
test_process (test_pipeline.TestCheckoutPipeline.test_process) ... [Шаг: category_filter(book)] -> [{'name': 'Книга', 'category': 'book', 'price': 500}]
[Шаг: discount_applier(20%)] -> [{'name': 'Книга', 'category': 'book', 'price': 400.0}]
ok

----------------------------------------------------------------------
Ran 11 tests in 0.002s

OK
```

## 5. Пример содержимого журнала `data/app.log`

```text
[2026-12-13 19:51:50] [INFO] Запуск cart-cli v1.0.0                                                                                                           
[2026-12-13 19:51:50] [INFO] Аргументы: input=data/empty.json, output=data/output.json, mode=process, category=None, discount=None, tax=None, verbose=False
[2026-12-13 19:51:50] [WARNING] Файл пуст: data/empty.json             
[2026-12-13 19:51:50] [INFO] Загружено товаров из data/empty.json: 0  
[2026-12-13 19:51:50] [WARNING] Операции не заданы в режиме process              
[2026-12-13 19:51:50] [INFO] Результат сохранён в data/output.json (0 товаров)
[2026-12-13 19:51:50] [INFO] Работа завершена успешно 
[2026-12-13 19:52:22] [INFO] Запуск cart-cli v1.0.0                                                                                                        
[2026-12-13 19:52:22] [INFO] Аргументы: input=data/broken.json, output=data/output.json, mode=process, category=None, discount=None, tax=None, verbose=False      
[2026-12-13 19:52:22] [ERROR] Битый JSON или неверная структура в data/broken.json: Expecting property name enclosed in double quotes: line 1 column 2 (char 1)
```

## 6. Граф истории коммитов (`git log --graph --oneline --all`)

```text
*   3953e6a (HEAD -> main, origin/main) Merge branch 'docs/report'
|\  
| * 545143e (docs/report) docs: add lab report with negative tests and exit codes
|/  
* f751799 docs: add README with usage examples and CLI reference
* 582a4e7 (feature/cli) feat: add CLI interface and file IO with error handling
* ecfa6be (feature/refactoring) test: add smoke tests for factories, decorators, analyzer and pipeline
* 5fb3a18 refactor: split LR8 code into modular package
* 0be984f chore: initialize project structure and sample data
```