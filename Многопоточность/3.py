from concurrent.futures import ThreadPoolExecutor
from math import isqrt
from time import perf_counter


def sieve(n):
    flags = [True] * (n + 1)
    flags[0] = False
    if n >= 1:
        flags[1] = False
    for p in range(2, isqrt(n) + 1):
        if flags[p]:
            for multiple in range(p * p, n + 1, p):
                flags[multiple] = False
    return flags


def count_segment(left, right, primes):
    # Обе границы входят в сегмент. Индекс 0 соответствует числу left.
    flags = [True] * (right - left + 1)
    for p in primes:
        if p * p > right:
            break
        first_multiple = ((left + p - 1) // p) * p
        for multiple in range(max(p * p, first_multiple), right + 1, p):
            flags[multiple - left] = False
    return flags.count(True)


def count_parallel(n, thread_count):
    if n < 2:
        return 0
    base_flags = sieve(isqrt(n))
    primes = [p for p in range(2, len(base_flags)) if base_flags[p]]
    size = n - 1  # Количество чисел от 2 до n включительно.
    with ThreadPoolExecutor(max_workers=thread_count) as pool:
        tasks = []
        for i in range(thread_count):
            left = 2 + i * size // thread_count
            right = 1 + (i + 1) * size // thread_count
            tasks.append(pool.submit(count_segment, left, right, primes))
        total = 0
        for task in tasks:
            total += task.result()
    return total



for n in (1_000_000, 5_000_000, 10_000_000):
    start = perf_counter()
    expected = sieve(n).count(True)
    print(f"N = {n}, последовательно: {perf_counter() - start:.4f} с, простых: {expected}")

    for threads in (1, 2, 4, 8):
        start = perf_counter()
        result = count_parallel(n, threads)
        print(f"Потоков {threads}: {perf_counter() - start:.4f} с")
        assert result == expected, "Количество простых чисел различается"

# Время в секундах
# N            Простых   Последовательно   1 поток   2 потока   4 потока   8 потоков
#  1 000 000    78 498        0.0666        0.0798     0.0759     0.0785     0.0836
#  5 000 000   348 513        0.2968        0.3924     0.4075     0.4106     0.4005
# 10 000 000   664 579        0.5919        0.8293     0.8390     0.8270     0.8247
