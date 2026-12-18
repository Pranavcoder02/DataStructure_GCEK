
from collections import deque

n = int(input("Enter number of vertices: "))

print("Enter capacity matrix:")

graph = []

for i in range(n):
    row = list(map(int, input().split()))
    graph.append(row)

source = int(input("Enter source vertex: "))
sink = int(input("Enter sink vertex: "))

residual = [row[:] for row in graph]


def bfs(source, sink, parent):
    visited = [False] * n
    queue = deque([source])
    visited[source] = True

    while queue:
        u = queue.popleft()

        for v in range(n):
            if not visited[v] and residual[u][v] > 0:
                queue.append(v)
                visited[v] = True
                parent[v] = u

    return visited[sink]


def edmonds_karp(source, sink):
    max_flow = 0
    parent = [-1] * n

    while bfs(source, sink, parent):

        path_flow = float('inf')
        v = sink

        while v != source:
            u = parent[v]
            path_flow = min(path_flow, residual[u][v])
            v = u

        v = sink

        while v != source:
            u = parent[v]
            residual[u][v] -= path_flow
            residual[v][u] += path_flow
            v = u

        max_flow += path_flow

    return max_flow


result = edmonds_karp(source, sink)

print("\nMaximum Flow =", result)
