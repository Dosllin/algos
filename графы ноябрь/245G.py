import sys

input = sys.stdin.readline

m = int(input())
friends = {}
for _ in range(m):
    a, b = input().split()
    friends.setdefault(a, []).append(b)
    friends.setdefault(b, []).append(a)

n = len(friends)
idx = {name: i for i, name in enumerate(friends)}
mask = {}
for name in friends:
    mask[name] = sum(1 << idx[friend] for friend in friends[name])

print(n)
for name in friends:
    candidates = (1 << n) - 1
    candidates ^= mask[name] | (1 << idx[name])

    # Складываем по одному общему другу сразу для всех кандидатов.
    bits = []
    for friend in friends[name]:
        curr = mask[friend] & candidates
        i = 0
        while curr:
            if i == len(bits):
                bits.append(0)
            carry = curr & bits[i]
            bits[i] ^= curr
            curr = carry
            i += 1

    # Оставляем кандидатов с максимальным числом общих друзей.
    for bit in reversed(bits):
        if candidates & bit:
            candidates &= bit
    print(name, candidates.bit_count())