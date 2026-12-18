
# Prim's Algorithm

n = int(input("Enter number of vertices: "))

print("Enter adjacency matrix:")

graph = []

for i in range(n):
    row = list(map(int, input().split()))
    graph.append(row)

visited = [False] * n

visited[0] = True

edges = 0
total_cost = 0

print("\nMinimum Spanning Tree:")

while edges < n - 1:

    minimum = float('inf')
    x = -1
    y = -1

    for i in range(n):
        if visited[i]:

            for j in range(n):
                if not visited[j] and graph[i][j] != 0:

                    if graph[i][j] < minimum:
                        minimum = graph[i][j]
                        x = i
                        y = j

    if x == -1:
        print("Graph is disconnected")
        break

    print(x, "--", y, "=", minimum)

    visited[y] = True

    total_cost += minimum
    edges += 1

if edges == n - 1:
    print("Minimum cost:", total_cost)
