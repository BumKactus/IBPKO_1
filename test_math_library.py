import pytest
from main import fibonacci, bubble_sort, eratosthenes_sieve


class TestFibonacci:
    """Тесты для функции fibonacci"""

    # Позитивные тесты
    def test_fibonacci_positive(self):
        assert fibonacci(0) == []
        assert fibonacci(1) == [0]
        assert fibonacci(5) == [0, 1, 1, 2, 3]
        assert fibonacci(10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]

    # Негативные тесты
    def test_fibonacci_negative_n(self):
        with pytest.raises(ValueError):
            fibonacci(-1)

    def test_fibonacci_invalid_type(self):
        with pytest.raises(TypeError):
            fibonacci("5")
        with pytest.raises(TypeError):
            fibonacci(5.5)


class TestBubbleSort:
    """Тесты для функции bubble_sort"""

    # Позитивные тесты
    def test_bubble_sort_positive(self):
        assert bubble_sort([3, 1, 4, 2]) == [1, 2, 3, 4]
        assert bubble_sort([5]) == [5]
        assert bubble_sort([]) == []
        assert bubble_sort([3.5, 1.2, 2.7]) == [1.2, 2.7, 3.5]
        assert bubble_sort([5, 3, 3, 1]) == [1, 3, 3, 5]

    # Негативные тесты
    def test_bubble_sort_invalid_input(self):
        with pytest.raises(TypeError):
            bubble_sort("not a list")

    def test_bubble_sort_invalid_elements(self):
        with pytest.raises(TypeError):
            bubble_sort([1, 2, "three"])


class TestEratosthenesSieve:
    """Тесты для функции eratosthenes_sieve"""

    # Позитивные тесты
    def test_eratosthenes_positive(self):
        assert eratosthenes_sieve(2) == [2]
        assert eratosthenes_sieve(10) == [2, 3, 5, 7]
        assert eratosthenes_sieve(20) == [2, 3, 5, 7, 11, 13, 17, 19]
        assert eratosthenes_sieve(1) == []
        assert eratosthenes_sieve(0) == []

    # Негативные тесты
    def test_eratosthenes_invalid_type(self):
        with pytest.raises(TypeError):
            eratosthenes_sieve("10")
        with pytest.raises(TypeError):
            eratosthenes_sieve(10.5)


if __name__ == "__main__":
    pytest.main()