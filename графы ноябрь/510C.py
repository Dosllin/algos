from collections import deque

n = int(input())
names = [input() for _ in range(n)]
letters = 'abcdefghijklmnopqrstuvwxyz'
dir_points = {i: [] for i in letters}
count = {i: 0 for i in letters}

for i in range(n - 1):
    first, second = names[i], names[i + 1]
    if len(first) > len(second) and first.startswith(second):
        print('Impossible')
        raise SystemExit
    for a, b in zip(first, second):
        if a != b:
            dir_points[a].append(b)
            count[b] += 1
            break

queue = deque(i for i in letters if count[i] == 0)
ans = []
while queue:
    curr = queue.popleft()
    ans.append(curr)
    for point in dir_points[curr]:
        count[point] -= 1
        if count[point] == 0:
            queue.append(point)

if len(ans) == 26:
    print(''.join(ans))
else:
    print('Impossible')