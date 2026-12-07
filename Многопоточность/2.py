from concurrent.futures import ThreadPoolExecutor
from random import Random
from time import perf_counter


def multiply_rows(a, b, result, start, end):
    n = len(a)
    for i in range(start, end):
        for j in range(n):
            total = 0
            for k in range(n):
                total += a[i][k] * b[k][j]
            result[i][j] = total


def multiply_sequential(a, b):
    size = len(a)
    result = [[0] * size for _ in range(size)]
    multiply_rows(a, b, result, 0, size)
    return result


def multiply_parallel(a, b, thread_count):
    size = len(a)
    result = [[0] * size for _ in range(size)]

    with ThreadPoolExecutor(max_workers=thread_count) as pool:
        tasks = []
        for i in range(thread_count):
            start = i * size // thread_count
            end = (i + 1) * size // thread_count
            # Каждый поток записывает только свои строки общей матрицы.
            tasks.append(pool.submit(multiply_rows, a, b, result, start, end))
        for task in tasks:
            task.result()
    return result



random = Random(42)
for size in (100, 300, 500):
    a = [[random.randint(-9, 9) for _ in range(size)] for _ in range(size)]
    b = [[random.randint(-9, 9) for _ in range(size)] for _ in range(size)]

    start = perf_counter()
    expected = multiply_sequential(a, b)
    print(f"N = {size}, последовательно: {perf_counter() - start:.4f} с")

    for threads in (1, 2, 4, 8):
        start = perf_counter()
        result = multiply_parallel(a, b, threads)
        print(f"Потоков {threads}: {perf_counter() - start:.4f} с")
        assert result == expected, "Матрицы различаются"

# Время в секундах
# Размер     Последовательно   1 поток   2 потока   4 потока   8 потоков
# 100 x 100       0.0822        0.0728     0.0752     0.0727     0.0767
# 300 x 300       1.9783        1.9924     1.9913     2.0782     2.0422
# 500 x 500       9.9071        9.8501    10.1152     9.9234     9.9393
