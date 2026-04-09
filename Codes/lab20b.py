class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def preorder(root):
    if root:
        print(root.val, end=" ")
        preorder(root.left)
        preorder(root.right)


def inorder(root):
    if root:
        inorder(root.left)
        print(root.val, end=" ")
        inorder(root.right)


def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(root.val, end=" ")


n = int(input())
nodes = {}
children = set()

for _ in range(n):
    node, l, r = map(int, input().split())

    if node not in nodes:
        nodes[node] = Node(node)

    if l != -1:
        if l not in nodes:
            nodes[l] = Node(l)
        nodes[node].left = nodes[l]
        children.add(l)

    if r != -1:
        if r not in nodes:
            nodes[r] = Node(r)
        nodes[node].right = nodes[r]
        children.add(r)

# Find root (the one that never appears as a child)
root_candidates = set(nodes.keys()) - children
root = nodes[root_candidates.pop()]

print("Preorder Traversal")
preorder(root)

print("\nInorder Traversal")
inorder(root)

print("\nPostorder Traversal")
postorder(root)

# Input : 
# 5
# 1 2 3
# 2 4 5
# 3 -1 -1
# 4 -1 -1
# 5 -1 -1

# Output : 
# Preorder Traversal
# 1 2 4 5 3 
# Inorder Traversal
# 4 2 5 1 3 
# Postorder Traversal
# 4 5 2 3 1 