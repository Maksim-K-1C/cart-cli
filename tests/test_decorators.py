"""Дымовые тесты для декораторов."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from cartcli.decorators import count_calls, log_calls, retry


class TestDecorators(unittest.TestCase):
    def test_count_calls(self) -> None:
        @count_calls
        def sample(x: int) -> int:
            return x + 1

        sample(1)
        sample(2)
        self.assertEqual(sample.call_count, 2)  

    def test_log_calls_preserves_name(self) -> None:
        @log_calls
        def my_func(x: int) -> int:
            return x * 2

        self.assertEqual(my_func.__name__, "my_func")
        self.assertEqual(my_func(3), 6)

    def test_retry_succeeds(self) -> None:
        attempts = 0

        @retry(times=3)
        def flaky() -> str:
            nonlocal attempts
            attempts += 1
            if attempts < 2:
                raise RuntimeError("fail")
            return "ok"

        self.assertEqual(flaky(), "ok")


if __name__ == "__main__":
    unittest.main()
