import sys

input = sys.stdin.readline

n, m, s = map(int, input().split())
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
        if curr < 0:
            order.append(-curr)
        elif not visited[curr]:
            visited[curr] = True
            stack.append(-curr)
            stack.extend(dir_points[curr])


for i in range(1, n + 1):
    if not visited[i]:
        dfs(i)

component = [0] * (n + 1)
count = 0
for i in reversed(order):
    if component[i]:
        continue
    count += 1
    stack = [i]
    component[i] = count
    while stack:
        curr = stack.pop()
        for point in back[curr]:
            if not component[point]:
                component[point] = count
                stack.append(point)

# В сжатом графе нужны только компоненты без входящих дорог.
has_input = [False] * (count + 1)
has_input[component[s]] = True
for i in range(1, n + 1):
    for point in dir_points[i]:
        if component[i] != component[point]:
            has_input[component[point]] = True

print(has_input[1:].count(False))