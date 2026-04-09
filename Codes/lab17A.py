from collections import deque

n, e = map(int, input().split())
graph = [[] for i in range(n)]

for i in range(e):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

start = int(input())

# BFS Traversal
visited = [False] * n
queue = deque([start])
visited[start] = True

print("BFS Traversal:", end=" ")
while queue:
    node = queue.popleft()
    print(node, end=" ")
    for neighbor in graph[node]:
        if not visited[neighbor]:
            visited[neighbor] = True
            queue.append(neighbor)

# DFS Traversal
visited = [False] * n

def dfs(node):
    visited[node] = True
    print(node, end=" ")
    for neighbor in graph[node]:
        if not visited[neighbor]:
            dfs(neighbor)

print("\nDFS Traversal:", end=" ")
dfs(start)

# Input: 
# 5 4
# 0 1
# 0 2
# 1 3
# 1 4
# 0

# output:
# BFS Traversal: 0 1 2 3 4 
# DFS Traversal: 0 1 3 4 2 