n, e = map(int, input().split())

# Adjacency Matrix
matrix = [[0] * n for _ in range(n)]

# Adjacency List
graph = [[] for _ in range(n)]

for _ in range(e):
    u, v = map(int, input().split())

    matrix[u][v] = 1
    matrix[v][u] = 1

    graph[u].append(v)
    graph[v].append(u)

print("Adjacency Matrix")
for row in matrix:
    print(*row)

print("Adjacency List")
for i in range(n):
    print(i, "->", *graph[i])


# input:
# 4 3
# 0 1
# 0 2
# 1 3

# Ouptut:
# Adjacency Matrix
# 0 1 1 0
# 1 0 0 1
# 1 0 0 0
# 0 1 0 0
# Adjacency List
# 0 -> 1 2
# 1 -> 0 3
# 2 -> 0
# 3 -> 1