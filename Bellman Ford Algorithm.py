
n = int(input("Enter number of vertices: "))
e = int(input("Enter number of edges: "))

edges = []

print("Enter edges (source destination weight):")

for i in range(e):
    u, v, w = map(int, input().split())
    edges.append((u, v, w))

source = int(input("Enter source vertex: "))

distance = [float('inf')] * n
distance[source] = 0

# Relax all edges V-1 times
for i in range(n - 1):
    for u, v, w in edges:
        if distance[u] != float('inf') and distance[u] + w < distance[v]:
            distance[v] = distance[u] + w

# Check negative weight cycle
for u, v, w in edges:
    if distance[u] != float('inf') and distance[u] + w < distance[v]:
        print("Graph contains negative weight cycle")
        break
else:
    print("\nShortest distances from source vertex", source)

    for i in range(n):
        print("Vertex", i, "=", distance[i])
