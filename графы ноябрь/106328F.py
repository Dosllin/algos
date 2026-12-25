import sys
from decimal import Decimal, getcontext

input = sys.stdin.readline
mod = 998244353

# В каждом блоке помещается сумма до 100001 произведения по модулю mod.
width = 24
getcontext().prec = 5000000
getcontext().Emax = 5000000


def pack(arr):
    return Decimal(''.join(str(x).zfill(width) for x in arr))


def multiply(a, b, start, end):
    size = len(a) + len(b) - 1
    value = str(pack(a) * pack(b)).zfill(size * width)
    return [int(value[i:i + width]) % mod
            for i in range(start * width, end * width, width)]


def inverse(arr):
    n = len(arr)
    if n == 1:
        return [1]
    # Сначала находим первую половину обратного ряда, затем вторую.
    mid = (n + 1) // 2
    result = inverse(arr[:mid])
    error = multiply(arr, result, mid, n)
    extra = multiply(error, result, 0, n - mid)
    result.extend((-x) % mod for x in extra)
    return result


t = int(input())
queries = list(map(int, sys.stdin.read().split()))
n = max(queries)
limit = n // 2

# Вероятность вернуться в начало через 2*i шагов.
back = [1]
inv = [0, 1]
half = (mod + 1) // 2
for i in range(2, limit + 1):
    inv.append(mod - mod // i * inv[mod % i] % mod)
for i in range(1, limit + 1):
    ratio = (2 * i - 1) * inv[i] * half % mod
    back.append(back[-1] * ratio * ratio % mod)

ans = []
prob = 0
total = 0
for x in inverse(back):
    prob = (prob + x) % mod
    # На шагах 2*i и 2*i+1 вероятность попасть в новую клетку одинакова.
    total = (total + prob) % mod
    ans.append(total)
    total = (total + prob) % mod
    ans.append(total)

print('\n'.join(str(ans[i]) for i in queries))
