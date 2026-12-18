
n = int(input("Enter number of vertices: "))

print("Enter capacity matrix:")

graph = []

for i in range(n):
    row = list(map(int, input().split()))
    graph.append(row)

source = int(input("Enter source vertex: "))
sink = int(input("Enter sink vertex: "))

parent = [-1] * n
max_flow = 0

def bfs(residual, source, sink):
    visited = [False] * n
    queue = [source]
    visited[source] = True

    while queue:
        u = queue.pop(0)

        for v in range(n):
            if not visited[v] and residual[u][v] > 0:
                queue.append(v)
                visited[v] = True
                parent[v] = u

    return visited[sink]


while bfs(graph, source, sink):

    path_flow = float('inf')
    v = sink

    while v != source:
        u = parent[v]
        path_flow = min(path_flow, graph[u][v])
        v = u

    v = sink

    while v != source:
        u = parent[v]
        graph[u][v] -= path_flow
        graph[v][u] += path_flow
        v = u

    max_flow += path_flow

print("\nMaximum Flow =", max_flow)
print("Minimum Cut Capacity =", max_flow)
