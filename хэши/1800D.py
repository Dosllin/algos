# Удалить две соседние буквы
import sys

input = sys.stdin.readline
base = 31
mod1 = 10**9 + 7
mod2 = 10**9 + 9

t = int(input())
for _ in range(t):
    n = int(input())
    s = input().strip()

    # Сначала удаляем последние две буквы.
    h1 = h2 = 0
    for letter in s[:-2]:
        h1 = (h1 * base + ord(letter)) % mod1
        h2 = (h2 * base + ord(letter)) % mod2
    seen = {(h1, h2)}

    # Сдвигаем удаляемую пару влево. В результате меняется одна буква.
    power1 = power2 = 1
    for i in range(n - 3, -1, -1):
        diff = ord(s[i + 2]) - ord(s[i])
        h1 = (h1 + diff * power1) % mod1
        h2 = (h2 + diff * power2) % mod2
        seen.add((h1, h2))
        power1 = power1 * base % mod1
        power2 = power2 * base % mod2

    print(len(seen))
