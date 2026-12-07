from concurrent.futures import ThreadPoolExecutor
from random import randint
from typing import NamedTuple


SIZE = 5_000_000
THREAD_COUNT = 4
L, R = -100, 100


class Result(NamedTuple):
    total: int
    minimum: int
    maximum: int
    count: int


def process_part(numbers, start, end, left, right):
    total = 0
    minimum = maximum = numbers[start]
    count = 0

    for i in range(start, end):
        value = numbers[i]
        total += value
        if value < minimum:
            minimum = value
        if value > maximum:
            maximum = value
        if left <= value <= right:
            count += 1

    return Result(total, minimum, maximum, count)


def process_parallel(numbers, thread_count, left, right):
    size = len(numbers)
    if not 1 <= thread_count <= size:
        raise ValueError("Число потоков должно быть от 1 до длины массива")

    with ThreadPoolExecutor(max_workers=thread_count) as pool:
        tasks = []
        for i in range(thread_count):
            start = i * size // thread_count
            end = (i + 1) * size // thread_count
            tasks.append(pool.submit(process_part, numbers, start, end, left, right))

        parts = [task.result() for task in tasks]

    return Result(
        sum(part.total for part in parts),
        min(part.minimum for part in parts),
        max(part.maximum for part in parts),
        sum(part.count for part in parts),
    )


numbers = [randint(-1000, 1000) for _ in range(SIZE)]
sequential = process_part(numbers, 0, len(numbers), L, R)
parallel = process_parallel(numbers, THREAD_COUNT, L, R)

print("Последовательно:", sequential)
print("Многопоточно:", parallel)
print("Результаты совпали" if sequential == parallel else "Результаты различаются")
