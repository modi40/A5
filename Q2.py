from collections import deque

graph = {
    1: [2, 4],
    2: [3],
    3: [4, 5, 6],
    4: [2],
    5: [7, 8],
    6: [8],
    7: [8],
    8: []
}

def bfs(start, goal):
    visited = set()
    queue = deque([start])
    while queue:
        node = queue.popleft()
        if node not in visited:
            print(node, end=" ")
            visited.add(node)
            if node == goal:
                return
            for neighbour in graph[node]:
                if neighbour not in visited:
                    queue.append(neighbour)
    print("\nGoal node not found")

start = int(input("Enter initial node: "))
goal = int(input("Enter goal node: "))
print("BFS Traversal:")
bfs(start, goal)
