
n = int(input("Enter number of vertices: "))

print("Enter adjacency matrix:")

graph = []

for i in range(n):
    row = list(map(int, input().split()))
    graph.append(row)

source = int(input("Enter source vertex: "))

distance = [float('inf')] * n
visited = [False] * n

distance[source] = 0

for i in range(n):

    minimum = float('inf')
    u = -1

    for j in range(n):
        if not visited[j] and distance[j] < minimum:
            minimum = distance[j]
            u = j

    if u == -1:
        break

    visited[u] = True

    for v in range(n):
        if graph[u][v] > 0 and not visited[v]:

            new_distance = distance[u] + graph[u][v]

            if new_distance < distance[v]:
                distance[v] = new_distance

print("\nShortest distances from source vertex", source)

for i in range(n):
    print("Vertex", i, "=", distance[i])
