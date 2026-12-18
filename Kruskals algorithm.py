
n = int(input("Enter number of vertices: "))
e = int(input("Enter number of edges: "))

edges = []

print("Enter edges (source destination weight):")

for i in range(e):
    u, v, w = map(int, input().split())
    edges.append((w, u, v))

edges.sort()

parent = list(range(n))

def find(x):
    if parent[x] != x:
        parent[x] = find(parent[x])
    return parent[x]

total_cost = 0
count = 0

print("\nMinimum Spanning Tree:")

for w, u, v in edges:
    p1 = find(u)
    p2 = find(v)

    if p1 != p2:
        print(u, "--", v, "=", w)
        parent[p1] = p2
        total_cost += w
        count += 1

    if count == n - 1:
        break

if count == n - 1:
    print("Minimum cost:", total_cost)
else:
    print("Graph is disconnected")
