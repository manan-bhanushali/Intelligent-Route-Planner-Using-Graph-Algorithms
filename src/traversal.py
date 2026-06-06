from collections import deque


def bfs(graph, start):

    visited = set()
    queue = deque([start])

    traversal = []

    while queue:

        node = queue.popleft()

        if node not in visited:

            visited.add(node)
            traversal.append(node)

            for neighbor, _ in graph[node]:

                if neighbor not in visited:
                    queue.append(neighbor)

    return traversal


def dfs(graph, start):

    visited = set()
    stack = [start]

    traversal = []

    while stack:

        node = stack.pop()

        if node not in visited:

            visited.add(node)
            traversal.append(node)

            for neighbor, _ in reversed(graph[node]):

                if neighbor not in visited:
                    stack.append(neighbor)

    return traversal