import sys

input = sys.stdin.readline

n = int(input())
points = [tuple(map(int, input().split())) for _ in range(n)]
cost = list(map(int, input().split()))
k = list(map(int, input().split()))


def prim(points, cost, k):
    parent = [-1] * n
    stations = []
    wires = []
    ans = 0
    left = list(range(n))

    while left:
        curr = min(left, key=cost.__getitem__)
        left.remove(curr)
        ans += cost[curr]

        if parent[curr] == -1:
            stations.append(curr + 1)
        else:
            wires.append((parent[curr] + 1, curr + 1))

        x, y = points[curr]
        for i in left:
            x1, y1 = points[i]
            distance = abs(x - x1) + abs(y - y1)
            price = distance * (k[i] + k[curr])
            if price < cost[i]:
                cost[i] = price
                parent[i] = curr
    return ans, stations, wires


ans, stations, wires = prim(points, cost, k)

print(ans)
print(len(stations))
print(*stations)
print(len(wires))
for a, b in wires:
    print(a, b)