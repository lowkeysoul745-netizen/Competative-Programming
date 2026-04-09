from collections import deque

n, e = map(int, input().split())
graph = [[] for _ in range(n)]

for _ in range(e):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

s, d = map(int, input().split())

visited = [False] * n
queue = deque([s])
visited[s] = True
found = False

while queue:
    node = queue.popleft()
    if node == d:
        found = True
        break
    for neighbor in graph[node]:
        if not visited[neighbor]:
            visited[neighbor] = True
            queue.append(neighbor)

if found:
    print("Connection Exists")
else:
    print("No Connection")



# Input:
# 5 4
# 0 1
# 0 2
# 1 3
# 3 4
# 0 4

# Output:
# Connection Exists