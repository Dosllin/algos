import sys

input = sys.stdin.readline
base = 31
mod = 10**9 + 7


def word_hash(word):
    value = 0
    for letter in word:
        value = (value * base + ord(letter)) % mod
    return value


def has_match(word):
    hashes = hashes_by_length.get(len(word))
    if not hashes:
        return False

    value = word_hash(word)
    power = 1
    for i in range(len(word) - 1, -1, -1):
        for letter in 'abc':
            if letter == word[i]:
                continue
            diff = ord(letter) - ord(word[i])
            new_hash = (value + diff * power) % mod
            # При совпадении хеша проверяем само слово.
            if new_hash in hashes and word[:i] + letter + word[i + 1:] in words:
                return True
        power = power * base % mod
    return False


n, m = map(int, input().split())
words = set()
hashes_by_length = {}
for _ in range(n):
    word = input().strip()
    words.add(word)
    hashes_by_length.setdefault(len(word), set()).add(word_hash(word))

for _ in range(m):
    word = input().strip()
    print('YES' if has_match(word) else 'NO')
