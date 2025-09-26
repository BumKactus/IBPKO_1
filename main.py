def fibonacci(n):
    """
    Возвращает список первых n чисел Фибоначчи.

    Args:
        n (int): Количество чисел Фибоначчи для генерации

    Returns:
        list: Список чисел Фибоначчи
    """
    if not isinstance(n, int):
        raise TypeError("n должно быть целым числом")
    if n < 0:
        raise ValueError("n должно быть неотрицательным")
    if n == 0:
        return []
    elif n == 1:
        return [0]

    fib_sequence = [0, 1]
    for i in range(2, n):
        fib_sequence.append(fib_sequence[i - 1] + fib_sequence[i - 2])

    return fib_sequence[:n]


def bubble_sort(numbers):
    """
    Сортирует список чисел методом пузырька.

    Args:
        numbers (list): Список чисел для сортировки

    Returns:
        list: Отсортированный список
    """
    if not isinstance(numbers, list):
        raise TypeError("Входные данные должны быть списком")

    # Проверяем, что все элементы - числа
    for num in numbers:
        if not isinstance(num, (int, float)):
            raise TypeError("Все элементы списка должны быть числами")

    sorted_list = numbers.copy()
    n = len(sorted_list)

    for i in range(n):
        for j in range(0, n - i - 1):
            if sorted_list[j] > sorted_list[j + 1]:
                sorted_list[j], sorted_list[j + 1] = sorted_list[j + 1], sorted_list[j]

    return sorted_list


def eratosthenes_sieve(n):
    """
    Находит все простые числа до n с помощью решета Эратосфена.

    Args:
        n (int): Верхняя граница поиска простых чисел

    Returns:
        list: Список простых чисел до n
    """
    if not isinstance(n, int):
        raise TypeError("n должно быть целым числом")
    if n < 2:
        return []

    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False

    for i in range(2, int(n ** 0.5) + 1):
        if is_prime[i]:
            for j in range(i * i, n + 1, i):
                is_prime[j] = False

    primes = [i for i in range(2, n + 1) if is_prime[i]]
    return primes