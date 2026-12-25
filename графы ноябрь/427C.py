import sys

input = sys.stdin.readline

n = int(input())
cost = [0] + list(map(int, input().split()))
m = int(input())
dir_points = [[] for _ in range(n + 1)]
back = [[] for _ in range(n + 1)]
for _ in range(m):
    a, b = map(int, input().split())
    dir_points[a].append(b)
    back[b].append(a)

visited = [False] * (n + 1)
order = []


def dfs(start):
    stack = [start]
    while stack:
        curr = stack.pop()
        if curr < 0:  # выход из вершины
            order.append(-curr)
        elif not visited[curr]:
            visited[curr] = True
            stack.append(-curr)
            stack.extend(dir_points[curr])


for i in range(1, n + 1):
    if not visited[i]:
        dfs(i)

ans = 0
ways = 1
visited = [False] * (n + 1)
for i in reversed(order):
    if visited[i]:
        continue
    stack = [i]
    visited[i] = True
    prices = []
    while stack:
        curr = stack.pop()
        prices.append(cost[curr])
        for point in back[curr]:
            if not visited[point]:
                visited[point] = True
                stack.append(point)

    min_price = min(prices)
    ans += min_price
    ways = ways * prices.count(min_price) % 1000000007

print(ans, ways)