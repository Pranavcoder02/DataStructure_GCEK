
n = int(input("Enter number of cities: "))

print("Enter distance matrix:")

distance = []

for i in range(n):
    row = list(map(int, input().split()))
    distance.append(row)

visited = [False] * n
visited[0] = True

path = [0]
total_cost = 0
current = 0

# Find nearest unvisited city
for i in range(n - 1):

    minimum = float('inf')
    next_city = -1

    for j in range(n):

        if not visited[j] and distance[current][j] < minimum:
            minimum = distance[current][j]
            next_city = j

    if next_city == -1:
        print("No complete tour possible")
        break

    visited[next_city] = True
    path.append(next_city)
    total_cost += minimum
    current = next_city

else:
    # Return to starting city
    if distance[current][0] == 0:
        print("No complete tour possible")
    else:
        total_cost += distance[current][0]
        path.append(0)

        print("\nTravelling Salesman Path:")
        print(" -> ".join(map(str, path)))
        print("Minimum cost:", total_cost)
