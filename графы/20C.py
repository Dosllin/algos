import sys
from heapq import heappop, heappush

input = sys.stdin.readline

n, m = map(int, input().split())
dir_points = [[] for _ in range(n + 1)]
for _ in range(m):
    a, b, w = map(int, input().split())
    dir_points[a].append((b, w))
    dir_points[b].append((a, w))

distance = [float('inf')] * (n + 1)
parent = [0] * (n + 1)
distance[1] = 0
queue = [(0, 1)]

while queue:
    curr_dist, curr = heappop(queue)
    if curr_dist > distance[curr]:
        continue
    if curr == n:
        break
    for point, weight in dir_points[curr]:
        new_dist = curr_dist + weight
        if new_dist < distance[point]:
            distance[point] = new_dist
            parent[point] = curr
            heappush(queue, (new_dist, point))

if parent[n] == 0:
    print(-1)
else:
    path = []
    curr = n
    while curr:  # идём по родителям от n до 1
        path.append(curr)
        curr = parent[curr]
    print(*reversed(path))
